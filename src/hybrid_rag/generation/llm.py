"""OpenAI-compatible LLM client (see ADR 0009)."""
import re
from functools import lru_cache

from hybrid_rag.config import get_settings
from hybrid_rag.generation.prompts import build_messages
from hybrid_rag.models import Hit
from hybrid_rag.tracing import tracer


@lru_cache
def _client():
    from openai import OpenAI

    s = get_settings()
    return OpenAI(base_url=s.llm_base_url, api_key=s.llm_api_key)


def list_models() -> list[str]:
    try:
        return sorted(m.id for m in _client().models.list())
    except Exception:
        return [get_settings().llm_model]


def chat(messages: list[dict], temperature: float = 0.0, model: str | None = None) -> str:
    model = model or get_settings().llm_model
    with tracer.start_as_current_span("llm") as span:
        span.set_attribute("llm.model", model)
        r = _client().chat.completions.create(model=model, messages=messages, temperature=temperature)
        return r.choices[0].message.content or ""


def cited_indices(answer: str, n: int) -> list[int]:
    return sorted({int(m) for m in re.findall(r"\[(\d+)\]", answer) if 1 <= int(m) <= n})


def answer(question: str, hits: list[Hit], model: str | None = None) -> dict:
    model = model or get_settings().llm_model
    text = chat(build_messages(question, hits), model=model)
    cited = cited_indices(text, len(hits))
    return {
        "answer": text,
        "model": model,
        "citations": [{"n": i, "source": hits[i - 1].source, "page": hits[i - 1].page,
                       "chunk_id": hits[i - 1].chunk_id} for i in cited],
    }
