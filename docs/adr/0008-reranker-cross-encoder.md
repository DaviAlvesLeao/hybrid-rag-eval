# 0008 — Reranking com cross-encoder

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
Embeddings (bi-encoders) codificam pergunta e trecho separadamente: é rápido, mas impreciso. Um cross-encoder lê os dois juntos e dá um score de relevância bem melhor, porém é caro demais para rodar no corpus inteiro.

## Decisão
Pipeline em dois estágios: a busca híbrida traz até 30 candidatos e o cross-encoder `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` (multilíngue, treinado no mMARCO) reordena e devolve o top-k.

## Alternativas consideradas
- **Sem rerank** — é o modo `hybrid` da avaliação, para medir o ganho.
- **Rerank por LLM** — mais lento e mais caro; possível experimento futuro.
- **bge-reranker-v2-m3** — melhor qualidade, mais pesado em CPU.

## Consequências
- Acrescenta latência (centenas de ms em CPU para 30 pares). A tabela de avaliação mostra o custo em latência ao lado do ganho em qualidade.
