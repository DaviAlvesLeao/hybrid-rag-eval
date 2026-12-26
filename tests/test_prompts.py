from hybrid_rag.generation.llm import cited_indices
from hybrid_rag.generation.prompts import build_messages
from hybrid_rag.models import Hit


def test_numbered_context():
    msgs = build_messages("q?", [Hit("1", "texto", "a.pdf", 3, 1.0)])
    assert "[1] (a.pdf, p. 3)" in msgs[1]["content"]


def test_valid_citations():
    assert cited_indices("x [1] y [3] z [9]", 3) == [1, 3]
