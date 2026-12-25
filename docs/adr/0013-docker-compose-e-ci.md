# 0013 — Docker Compose e CI no GitHub Actions

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
Quem avalia o repositório precisa subir tudo com um comando, e o código precisa ter garantia mínima de qualidade.

## Decisão
- `docker-compose.yml` sobe Solr, Qdrant, Ollama, Jaeger, API e UI. `make up`, `make model`, `make ingest` e `make eval` cobrem o fluxo.
- A imagem instala o PyTorch **CPU-only** (índice do pytorch.org) para não baixar ~2 GB de CUDA.
- O cache de modelos do Hugging Face fica num volume (`models`), para não baixar de novo a cada build.
- A **CI** roda `ruff` e `pytest` sem as dependências de ML (os testes cobrem a lógica pura: chunking, RRF, métricas e prompts) e depois faz o build da imagem Docker.

## Alternativas consideradas
- **Testes de integração com os serviços na CI** — mais completos, mas lentos; ficam como melhoria futura (com `services:` do Actions).

## Consequências
- A CI roda em menos de 1 minuto.
- Uma regressão de qualidade da busca não é pega pela CI, e sim pelo `make eval`.
