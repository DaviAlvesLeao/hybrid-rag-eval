# 0002 — Python + FastAPI as the foundation

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
The AI ecosystem (sentence-transformers, LLM clients, RAGAS, evaluation) is Python-first. The system needs an HTTP API for the UI and for integrations.

## Decision
Python 3.11, FastAPI for the API, Typer for the CLI (`rag ingest`, `rag eval`), and Streamlit for the demo interface. The package lives in `src/hybrid_rag` (*src* layout).

## Alternatives considered
- **NestJS/TypeScript** — I know it well, but the embedding, reranking and evaluation libraries are far more mature in Python.
- **LangChain/LlamaIndex** — they speed up the start but hide exactly what I want to demonstrate (fusion, reranking, metrics). I chose to implement the pieces directly; each one is a few dozen lines.

## Consequences
- Explicit code that is easy to explain in an interview.
- No orchestration framework: swapping a component means editing code (but the code is small).
