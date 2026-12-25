"""Busca vetorial no Qdrant (ver ADR 0005)."""
import uuid
from functools import lru_cache

from hybrid_rag import embeddings
from hybrid_rag.config import get_settings
from hybrid_rag.models import Chunk, Hit


@lru_cache
def _client():
    from qdrant_client import QdrantClient

    return QdrantClient(url=get_settings().qdrant_url)


def _ensure_collection():
    from qdrant_client.models import Distance, VectorParams

    name = get_settings().qdrant_collection
    if not _client().collection_exists(name):
        _client().create_collection(
            name, vectors_config=VectorParams(size=embeddings.dimension(), distance=Distance.COSINE))


def index(chunks: list[Chunk]) -> None:
    from qdrant_client.models import PointStruct

    _ensure_collection()
    vectors = embeddings.embed_passages([c.text for c in chunks])
    points = [
        PointStruct(id=str(uuid.uuid5(uuid.NAMESPACE_URL, c.id)), vector=v,
                    payload={"chunk_id": c.id, "source": c.source, "page": c.page, "text": c.text})
        for c, v in zip(chunks, vectors, strict=True)
    ]
    _client().upsert(get_settings().qdrant_collection, points=points)


def search(query: str, k: int) -> list[Hit]:
    _ensure_collection()
    res = _client().query_points(get_settings().qdrant_collection,
                                 query=embeddings.embed_query(query), limit=k).points
    return [Hit(p.payload["chunk_id"], p.payload["text"], p.payload["source"],
                p.payload.get("page"), p.score, {"vector": p.score}) for p in res]


def clear() -> None:
    name = get_settings().qdrant_collection
    if _client().collection_exists(name):
        _client().delete_collection(name)
