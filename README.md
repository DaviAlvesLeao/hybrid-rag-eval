# hybrid-rag-eval

Question answering over documents with **hybrid RAG** (BM25 + vector search + reranking) and a **quantitative evaluation** that compares the search strategies.

> The goal is not just to answer: it is to **measure** how much each technique improves retrieval.

![CI](https://github.com/DaviAlvesLeao/hybrid-rag-eval/actions/workflows/ci.yml/badge.svg)

The code and docs are in English. The LLM prompts, the Solr text analyzer and the sample questions are in Portuguese because the system targets Portuguese documents.

## Results

<!-- Replace with the table generated in results/eval_results.md -->
| Mode | Recall@5 | MRR | Faithfulness | p50 latency (ms) |
|---|---|---|---|---|
| bm25 | – | – | – | – |
| vector | – | – | – | – |
| hybrid (RRF) | – | – | – | – |
| hybrid + rerank | – | – | – | – |

## Architecture

Solr (BM25, Portuguese analyzer) + Qdrant (multilingual-e5) → RRF → cross-encoder → LLM (Ollama) with citations → evaluation (Recall@k, MRR, LLM-as-judge). Traces in OpenTelemetry/Jaeger.
Details in [`docs/architecture.md`](docs/architecture.md). The reasoning behind each choice is in the [ADRs](docs/adr/README.md).

## Getting started

Requires Docker and [Ollama](https://ollama.com) installed on the host.

```bash
cp .env.example .env
make up          # Solr, Qdrant, Jaeger, API, UI
make model       # downloads the LLM (qwen2.5:3b) into the host's Ollama
# put PDF/DOCX files in data/raw/
make ingest
```

| Service | URL |
|---|---|
| API (Swagger) | http://localhost:8000/docs |
| UI | http://localhost:8501 |
| Jaeger | http://localhost:16686 |
| Solr | http://localhost:8983 |

### Evaluation
```bash
cp eval/dataset.example.jsonl eval/dataset.jsonl   # then write your own questions
make eval         # retrieval metrics for the 4 modes
make eval-judge   # + answer faithfulness (LLM-as-judge)
```

### Local development (API outside Docker)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[ml,ui,dev]"
docker compose up -d solr qdrant jaeger
rag ingest data/raw
uvicorn hybrid_rag.api.main:app --reload
make test
```

## Project structure
```
src/hybrid_rag/
  ingestion/   loaders, chunking, pipeline        (stage 1)
  retrieval/   bm25_solr, vector_qdrant, fusion,  (stage 2)
               reranker, hybrid
  generation/  prompts, llm                       (stage 3)
  evaluation/  metrics, judge, runner             (stage 4)
  api/         FastAPI                            (stage 5)
eval/          evaluation dataset                 (stage 4)
ui/            Streamlit
docs/          architecture, ADRs
```

## License
MIT
