"""Collect answers to the reviewed test set and score them with Ragas."""
import asyncio
import csv
import json
import os
import random
from pathlib import Path

import instructor
from openai import AsyncOpenAI
from ragas.cache import DiskCacheBackend
from ragas.llms import llm_factory
from ragas.metrics.collections import ContextPrecision, ContextRecall, FactualCorrectness, Faithfulness

from .api import base_url, call_all

GPT_OSS = "azsydsttjnlbfjbgqnwd"
TEST_SET, SCORES, JUDGE_CHECK = Path("data/test_set.csv"), Path("data/scores.jsonl"), Path("data/judge_check.md")
ANSWERABLE = ("single", "cross")


def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        delimiter = ";" if ";" in f.readline() else ","  # Excel saves with ; in Finnish locales
        f.seek(0)
        return list(csv.DictReader(f, delimiter=delimiter))


def ask(rows: list[dict]) -> list[dict]:
    return call_all([(f"answer-{r['id']}", "/v1/chat/completions",
                      {"messages": [{"role": "user", "content": r["question"]}]}) for r in rows])


def write_judge_check(pairs: list[tuple[dict, dict]]) -> None:
    """Ten random answers to check by hand, before looking at the judge's scores."""
    if JUDGE_CHECK.exists():
        return
    out = ["# Judge check", "", "For each answer, write `yes` or `no` after the two labels.", "",
           "- **Supported**: is every claim in the answer backed by the retrieved chunks?",
           "- **Correct**: does the answer agree with the reference on the main point?", ""]
    for n, (row, a) in enumerate(random.Random(7).sample(pairs, min(10, len(pairs))), 1):
        answer = a["response"]
        out += [f"## {n}. {row['id']}", "", f"**Question:** {row['question']}", "", f"**Reference:** {row['reference']}", "",
                f"**Answer:** {answer['choices'][0]['message']['content']}", "", "Supported: ", "", "Correct: ", "", "**Retrieved chunks**", ""]
        for c in answer["contexts"]:
            out += [f"> **{c['source']}, p. {c['page']}** {' '.join(c['text'].split())}", ""]
    JUDGE_CHECK.write_text("\n".join(out), encoding="utf-8")


def collect() -> None:
    rows = [r for r in read_csv(Path("data/candidates.csv")) if r["keep"].strip().lower() == "yes"]
    fields = ["id", "type", "style", "question", "reference", "source", "evidence"]
    with TEST_SET.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    answers = ask(rows)
    write_judge_check([(row, a) for row, a in zip(rows, answers) if row["type"] in ANSWERABLE and a["status"] == 200])
    for row, r in zip(rows, answers):
        if row["type"] not in ANSWERABLE or r["status"] != 200:
            answer = r["response"]["choices"][0]["message"]["content"] if r["status"] == 200 else ""
            print(f"\n{row['id']}: {r['status']} {row['question']}\n  {answer[:400]}")
    print(f"\n{len(rows)} questions in {TEST_SET}")


async def score_all(rows: list[dict], answers: list[dict]) -> None:
    client = AsyncOpenAI(base_url=base_url("API_EVAL_URL") + "/v1", api_key=os.environ["API_EVAL_KEY"], timeout=300)
    # The default of 1,024 tokens truncates a reasoning judge.
    llm = llm_factory(GPT_OSS, client=client, mode=instructor.Mode.MD_JSON, max_tokens=8192,
                      cache=DiskCacheBackend("data/judge_cache"))
    metrics = {"faithfulness": Faithfulness(llm=llm), "context_precision": ContextPrecision(llm=llm),
               "context_recall": ContextRecall(llm=llm), "factual_correctness": FactualCorrectness(llm=llm)}
    done = {}
    if SCORES.exists():
        with SCORES.open(encoding="utf-8") as f:
            done = {(s["id"], s["metric"], s["question"]): s for s in map(json.loads, f)}
    limit = asyncio.Semaphore(4)

    async def one(row: dict, answer: dict, name: str) -> bool:
        if (row["id"], name, row["question"]) in done:
            return True
        response = answer["response"]["choices"][0]["message"]["content"]
        contexts = [c["text"] for c in answer["response"]["contexts"]]
        args = {"faithfulness": {"user_input": row["question"], "response": response, "retrieved_contexts": contexts},
                "factual_correctness": {"response": response, "reference": row["reference"]}}.get(
            name, {"user_input": row["question"], "reference": row["reference"], "retrieved_contexts": contexts})
        async with limit:
            try:
                value = float((await metrics[name].ascore(**args)).value)
            except Exception as e:  # only the type: messages can contain the secret URL
                print(f"{row['id']} {name}: {type(e).__name__} {getattr(e, 'status_code', '')}")
                return False
        with SCORES.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"id": row["id"], "type": row["type"], "metric": name, "score": value,
                                "question": row["question"]}, ensure_ascii=False) + "\n")
        return True

    pairs = list(zip(rows, answers))
    first = await asyncio.gather(*(one(*pairs[0], m) for m in metrics))
    if not any(first):
        raise SystemExit("The judge failed on the first question, so scoring stopped. Is the VPN connected?")
    results = await asyncio.gather(*(one(row, answer, m) for row, answer in pairs[1:] for m in metrics))
    print(f"{sum(first) + sum(results)} of {len(pairs) * len(metrics)} scores in {SCORES}. Rerun to retry failures.")


def main() -> None:
    rows = [r for r in read_csv(TEST_SET) if r["type"] in ANSWERABLE]
    pairs = [(row, a) for row, a in zip(rows, ask(rows)) if a["status"] == 200]
    asyncio.run(score_all([p[0] for p in pairs], [p[1] for p in pairs]))
