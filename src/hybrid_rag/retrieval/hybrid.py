"""Orchestrates the 4 search modes compared in the evaluation."""
from enum import StrEnum

from hybrid_rag.config import get_settings
from hybrid_rag.models import Hit
from hybrid_rag.retrieval import bm25_solr, vector_qdrant
from hybrid_rag.retrieval.fusion import rrf
from hybrid_rag.tracing import tracer


class Mode(StrEnum):
    bm25 = "bm25"
    vector = "vector"
    hybrid = "hybrid"
    hybrid_rerank = "hybrid_rerank"


def retrieve(query: str, mode: Mode = Mode.hybrid_rerank, k: int | None = None) -> list[Hit]:
    s = get_settings()
    k = k or s.top_k
    with tracer.start_as_current_span("retrieve") as span:
        span.set_attribute("rag.mode", mode.value)
        if mode == Mode.bm25:
            hits = bm25_solr.search(query, k)
        elif mode == Mode.vector:
            hits = vector_qdrant.search(query, k)
        else:
            with tracer.start_as_current_span("bm25"):
                lex = bm25_solr.search(query, s.candidates)
            with tracer.start_as_current_span("vector"):
                vec = vector_qdrant.search(query, s.candidates)
            hits = rrf([lex, vec])
            if mode == Mode.hybrid_rerank:
                from hybrid_rag.retrieval.reranker import rerank

                with tracer.start_as_current_span("rerank"):
                    hits = rerank(query, hits[: s.candidates], k)
            hits = hits[:k]
        span.set_attribute("rag.hits", len(hits))
        return hits
