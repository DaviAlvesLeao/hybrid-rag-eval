# 0012 — Observabilidade com OpenTelemetry + Jaeger

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
Em RAG, quando uma resposta sai ruim, é preciso saber em qual etapa o problema aconteceu e quanto tempo cada etapa levou.

## Decisão
Instrumentar com **OpenTelemetry**: spans `retrieve` › `bm25` / `vector` / `rerank` › `llm`, e `ingest_file`, com atributos como `rag.mode`, `rag.hits` e `llm.model`. Os traces são exportados por OTLP para o **Jaeger** (UI em http://localhost:16686). Se `OTEL_EXPORTER_OTLP_ENDPOINT` estiver vazio, o tracing fica desligado e não tem custo.

## Alternativas consideradas
- **Langfuse/LangSmith** — focados em LLM, com UI ótima para prompts, mas mais um sistema com banco próprio. Como usamos o padrão OTel, dá para trocar o destino depois sem mexer no código.

## Consequências
- O padrão é aberto: qualquer backend OTLP (Grafana Tempo, Honeycomb) funciona.
