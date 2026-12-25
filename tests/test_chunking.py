import pytest

from hybrid_rag.ingestion.chunking import chunk_pages, normalize, split_words


def test_normalize_joins_hyphenated_words():
    assert normalize("licita-\nção   pública") == "licitação pública"


def test_split_with_overlap():
    text = " ".join(str(i) for i in range(10))
    parts = split_words(text, size=4, overlap=2)
    assert parts[0] == "0 1 2 3"
    assert parts[1] == "2 3 4 5"
    assert parts[-1].endswith("9")


def test_invalid_overlap():
    with pytest.raises(ValueError):
        split_words("a b c", 2, 2)


def test_stable_ids():
    a = chunk_pages("x.pdf", [(1, "a b c d e")], 3, 1)
    b = chunk_pages("x.pdf", [(1, "a b c d e")], 3, 1)
    assert [c.id for c in a] == [c.id for c in b]
    assert a[0].page == 1
