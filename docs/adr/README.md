# Architecture Decision Records (ADRs)

Cada ADR registra **uma decisão**: o contexto, o que foi decidido, as alternativas consideradas e as consequências.
Leia na ordem; elas seguem as 5 etapas do projeto.

| # | Decisão | Etapa |
|---|---|---|
| [0001](0001-registrar-decisoes-com-adr.md) | Registrar decisões com ADRs | — |
| [0002](0002-python-fastapi.md) | Python + FastAPI como base | 5 |
| [0003](0003-ingestao-e-chunking.md) | Ingestão por página e chunking por janela de palavras | 1 |
| [0004](0004-solr-para-bm25.md) | Apache Solr para busca léxica (BM25) | 2 |
| [0005](0005-qdrant-para-vetores.md) | Qdrant como banco vetorial | 2 |
| [0006](0006-embeddings-multilingual-e5.md) | Embeddings multilingual-e5-small | 1/2 |
| [0007](0007-fusao-rrf.md) | Fusão dos resultados com RRF | 2 |
| [0008](0008-reranker-cross-encoder.md) | Reranking com cross-encoder | 2 |
| [0009](0009-llm-api-compativel-openai.md) | LLM via API compatível com OpenAI (Ollama por padrão) | 3 |
| [0010](0010-respostas-com-citacoes.md) | Respostas obrigatoriamente com citações | 3 |
| [0011](0011-metodologia-de-avaliacao.md) | Metodologia de avaliação | 4 |
| [0012](0012-observabilidade-opentelemetry.md) | Observabilidade com OpenTelemetry + Jaeger | 5 |
| [0013](0013-docker-compose-e-ci.md) | Docker Compose e CI no GitHub Actions | 5 |

Para uma decisão nova, copie [`template.md`](template.md) com o próximo número.
Se uma decisão mudar, **não apague** a ADR antiga: marque como *Substituída por 00XX* e crie uma nova.
