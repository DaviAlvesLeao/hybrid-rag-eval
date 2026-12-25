# 0007 — Result fusion with RRF

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
BM25 returns scores with no upper bound (e.g. 12.7). Cosine similarity ranges from -1 to 1. Adding or averaging these numbers makes no sense.

## Decision
**Reciprocal Rank Fusion**: `score(d) = Σ 1 / (60 + position of d in each list)`. It uses only the document's **position** in each list, not its score. Each search returns `CANDIDATES=30` results before fusion. Implemented in `retrieval/fusion.py`, with tests.

## Alternatives considered
- **Linear combination with min-max normalization** — requires tuning a weight α per dataset and is sensitive to outliers.
- **Vector only** or **BM25 only** — these are precisely the evaluation baselines.

## Consequences
- No hyperparameter to tune (k=60 is the value from the original paper by Cormack et al., 2009).
- Documents that appear in both lists naturally rise.
