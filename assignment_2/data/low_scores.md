# Low scores: what caused them

The 10 lowest-scoring questions, read by hand against the question, reference, answer and retrieved chunks.
Only 4 of 10 are system failures; the rest come from the reference, the judge or the question.

| Q | Low score | What happened | Cause |
|---|---|---|---|
| ragas-36 | recall 0, faithfulness 0.50 | The retrieved table row reads `SELFCOMPACT 41.4 / 48.2 / 52.3 / 47.3` (IMO, HMMT Nov, HMMT Feb, average), so the right answer is 52.3. The reference says 48.2 (the November column); the system said 47.3 (the average). | Reference wrong, answer wrong. Extracted table text runs numbers together ("47.32.0"). |
| ragas-53 | precision 0, correctness 0 | The first chunk says GPT-4o has fewer FC1/FC2 failures than Claude 3.7, yet the system said the context does not say. The ReasoningBank step counts were not retrieved. | Answer ignored context; retrieval missed half. Precision 0 is a judge error (relevant chunk ranked first). |
| ragas-54 | faithfulness 0.50 | Executor part fine. The cascading-harms passage was not retrieved, so the system made up its own pairings (privacy attack → environmental spillover); the paper's example is driver distraction → collisions. | Retrieval miss, then the answer invents. |
| ragas-20 | recall 0, precision 0 | Retrieved a chunk that only names PDR-Bench, not "50 tasks, 10 domains, 25 users". The long answer is true to the chunks but does not answer the question. | Retrieval: right paper, wrong chunk. |
| ragas-9 | faithfulness 0, recall 0 | Right paper, but not the OPRO limitations passage. The system said "I don't know". | Retrieval. Declining was correct; faithfulness 0 for "I don't know" is a judge quirk. |
| ragas-11 | recall 0 | The chunk says "Five SQLite stores"; the answer "five" is correct. The reference also lists the five store types, which the chunk lacks. | Judge too strict. |
| ragas-60 | precision 0 | The answer matches the reference almost word for word; relevant chunks are at ranks 1 and 5. The test set gives paper 043 as the source, but the 76.4% figure is in 044 Meta-Harness. | Judge error; wrong source label in the test set. |
| ragas-8 | correctness 0, recall 0.33 | The answer lists the paper's use-case section; the reference uses the interview section. Both are valid. Marked correct in the manual check. | Ambiguous question. |
| ragas-50 | faithfulness 0.42 | Follows the HERMES chunk but adds claims it does not make ("learns from its mistakes over time"). Ignores chunk 2, which matches the reference. | Answer embellishes; the question's two halves come from different papers. |
| ragas-32 | faithfulness 0.62 | Correct and close to the paper; only the last sentence is a loose paraphrase. | Judge too strict. |

## Patterns

- Retrieval finds the right paper but the wrong chunk (ragas-9, 20, 54).
- When a chunk is missing, the model sometimes makes up the rest (ragas-54) instead of declining; sometimes it ignores a chunk that holds the answer (ragas-53).
- Number tables are fragile (ragas-36).
- The evaluation has its own errors: one wrong reference (ragas-36), one wrong source label (ragas-60), one ambiguous question (ragas-8). The factual-correctness judge disagreed with the manual check on 6 of 10.
