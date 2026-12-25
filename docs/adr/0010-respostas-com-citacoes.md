# 0010 — Respostas obrigatoriamente com citações

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
Uma resposta de RAG sem fonte não pode ser verificada, e LLMs alucinam.

## Decisão
- O contexto vai numerado: `[1] (arquivo.pdf, p. 12) texto...`.
- O system prompt exige citar `[n]` após cada afirmação e responder "Não encontrei essa informação nos documentos" quando não houver base.
- `cited_indices()` extrai as citações válidas, e a API devolve `citations` com arquivo, página e chunk.

## Alternativas consideradas
- **Structured output (JSON com campo de fontes)** — mais robusto, mas nem todo modelo local suporta bem.

## Consequências
- Citações inválidas (ex.: `[9]` com 5 trechos) são descartadas.
- O modelo ainda pode citar o trecho errado: isso é medido pela fidelidade (ADR 0011).
