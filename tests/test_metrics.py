from hybrid_rag.evaluation.metrics import recall_at_k, reciprocal_rank

REL = [{"source": "a.pdf", "page": 2}, {"source": "a.pdf", "page": 5}]
HITS = [{"source": "b.pdf", "page": 1}, {"source": "a.pdf", "page": 2},
        {"source": "a.pdf", "page": 2}, {"source": "a.pdf", "page": 5}]


def test_recall():
    assert recall_at_k(HITS, REL, 2) == 0.5
    assert recall_at_k(HITS, REL, 4) == 1.0


def test_mrr():
    assert reciprocal_rank(HITS, REL) == 0.5
    assert reciprocal_rank([], REL) == 0.0
