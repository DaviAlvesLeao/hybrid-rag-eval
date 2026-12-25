# 0006 — Embeddings multilingual-e5-small

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
Os documentos estão em português. O modelo precisa rodar em CPU, em notebook.

## Decisão
`intfloat/multilingual-e5-small` (384 dimensões) via sentence-transformers, com vetores normalizados. Os modelos E5 exigem os prefixos `query: ` e `passage: `; o código os aplica automaticamente (`embeddings.py`).

## Alternativas consideradas
- **all-MiniLM-L6-v2** — rápido, mas treinado em inglês.
- **multilingual-e5-large / bge-m3** — melhores, porém 3 a 5 vezes mais lentos em CPU. Bom experimento: troque `EMBEDDING_MODEL` e rode a avaliação.
- **Embeddings por API (OpenAI)** — custo e dependência externa; o projeto deve rodar 100% local.

## Consequências
- Trocar o modelo exige reindexar (`rag reset && rag ingest`), porque muda a dimensão e o espaço vetorial.
