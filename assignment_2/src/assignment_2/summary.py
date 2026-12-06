"""Summarise all saved results in data/summary.md. Makes no requests."""
import json
import math
import re
import statistics as st
from pathlib import Path

from .api import RAW, load_cache
from .score import ANSWERABLE, SCORES, TEST_SET, read_csv

# Minimum mean scores for "ready for a UI", fixed before any score was viewed.
THRESHOLDS = {"faithfulness": 0.85, "context_recall": 0.80, "context_precision": 0.70, "factual_correctness": 0.60}
# How a judge score maps to the yes/no of the manual check, also fixed in advance.
MANUAL = {"Supported": ("faithfulness", 0.8), "Correct": ("factual_correctness", 0.5)}


def main() -> None:
    raw, tests = load_cache(), {t["id"]: t for t in read_csv(TEST_SET)}
    with SCORES.open(encoding="utf-8") as f:
        latest = {(s["id"], s["metric"]): s["score"] for s in map(json.loads, f)}
    scores = {k: v for k, v in latest.items() if k[0] in tests and not math.isnan(v)}
    out = ["# Results", "", f"{len(scores)} valid Ragas scores; {len(latest) - len(scores)} invalid or outdated.", "",
           "| Metric | Threshold | All | " + " | ".join(ANSWERABLE) + " |", "|---" * (3 + len(ANSWERABLE)) + "|"]
    for metric, threshold in THRESHOLDS.items():
        cells = []
        for types in (ANSWERABLE, *((t,) for t in ANSWERABLE)):
            values = [v for (id, m), v in scores.items() if m == metric and tests[id]["type"] in types]
            cells.append(f"{st.mean(values):.2f} (n={len(values)})" if values else "-")
        out.append(f"| {metric} | {threshold} | " + " | ".join(cells) + " |")

    out += ["", "## Per question", "", "| Question | All source papers retrieved | " + " | ".join(THRESHOLDS) + " |", "|---" * (2 + len(THRESHOLDS)) + "|"]
    for id, t in tests.items():
        if t["type"] in ANSWERABLE:
            got = {c["source"][6:] for c in raw[f"answer-{id}"]["response"]["contexts"]}  # ignore numbers: some papers are indexed twice
            hit = all(s[6:] in got for s in t["source"].split(" | "))
            out.append(f"| {id}: {t['question']} | {'yes' if hit else 'NO'} | " +
                       " | ".join(f"{scores[id, m]:.2f}" if (id, m) in scores else "-" for m in THRESHOLDS) + " |")

    seconds = sorted(r["seconds"] for id, r in raw.items() if id.startswith("answer-") and r["status"] == 200)
    with RAW.open(encoding="utf-8") as f:
        requests = sum(len(json.loads(line)["attempts"]) for line in f)
    out += ["", "## System", "", f"- Answer time: median {st.median(seconds):.1f} s, slowest {seconds[-1]:.1f} s (n={len(seconds)})",
            f"- Endpoint requests used: {requests}"]

    check = Path("data/judge_check.md")
    if check.exists():
        out += ["", "## Judge compared with manual check", ""]
        sections = re.split(r"^## \d+\. ", check.read_text(encoding="utf-8"), flags=re.M)[1:]
        for label, (metric, cut) in MANUAL.items():
            agree, wrong = 0, []
            for s in sections:
                id = s.split("\n", 1)[0].strip()
                m = re.search(rf"^{label}:[ *]*(yes|no)\b", s, re.M | re.I)
                if m and (id, metric) in scores:
                    if (m[1].lower() == "yes") == (scores[id, metric] >= cut):
                        agree += 1
                    else:
                        wrong.append(f"{id} (manual {m[1].lower()}, judge {scores[id, metric]:.2f})")
            out.append(f"- {label} vs {metric} >= {cut}: agreed on {agree} of {agree + len(wrong)}. Disagreed: {', '.join(wrong) or 'none'}")
    Path("data/summary.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("Written to data/summary.md")
