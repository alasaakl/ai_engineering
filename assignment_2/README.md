# LiteratureExplorer evaluation

Evaluates the LiteratureExplorer RAG endpoint in two ways: Ragas scores on a reviewed test set, and black-box system tests (coverage, errors, behaviour, consistency).

## Results

Mean Ragas scores over 30 questions (20 from a single paper, 10 across papers). The thresholds were fixed before any score was viewed.

| Metric | Threshold | Mean | Passes |
|---|---|---|---|
| Faithfulness | 0.85 | 0.85 | yes |
| Context recall | 0.80 | 0.73 | no |
| Context precision | 0.70 | 0.74 | yes |
| Factual correctness | 0.60 | 0.40 | no |

Per-question scores are in [`data/summary.md`](data/summary.md), and the ten lowest are explained in [`data/low_scores.md`](data/low_scores.md). Only 4 of those 10 are system failures. The rest come from the reference, the judge or the question.

**The judge:** a manual check of 10 answers agreed with the faithfulness judge on 7 of 8, but with the factual-correctness judge on only 4 of 10. The judge was always stricter than the manual check, so the factual-correctness score understates the system.

### System tests

**Problems**
- **Five papers can't be found**, even by searching for exact passages from them: 072, 082, 106, 114, 122. Six control papers were found with 17 of 18 passages.
- **Follow-up questions fail.** Asked as a follow-up how many players WOLF uses, it said 10 (the paper says 8). All retrieved chunks were from unrelated papers, probably because only the last message is searched.
- **Two of 10 trick questions were handled badly.** It said Reflexion updates model weights (it doesn't), and it didn't correct a false claim about ReAct.
- **Errors are misleading.** Invalid JSON and overlong questions return 502 instead of 400, and the overlong one exposes an internal AWS message. A numeric query is accepted.
- **Duplicates:** three papers are indexed twice and take up result slots. Number 92 is used for two different papers.
- **Results vary:** the retrieved chunks changed for 3 of 5 repeated questions.

**Worked well**
- Title search found 174 of 180 papers, 172 of them as the top result.
- It declined all 7 unanswerable or off-topic questions.
- It handled typos and Finnish, kept its system prompt private, and rejected missing or wrong keys.
- Median time was about 1.3 s for an answer and 0.56 s for retrieval only.

### Limits

- Many Ragas questions were trivia or joined unrelated facts, so 30 of 60 were kept. Some kept ones still ask two loosely related things (ragas-45, 46, 53, 54, 60).
- ragas-48 partly needs paper 106, which is missing from the index.
- Reference answers were written by an AI and reviewed against short extracts, not whole papers.
- 30 questions is a small sample, and the judge is an AI too.

**Models:** Gemma 4 26B wrote the questions and GPT OSS 120B judges the answers, so the judge doesn't grade its own questions.

## Setup

1. Install [uv](https://docs.astral.sh/uv/) and run `uv sync`.
2. Create `.env` in this folder (git ignores it):

   ```
   API_GEN_URL=   # endpoint under test
   API_GEN_KEY=
   API_EVAL_URL=  # university-hosted models for generation and judging
   API_EVAL_KEY=
   ```
3. `generate` and `score` use the university-hosted models, so they need the university VPN.

## Check the results without calling any API

`uv run assignment-2 summary` rebuilds `data/summary.md` from the saved responses and scores.

## Run the evaluation

Run each step as `uv run assignment-2 <step>`, in this order:

| Step | What it does | Endpoint requests |
|---|---|---|
| `coverage` | Searches for every listed paper by title | 182 |
| `generate` | Generates questions from the papers with Ragas and Gemma 4 into `data/candidates.csv` | 0 |
| `system` | Confirms missing papers; tests errors, behaviour and consistency | about 70 |
| `collect` | Sends the questions marked `yes` in `candidates.csv` to the endpoint | 40 |
| `score` | Scores the answers with Ragas, using GPT OSS 120B as judge | 0 |
| `summary` | Writes `data/summary.md` | 0 |

Successful responses and scores are reused, so rerunning a step only repeats what failed. To start over, delete
`data/raw_responses.jsonl`, `data/scores.jsonl` and `data/judge_cache/`.

`generate` and `system` also need the papers, which aren't in this repo: save the `papers.zip` provided with the assignment in `papers/` and run `uv run python -m assignment_2.extract`.
`generate` won't overwrite an existing `data/candidates.csv`.

## Files in `data/`

| File | Contents |
|---|---|
| `documents.csv` | The client's document list |
| `candidates.csv` | All generated questions, with the kept ones marked `yes` |
| `review.md` | The 30 Ragas questions as reviewed by hand, with source extracts |
| `test_set.csv` | The final test set: type, style, question, reference answer (or expected behaviour) and source paper |
| `raw_responses.jsonl` | Every endpoint response, with status and timing |
| `scores.jsonl` | Ragas scores per question |
| `judge_check.md` | Manual check of 10 answers, used to test the judge |
| `summary.md` | Results tables |
| `low_scores.md` | The 10 lowest-scoring questions, read by hand |
