# Architecture

```mermaid
flowchart LR
  subgraph Ingestion
    F[PDF/DOCX/TXT] --> L[loaders] --> C[chunking] --> E[e5 embeddings]
    C --> S[(Solr BM25)]
    E --> Q[(Qdrant)]
  end
  subgraph Query
    U[Question] --> S2[BM25 top-30] & V[Vector top-30]
    S2 & V --> R[RRF] --> X[Cross-encoder] --> K[top-k]
    K --> P[Numbered prompt] --> LLM[Ollama LLM] --> A[Answer + citations]
  end
  subgraph Evaluation
    D[dataset.jsonl] --> M[Recall@k · MRR · latency · faithfulness] --> T[eval_results.md]
  end
```

## Code map

| Folder / file | Stage | Responsibility |
|---|---|---|
| `src/hybrid_rag/ingestion/` | 1 | Loading, chunking and indexing into both indexes |
| `src/hybrid_rag/embeddings.py` | 1–2 | E5 model and query/passage prefixes |
| `src/hybrid_rag/retrieval/` | 2 | BM25 (Solr), vector (Qdrant), RRF, reranking and the 4 modes |
| `src/hybrid_rag/generation/` | 3 | Prompt with citations and LLM client |
| `src/hybrid_rag/evaluation/`, `eval/` | 4 | Metrics, judge and runner; `eval/` holds the dataset |
| `src/hybrid_rag/api/`, `ui/`, `tracing.py`, Docker, CI | 5 | Production engineering |

## Life of a question (`POST /ask`)
1. `retrieve()` fetches 30 candidates from Solr and 30 from Qdrant.
2. `rrf()` fuses the two lists by rank.
3. `rerank()` reorders them with the cross-encoder and keeps the top-k.
4. `build_messages()` numbers the chunks, and the LLM answers citing `[n]`.
5. The API returns the answer, the citations and the chunks with each stage's scores (`scores.bm25`, `scores.vector`, `scores.rrf`, `scores.rerank`).
