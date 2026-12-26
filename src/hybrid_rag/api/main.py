import shutil
import tempfile
from dataclasses import asdict
from pathlib import Path

from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel

from hybrid_rag.config import get_settings
from hybrid_rag.generation.llm import answer, list_models
from hybrid_rag.ingestion.pipeline import ingest_file
from hybrid_rag.retrieval.hybrid import Mode, retrieve
from hybrid_rag.tracing import setup_tracing

setup_tracing("hybrid-rag-api")
app = FastAPI(title="hybrid-rag-eval", version="0.1.0")


class Query(BaseModel):
    question: str
    mode: Mode = Mode.hybrid_rerank
    k: int | None = None
    model: str | None = None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/models")
def models():
    return {"default": get_settings().llm_model, "models": list_models()}


@app.post("/ingest")
def ingest(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        shutil.copyfileobj(file.file, tmp)
    try:
        n = ingest_file(Path(tmp.name), source_name=file.filename)
    finally:
        Path(tmp.name).unlink(missing_ok=True)
    return {"source": file.filename, "chunks": n}


@app.post("/search")
def search(q: Query):
    return {"hits": [asdict(h) for h in retrieve(q.question, q.mode, q.k)]}


@app.post("/ask")
def ask(q: Query):
    hits = retrieve(q.question, q.mode, q.k)
    return {**answer(q.question, hits, q.model), "hits": [asdict(h) for h in hits]}
