# 0007 — Fusão dos resultados com RRF

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
O BM25 devolve scores sem limite superior (ex.: 12,7). O cosseno fica entre -1 e 1. Somar ou fazer média desses números não faz sentido.

## Decisão
**Reciprocal Rank Fusion**: `score(d) = Σ 1 / (60 + posição de d em cada lista)`. Usa só a **posição** do documento em cada lista, não o score. Cada busca traz `CANDIDATES=30` resultados antes da fusão. Implementação em `retrieval/fusion.py`, com testes.

## Alternativas consideradas
- **Combinação linear com normalização min-max** — exige calibrar um peso α por dataset e é sensível a outliers.
- **Só vetorial** ou **só BM25** — são justamente os baselines da avaliação.

## Consequências
- Sem hiperparâmetro para calibrar (k=60 é o valor do artigo original de Cormack et al., 2009).
- Documentos que aparecem nas duas listas sobem naturalmente.
