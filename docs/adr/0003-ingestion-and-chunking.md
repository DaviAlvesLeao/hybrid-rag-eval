# 0003 — Per-page ingestion and word-window chunking

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
We need to turn PDF, DOCX, TXT and MD files into chunks small enough for precise search and large enough to be meaningful. Answers must cite **file and page**.

## Decision
- `loaders.py` reads the file **page by page** (PDF via `pypdf`; DOCX/TXT/MD have no pages).
- `chunking.py` normalizes the text (joins hyphenated words, collapses whitespace) and splits it into windows of **220 words with a 40-word overlap** (configurable in `.env`).
- A chunk never crosses pages, so page citations are exact.
- The chunk ID is deterministic: `sha1(file)[:12]-page-index`. Reindexing the same file overwrites instead of duplicating.

## Alternatives considered
- **Chunking by tokenizer tokens** — more precise, but couples chunking to the model; words are a good approximation (~1.3 tokens per word in Portuguese).
- **Semantic chunking (by sentence similarity)** — better in theory; left as a future experiment that the evaluation itself can compare (ADR 0011).
- **Chunks that cross pages** — lose the exact citation.

## Consequences
- Scanned (image) PDFs have no text; they would need OCR (out of scope).
- Chunk size is a hyperparameter: try 150/220/400 and compare with `rag eval`.
