"""Cross-encoder reranking (see ADR 0008)."""
from functools import lru_cache

from hybrid_rag.config import get_settings
from hybrid_rag.models import Hit


@lru_cache
def _model():
    from sentence_transformers import CrossEncoder

    return CrossEncoder(get_settings().reranker_model)


def rerank(query: str, hits: list[Hit], k: int) -> list[Hit]:
    if not hits:
        return []
    scores = _model().predict([(query, h.text) for h in hits])
    for h, s in zip(hits, scores, strict=True):
        h.score = float(s)
        h.scores["rerank"] = float(s)
    return sorted(hits, key=lambda h: h.score, reverse=True)[:k]
