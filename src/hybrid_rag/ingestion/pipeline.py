from pathlib import Path

from hybrid_rag.config import get_settings
from hybrid_rag.ingestion.chunking import chunk_pages
from hybrid_rag.ingestion.loaders import iter_files, load_file
from hybrid_rag.retrieval import bm25_solr, vector_qdrant
from hybrid_rag.tracing import tracer


def ingest_file(path: Path, source_name: str | None = None) -> int:
    s = get_settings()
    with tracer.start_as_current_span("ingest_file") as span:
        source = source_name or path.name
        chunks = chunk_pages(source, load_file(path), s.chunk_size, s.chunk_overlap)
        span.set_attribute("rag.source", source)
        span.set_attribute("rag.chunks", len(chunks))
        if chunks:
            bm25_solr.index(chunks)
            vector_qdrant.index(chunks)
        return len(chunks)


def ingest_dir(root: Path) -> dict[str, int]:
    return {p.name: ingest_file(p) for p in iter_files(root)}
