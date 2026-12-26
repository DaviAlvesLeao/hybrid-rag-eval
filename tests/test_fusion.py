from hybrid_rag.models import Hit
from hybrid_rag.retrieval.fusion import rrf


def h(cid, s=1.0):
    return Hit(cid, "t", "s", 1, s)


def test_document_in_both_lists_rises():
    fused = rrf([[h("a"), h("b")], [h("c"), h("b")]])
    assert fused[0].chunk_id == "b"


def test_ignores_score_scale():
    fused = rrf([[h("a", 1000)], [h("b", 0.01)]])
    assert fused[0].score == fused[1].score
