"""Leitura de arquivos em páginas de texto (ver ADR 0003)."""
from pathlib import Path

SUPPORTED = {".pdf", ".docx", ".txt", ".md"}


def load_file(path: Path) -> list[tuple[int | None, str]]:
    """Retorna [(página, texto)]. DOCX/TXT não têm página -> None."""
    ext = path.suffix.lower()
    if ext == ".pdf":
        from pypdf import PdfReader

        reader = PdfReader(str(path))
        return [(i + 1, p.extract_text() or "") for i, p in enumerate(reader.pages)]
    if ext == ".docx":
        import docx

        d = docx.Document(str(path))
        return [(None, "\n".join(p.text for p in d.paragraphs))]
    if ext in {".txt", ".md"}:
        return [(None, path.read_text(encoding="utf-8", errors="ignore"))]
    raise ValueError(f"Formato não suportado: {ext}")


def iter_files(root: Path):
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix.lower() in SUPPORTED:
            yield p
