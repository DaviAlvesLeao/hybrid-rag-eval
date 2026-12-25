# 0005 — Qdrant as the vector database

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
We need semantic similarity search over the chunk embeddings.

## Decision
**Qdrant**, `chunks` collection, cosine distance. The point ID is `uuid5(chunk_id)` (Qdrant requires a UUID or an integer). The payload stores `chunk_id`, `source`, `page` and `text`, so results do not depend on Solr.

## Alternatives considered
- **Solr's own vector search (dense vector)** — would remove one service, but keeping them separate makes the BM25 × vector comparison clearer and shows knowledge of a dedicated vector database.
- **pgvector** — great if Postgres were already in place; here it is not.
- **FAISS** — a library, not a service; no built-in persistence or filters.

## Consequences
- The same `chunk_id` exists in both indexes: that is what makes fusion possible (ADR 0007).
