"""Retrieval metrics (see ADR 0011). Pure Python, no dependencies."""


def _key(source: str, page) -> tuple[str, int]:
    return (source, int(page or 0))


def is_relevant(hit: dict, relevant: list[dict]) -> bool:
    """Relevance by (file, page): independent of the chosen chunking."""
    keys = {_key(r["source"], r.get("page")) for r in relevant}
    return _key(hit["source"], hit.get("page")) in keys


def recall_at_k(hits: list[dict], relevant: list[dict], k: int) -> float:
    if not relevant:
        return 0.0
    found = {_key(h["source"], h.get("page")) for h in hits[:k] if is_relevant(h, relevant)}
    return len(found) / len({_key(r["source"], r.get("page")) for r in relevant})


def reciprocal_rank(hits: list[dict], relevant: list[dict]) -> float:
    for i, h in enumerate(hits, start=1):
        if is_relevant(h, relevant):
            return 1.0 / i
    return 0.0


def mean(xs: list[float]) -> float:
    return sum(xs) / len(xs) if xs else 0.0
