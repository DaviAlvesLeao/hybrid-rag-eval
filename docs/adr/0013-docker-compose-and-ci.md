# 0013 — Docker Compose and CI on GitHub Actions

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
Anyone evaluating the repository needs to start everything with one command, and the code needs a minimum quality guarantee.

## Decision
- `docker-compose.yml` starts Solr, Qdrant, Jaeger, the API and the UI. Ollama runs on the host. `make up`, `make model`, `make ingest` and `make eval` cover the workflow.
- The image installs **CPU-only** PyTorch (pytorch.org index) to avoid downloading ~2 GB of CUDA.
- The Hugging Face model cache lives in a volume (`models`), so models are not downloaded again on every build.
- **CI** runs `ruff` and `pytest` without the ML dependencies (the tests cover pure logic: chunking, RRF, metrics and prompts) and then builds the Docker image.

## Alternatives considered
- **Integration tests against the services in CI** — more complete, but slow; left as a future improvement (using Actions `services:`).

## Consequences
- CI runs in under 1 minute.
- A search quality regression is caught by `make eval`, not by CI.
