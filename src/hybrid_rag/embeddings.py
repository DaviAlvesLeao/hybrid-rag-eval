"""Embeddings multilíngues E5 (ver ADR 0006)."""
from functools import lru_cache

from hybrid_rag.config import get_settings


@lru_cache
def _model():
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(get_settings().embedding_model)


def _prefix(kind: str) -> str:
    # Modelos E5 foram treinados com esses prefixos
    return f"{kind}: " if "e5" in get_settings().embedding_model else ""


def embed_passages(texts: list[str]) -> list[list[float]]:
    p = _prefix("passage")
    return _model().encode([p + t for t in texts], normalize_embeddings=True, batch_size=32).tolist()


def embed_query(text: str) -> list[float]:
    return _model().encode(_prefix("query") + text, normalize_embeddings=True).tolist()


def dimension() -> int:
    return _model().get_sentence_embedding_dimension()
