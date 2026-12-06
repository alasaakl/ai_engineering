import argparse
import csv
import json
import os
from collections import Counter
from pathlib import Path

from dotenv import load_dotenv

os.environ["RAGAS_DO_NOT_TRACK"] = "true"  # before ragas is imported
from . import generate, score, summary, system
from .api import call_all


STEPS = {"generate": generate.main, "system": system.main, "collect": score.collect, "score": score.main,
         "summary": summary.main}


def documents() -> list[dict]:
    with Path("data/documents.csv").open(encoding="utf-8", newline="") as f:
        next(f)  # sheet title above the header
        # Keyed by title: the list repeats three papers and reuses number 92.
        return list({d["Title"].strip().lower(): d for d in csv.DictReader(f)}.values())


def probe() -> bool:
    results = call_all([
        ("probe-chat", "/v1/chat/completions", {"messages": [{"role": "user", "content": "What is WOLF?"}]}),
        ("probe-context", "/v1/context", {"query": "What is WOLF?"}),
    ])
    for r in results:
        print(f"\n{r['route']}: {r['status']} in {r['seconds']}s")
        print(json.dumps(r["response"], indent=1, ensure_ascii=False)[:2500])
    return all(r["status"] == 200 for r in results)


def coverage() -> None:
    results = call_all([(f"coverage-{d['Title']}", "/v1/context", {"query": d["Title"]}) for d in documents()])
    print(f"\ncoverage: {len(results)} documents, statuses {dict(Counter(r['status'] for r in results))}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate the LiteratureExplorer endpoint")
    parser.add_argument("step", choices=["probe", "coverage", *STEPS])
    args = parser.parse_args()
    load_dotenv()
    if args.step in STEPS:
        STEPS[args.step]()
    elif probe() and args.step == "coverage":
        coverage()
