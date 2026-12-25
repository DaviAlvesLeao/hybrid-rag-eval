"""Chunking por janela de palavras com sobreposição (ver ADR 0003)."""
import hashlib
import re

from hybrid_rag.models import Chunk


def normalize(text: str) -> str:
    text = text.replace("\u00ad", "")
    text = re.sub(r"-\n(\w)", r"\1", text)  # junta palavras hifenizadas na quebra
    return re.sub(r"\s+", " ", text).strip()


def split_words(text: str, size: int, overlap: int) -> list[str]:
    if overlap >= size:
        raise ValueError("overlap deve ser menor que size")
    words = normalize(text).split(" ")
    if words == [""]:
        return []
    step = size - overlap
    out = []
    for start in range(0, len(words), step):
        out.append(" ".join(words[start : start + size]))
        if start + size >= len(words):
            break
    return out


def doc_id_for(source: str) -> str:
    return hashlib.sha1(source.encode()).hexdigest()[:12]


def chunk_pages(source: str, pages, size: int, overlap: int) -> list[Chunk]:
    doc_id = doc_id_for(source)
    chunks = []
    for page, text in pages:
        for i, piece in enumerate(split_words(text, size, overlap)):
            chunks.append(Chunk(f"{doc_id}-{page or 0}-{i}", doc_id, source, page, piece))
    return chunks
