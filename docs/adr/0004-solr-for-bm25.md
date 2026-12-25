# 0004 — Apache Solr for lexical search (BM25)

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
Vector search misses exact terms (article numbers, acronyms, proper names, codes). BM25 lexical search solves this.

## Decision
Use **Apache Solr 9** with the `docs` core created by `solr-precreate` (`_default` configset). The text goes into the `*_txt_pt` dynamic field, which already uses the Portuguese analyzer (stopwords and stemming). Queries use `edismax` with `q.op=OR`.

## Alternatives considered
- **Elasticsearch/OpenSearch** — equivalent; Solr is what I already use at work, so I can justify every setting.
- **In-memory rank_bm25** — simple, but it neither scales nor persists.

## Consequences
- One more service in Compose (≈500 MB of RAM).
- No schema to maintain: we use dynamic fields (`*_s`, `*_i`, `*_txt_pt`).
