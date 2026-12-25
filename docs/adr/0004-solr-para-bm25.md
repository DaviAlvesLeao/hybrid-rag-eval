# 0004 — Apache Solr para busca léxica (BM25)

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
A busca vetorial erra em termos exatos (números de artigo, siglas, nomes próprios, códigos). A busca léxica BM25 resolve isso.

## Decisão
Usar **Apache Solr 9** com o core `docs` criado pelo `solr-precreate` (configset `_default`). O texto vai no campo dinâmico `*_txt_pt`, que já usa o analisador de português (stopwords e stemming). Consulta com `edismax`, `q.op=OR`.

## Alternativas consideradas
- **Elasticsearch/OpenSearch** — equivalentes; Solr é o que já uso no trabalho, então consigo justificar cada configuração.
- **rank_bm25 em memória** — simples, mas não escala nem persiste.

## Consequências
- Mais um serviço no Compose (≈500 MB de RAM).
- Nenhum schema para manter: usamos campos dinâmicos (`*_s`, `*_i`, `*_txt_pt`).
