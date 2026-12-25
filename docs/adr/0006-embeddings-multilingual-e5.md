# 0006 — multilingual-e5-small embeddings

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
The documents are in Portuguese. The model must run on a laptop CPU.

## Decision
`intfloat/multilingual-e5-small` (384 dimensions) via sentence-transformers, with normalized vectors. E5 models require the `query: ` and `passage: ` prefixes; the code applies them automatically (`embeddings.py`).

## Alternatives considered
- **all-MiniLM-L6-v2** — fast, but trained on English.
- **multilingual-e5-large / bge-m3** — better, but 3 to 5 times slower on CPU. A good experiment: change `EMBEDDING_MODEL` and run the evaluation.
- **API embeddings (OpenAI)** — cost and an external dependency; the project must run 100% locally.

## Consequences
- Changing the model requires reindexing (`rag reset && rag ingest`), because the dimension and the vector space change.
