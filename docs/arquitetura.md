# Arquitetura

```mermaid
flowchart LR
  subgraph Ingestão
    F[PDF/DOCX/TXT] --> L[loaders] --> C[chunking] --> E[embeddings e5]
    C --> S[(Solr BM25)]
    E --> Q[(Qdrant)]
  end
  subgraph Consulta
    U[Pergunta] --> S2[BM25 top-30] & V[Vetorial top-30]
    S2 & V --> R[RRF] --> X[Cross-encoder] --> K[top-k]
    K --> P[Prompt numerado] --> LLM[LLM Ollama] --> A[Resposta + citações]
  end
  subgraph Avaliação
    D[dataset.jsonl] --> M[Recall@k · MRR · latência · faithfulness] --> T[eval_results.md]
  end
```

## Mapa do código

| Pasta / arquivo | Etapa | Responsabilidade |
|---|---|---|
| `src/hybrid_rag/ingestion/` | 1 | Leitura, chunking e indexação nos dois índices |
| `src/hybrid_rag/embeddings.py` | 1–2 | Modelo E5 e prefixos query/passage |
| `src/hybrid_rag/retrieval/` | 2 | BM25 (Solr), vetorial (Qdrant), RRF, rerank e os 4 modos |
| `src/hybrid_rag/generation/` | 3 | Prompt com citações e cliente LLM |
| `eval/` | 4 | Dataset, métricas, juiz e runner |
| `src/hybrid_rag/api/`, `ui/`, `tracing.py`, Docker, CI | 5 | Engenharia de produção |

## Fluxo de uma pergunta (`POST /ask`)
1. `retrieve()` busca 30 candidatos no Solr e 30 no Qdrant.
2. `rrf()` funde as duas listas pelos rankings.
3. `rerank()` reordena com o cross-encoder e corta no top-k.
4. `build_messages()` numera os trechos, e o LLM responde citando `[n]`.
5. A API devolve resposta, citações e trechos com os scores de cada etapa (`scores.bm25`, `scores.vector`, `scores.rrf`, `scores.rerank`).
