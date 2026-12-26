"""LLM-as-judge for answer faithfulness (see ADR 0011)."""
import json
import re

# In Portuguese to match the documents and answers being judged.
PROMPT = """Você é um avaliador rigoroso. Dado o CONTEXTO e a RESPOSTA, avalie se cada
afirmação da resposta é sustentada pelo contexto.
Responda APENAS com JSON: {{"faithfulness": <0 a 1>, "justificativa": "<curta>"}}

CONTEXTO:
{context}

PERGUNTA: {question}
RESPOSTA: {answer}"""


def faithfulness(question: str, answer: str, context: str) -> float:
    from hybrid_rag.generation.llm import chat

    raw = chat([{"role": "user", "content": PROMPT.format(
        context=context, question=question, answer=answer)}])
    m = re.search(r"\{.*\}", raw, re.DOTALL)
    try:
        return float(json.loads(m.group(0))["faithfulness"]) if m else 0.0
    except (ValueError, KeyError, json.JSONDecodeError):
        return 0.0
