# 0010 — Answers must include citations

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
A RAG answer without a source cannot be verified, and LLMs hallucinate.

## Decision
- The context is numbered: `[1] (file.pdf, p. 12) text...`.
- The system prompt requires citing `[n]` after each claim and answering "Não encontrei essa informação nos documentos" ("I did not find this information in the documents") when there is no supporting evidence. The prompt is in Portuguese because the documents and questions are too.
- `cited_indices()` extracts the valid citations, and the API returns `citations` with file, page and chunk.

## Alternatives considered
- **Structured output (JSON with a sources field)** — more robust, but not every local model supports it well.

## Consequences
- Invalid citations (e.g. `[9]` with 5 chunks) are discarded.
- The model can still cite the wrong chunk: faithfulness measures this (ADR 0011).
