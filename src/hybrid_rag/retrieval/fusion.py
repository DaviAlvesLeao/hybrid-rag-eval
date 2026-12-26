"""Reciprocal Rank Fusion (see ADR 0007)."""
from hybrid_rag.models import Hit


def rrf(rankings: list[list[Hit]], k: int = 60) -> list[Hit]:
    """score(d) = sum of 1 / (k + position) over each list. Ignores score scale."""
    fused: dict[str, Hit] = {}
    totals: dict[str, float] = {}
    for ranking in rankings:
        for rank, hit in enumerate(ranking, start=1):
            totals[hit.chunk_id] = totals.get(hit.chunk_id, 0.0) + 1.0 / (k + rank)
            if hit.chunk_id in fused:
                fused[hit.chunk_id].scores.update(hit.scores)
            else:
                fused[hit.chunk_id] = Hit(hit.chunk_id, hit.text, hit.source, hit.page, 0.0,
                                          dict(hit.scores))
    out = []
    for cid, h in fused.items():
        h.score = totals[cid]
        h.scores["rrf"] = totals[cid]
        out.append(h)
    return sorted(out, key=lambda h: h.score, reverse=True)
