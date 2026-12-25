# 0012 — Observability with OpenTelemetry + Jaeger

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
In RAG, when an answer comes out wrong, we need to know which stage caused the problem and how long each stage took.

## Decision
Instrument with **OpenTelemetry**: spans `retrieve` › `bm25` / `vector` / `rerank` › `llm`, and `ingest_file`, with attributes such as `rag.mode`, `rag.hits` and `llm.model`. Traces are exported over OTLP to **Jaeger** (UI at http://localhost:16686). If `OTEL_EXPORTER_OTLP_ENDPOINT` is empty, tracing is off and costs nothing.

## Alternatives considered
- **Langfuse/LangSmith** — LLM-focused, with a great UI for prompts, but one more system with its own database. Since we use the OTel standard, the destination can change later without touching the code.

## Consequences
- The standard is open: any OTLP backend (Grafana Tempo, Honeycomb) works.
