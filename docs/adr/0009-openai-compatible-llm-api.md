# 0009 — LLM via an OpenAI-compatible API (Ollama by default)

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
The project must run at no cost and without an API key, while still allowing comparisons with larger models.

## Decision
Use the `openai` SDK pointed at `LLM_BASE_URL`. The default is local **Ollama** with `qwen2.5:3b` and `temperature=0`. To use OpenAI, Groq, vLLM, etc., just change `LLM_BASE_URL`, `LLM_API_KEY` and `LLM_MODEL` in `.env`.

## Alternatives considered
- **Provider-specific SDKs** — coupling.
- **LiteLLM** — good, but one more layer; the OpenAI API is already the de facto standard.

## Consequences
- 3B models make more mistakes. The faithfulness evaluation (ADR 0011) makes this visible and allows comparison with larger models.
