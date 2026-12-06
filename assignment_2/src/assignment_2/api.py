"""Cached, rate-limited access to the LiteratureExplorer endpoint."""
import json
import os
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

RAW = Path("data/raw_responses.jsonl")
_lock = threading.Lock()


def base_url(name: str) -> str:
    url = os.environ[name].rstrip("/")
    for suffix in ("/chat/completions", "/context", "/responses", "/embeddings", "/v1"):
        url = url.removesuffix(suffix)
    return url


def load_cache() -> dict:
    if not RAW.exists():
        return {}
    with RAW.open(encoding="utf-8") as f:  # not splitlines(): the papers contain Unicode line separators
        return {r["id"]: r for r in map(json.loads, f)}


def call(id: str, route: str, body: dict, override: dict | None = None) -> dict:
    """POST once, waiting before retries on 429/502, and append the result to RAW."""
    attempts = []
    for wait in (5, 15, 30, None):
        start = time.perf_counter()
        try:
            r = requests.post(base_url("API_GEN_URL") + route, timeout=120, **{
                "json": body, "headers": {"Authorization": f"Bearer {os.environ['API_GEN_KEY']}"}, **(override or {})})
            status, text = r.status_code, r.text
        except requests.RequestException as e:
            # Only the type: the message contains the secret URL.
            status, text = type(e).__name__, ""
        attempts.append({"status": status, "seconds": round(time.perf_counter() - start, 3)})
        if status not in (429, 502) or wait is None:
            break
        time.sleep(wait)
    try:
        response = json.loads(text)
    except ValueError:
        response = text
    record = {"id": id, "route": route, "request": body, "status": status,
              "seconds": attempts[-1]["seconds"], "attempts": attempts, "response": response}
    with _lock, RAW.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


def call_all(jobs: list[tuple]) -> list[dict]:
    """Run (id, route, body[, requests overrides]) jobs two at a time.

    Successful responses are cached and failures retried next run, except deliberate "error-" tests.
    """
    cache = load_cache()

    def run(job):
        cached = cache.get(job[0])
        if cached and (cached["status"] == 200 or job[0].startswith("error-")) and cached["request"] == job[2]:
            return cached
        return call(*job)

    with ThreadPoolExecutor(2) as pool:
        return list(pool.map(run, jobs))
