# Architecture Decision Records (ADRs)

Each ADR records **one decision**: the context, what was decided, the alternatives considered and the consequences.
Read them in order; they follow the project's 5 stages.

| # | Decision | Stage |
|---|---|---|
| [0001](0001-record-decisions-with-adrs.md) | Record decisions with ADRs | — |
| [0002](0002-python-fastapi.md) | Python + FastAPI as the foundation | 5 |
| [0003](0003-ingestion-and-chunking.md) | Per-page ingestion and word-window chunking | 1 |
| [0004](0004-solr-for-bm25.md) | Apache Solr for lexical search (BM25) | 2 |
| [0005](0005-qdrant-for-vectors.md) | Qdrant as the vector database | 2 |
| [0006](0006-embeddings-multilingual-e5.md) | multilingual-e5-small embeddings | 1/2 |
| [0007](0007-rrf-fusion.md) | Result fusion with RRF | 2 |
| [0008](0008-reranker-cross-encoder.md) | Reranking with a cross-encoder | 2 |
| [0009](0009-openai-compatible-llm-api.md) | LLM via an OpenAI-compatible API (Ollama by default) | 3 |
| [0010](0010-answers-with-citations.md) | Answers must include citations | 3 |
| [0011](0011-evaluation-methodology.md) | Evaluation methodology | 4 |
| [0012](0012-opentelemetry-observability.md) | Observability with OpenTelemetry + Jaeger | 5 |
| [0013](0013-docker-compose-and-ci.md) | Docker Compose and CI on GitHub Actions | 5 |

For a new decision, copy [`template.md`](template.md) using the next number.
If a decision changes, **do not delete** the old ADR: mark it as *Superseded by 00XX* and create a new one.
