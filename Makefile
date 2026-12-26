.PHONY: up down model ingest eval eval-judge test lint
up:          ; cp -n .env.example .env || true; docker compose up -d --build
down:        ; docker compose down
model:       ; ollama pull qwen2.5:3b
ingest:      ; docker compose exec api rag ingest data/raw
eval:        ; docker compose exec api rag eval --dataset eval/dataset.jsonl
eval-judge:  ; docker compose exec api rag eval --dataset eval/dataset.jsonl --judge
test:        ; pytest -q
lint:        ; ruff check .
