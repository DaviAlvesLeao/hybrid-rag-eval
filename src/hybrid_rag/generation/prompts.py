"""Prompt with numbered context for citations (see ADR 0010)."""
from hybrid_rag.models import Hit

# Prompts are in Portuguese because the documents and questions are too.
SYSTEM = (
    "Você é um assistente que responde SOMENTE com base nos trechos fornecidos. "
    "Cite as fontes no formato [n] logo após cada afirmação. "
    "Se a resposta não estiver nos trechos, diga: 'Não encontrei essa informação nos documentos.' "
    "Responda em português, de forma objetiva."
)


def format_context(hits: list[Hit]) -> str:
    parts = []
    for i, h in enumerate(hits, start=1):
        loc = f"{h.source}" + (f", p. {h.page}" if h.page else "")
        parts.append(f"[{i}] ({loc})\n{h.text}")
    return "\n\n".join(parts)


def build_messages(question: str, hits: list[Hit]) -> list[dict]:
    user = f"Trechos:\n{format_context(hits)}\n\nPergunta: {question}"
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]
