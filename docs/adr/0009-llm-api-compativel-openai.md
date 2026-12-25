# 0009 — LLM via API compatível com OpenAI (Ollama por padrão)

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
O projeto deve rodar sem custo e sem chave de API, mas também permitir comparar modelos maiores.

## Decisão
Usar o SDK `openai` apontando para `LLM_BASE_URL`. O padrão é **Ollama** local com `qwen2.5:3b`, `temperature=0`. Para usar OpenAI, Groq, vLLM etc., basta trocar `LLM_BASE_URL`, `LLM_API_KEY` e `LLM_MODEL` no `.env`.

## Alternativas consideradas
- **SDKs específicos de cada provedor** — acoplamento.
- **LiteLLM** — bom, mas é mais uma camada; a API da OpenAI já é o padrão de fato.

## Consequências
- Modelos de 3B erram mais. A avaliação de fidelidade (ADR 0011) deixa isso visível e permite comparar com modelos maiores.
