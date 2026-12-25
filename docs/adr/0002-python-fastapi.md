# 0002 — Python + FastAPI como base

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
O ecossistema de IA (sentence-transformers, clientes de LLM, RAGAS, avaliação) é Python-first. O sistema precisa de uma API HTTP para a UI e para integração.

## Decisão
Python 3.11, FastAPI para a API, Typer para a CLI (`rag ingest`, `rag eval`), Streamlit para a interface de demonstração. Pacote em `src/hybrid_rag` (layout *src*).

## Alternativas consideradas
- **NestJS/TypeScript** — domino, mas as libs de embeddings, rerank e avaliação são bem mais maduras em Python.
- **LangChain/LlamaIndex** — aceleram o início, mas escondem justamente o que quero demonstrar (fusão, rerank, métricas). Optei por implementar as peças diretamente; cada uma tem poucas dezenas de linhas.

## Consequências
- Código explícito e fácil de explicar em entrevista.
- Sem frameworks de orquestração: trocar de componente exige editar código (mas o código é pequeno).
