# 0005 — Qdrant como banco vetorial

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
Precisamos de busca por similaridade semântica sobre os embeddings dos chunks.

## Decisão
**Qdrant**, coleção `chunks`, distância cosseno. O ID do ponto é `uuid5(chunk_id)` (Qdrant exige UUID ou inteiro). O payload guarda `chunk_id`, `source`, `page` e `text`, para o retorno não depender do Solr.

## Alternativas consideradas
- **Busca vetorial do próprio Solr (dense vector)** — reduziria um serviço, mas separar os dois deixa a comparação BM25 × vetorial mais clara e mostra conhecimento de um banco vetorial dedicado.
- **pgvector** — ótimo se já houvesse Postgres; aqui não há.
- **FAISS** — biblioteca, não serviço; sem persistência nem filtros prontos.

## Consequências
- O mesmo `chunk_id` existe nos dois índices: é ele que permite a fusão (ADR 0007).
