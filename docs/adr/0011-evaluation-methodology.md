# 0011 — Evaluation methodology

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
Without measuring, we cannot claim that the hybrid mode is better. The evaluation is what sets this project apart from a tutorial.

## Decision
**Dataset** (`eval/dataset.jsonl`): 50 to 100 handwritten questions, each with the expected answer and the relevant passages identified by **(file, page)**. This keeps the ground truth independent of chunking, so the chunk size can change without rebuilding the dataset.

**Retrieval metrics**, for the 4 modes (`bm25`, `vector`, `hybrid`, `hybrid_rerank`):
- **Recall@k**: fraction of the relevant pages that appear in the top-k.
- **MRR**: mean of 1/position of the first relevant result.
- **p50 latency**.

**Generation metric** (optional, `--judge`): **faithfulness** via LLM-as-judge, a score from 0 to 1 that tells whether the answer's claims are supported by the context.

Output goes to `results/eval_results.md` (the README table) and `results/eval_details.jsonl` (per question, for error analysis).

## Alternatives considered
- **RAGAS** — complete, but heavy, and its API changes often; custom metrics are a few lines and easy to explain. It can be added later for comparison.
- **Generating the dataset with an LLM** — fast, but biased in favor of vector search. Human questions (including ones with acronyms and numbers) are more honest.

## Consequences
- Writing the dataset takes work (a few hours) and is the most valuable part of the project.
- LLM-as-judge with a small model is noisy: for final numbers, use a larger model as the judge.
