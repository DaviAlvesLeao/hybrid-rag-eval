# hybrid-rag-eval

Perguntas e respostas sobre documentos com **RAG híbrido** (BM25 + busca vetorial + reranking) e **avaliação quantitativa** comparando as estratégias de busca.

> O objetivo não é só responder: é **medir** quanto cada técnica melhora a recuperação.

![CI](https://github.com/DaviAlvesLeao/hybrid-rag-eval/actions/workflows/ci.yml/badge.svg)

## Resultados

<!-- Substitua pela tabela gerada em results/eval_results.md -->
| Modo | Recall@5 | MRR | Faithfulness | Latência p50 (ms) |
|---|---|---|---|---|
| bm25 | – | – | – | – |
| vector | – | – | – | – |
| hybrid (RRF) | – | – | – | – |
| hybrid + rerank | – | – | – | – |

## Arquitetura

Solr (BM25, analisador PT) + Qdrant (multilingual-e5) → RRF → cross-encoder → LLM (Ollama) com citações → avaliação (Recall@k, MRR, LLM-as-judge). Traces em OpenTelemetry/Jaeger.
Detalhes em [`docs/arquitetura.md`](docs/arquitetura.md). O porquê de cada escolha está nas [ADRs](docs/adr/README.md).

## Como rodar

```bash
cp .env.example .env
make up          # Solr, Qdrant, Ollama, Jaeger, API, UI
make model       # baixa o LLM (qwen2.5:3b)
# coloque PDFs/DOCX em data/raw/
make ingest
```

| Serviço | URL |
|---|---|
| API (Swagger) | http://localhost:8000/docs |
| UI | http://localhost:8501 |
| Jaeger | http://localhost:16686 |
| Solr | http://localhost:8983 |

### Avaliação
```bash
cp eval/dataset.example.jsonl eval/dataset.jsonl   # e escreva suas perguntas
make eval         # métricas de busca dos 4 modos
make eval-judge   # + fidelidade das respostas (LLM-as-judge)
```

### Desenvolvimento local (sem Docker para a API)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[ml,ui,dev]"
docker compose up -d solr qdrant ollama jaeger
rag ingest data/raw
uvicorn hybrid_rag.api.main:app --reload
make test
```

## Estrutura
```
src/hybrid_rag/
  ingestion/   loaders, chunking, pipeline        (etapa 1)
  retrieval/   bm25_solr, vector_qdrant, fusion,  (etapa 2)
               reranker, hybrid
  generation/  prompts, llm                       (etapa 3)
  api/         FastAPI                            (etapa 5)
eval/          métricas, juiz, runner, dataset    (etapa 4)
ui/            Streamlit
docs/          arquitetura, roteiro, ADRs
```

## Licença
MIT
