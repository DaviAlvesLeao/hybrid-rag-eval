"""BM25 lexical search on Apache Solr (see ADR 0004)."""
import httpx

from hybrid_rag.config import get_settings
from hybrid_rag.models import Chunk, Hit

TEXT_FIELD = "text_txt_pt"  # dynamic field from the _default configset, Portuguese analyzer


def index(chunks: list[Chunk]) -> None:
    docs = [
        {"id": c.id, "doc_id_s": c.doc_id, "source_s": c.source,
         "page_i": c.page or 0, TEXT_FIELD: c.text}
        for c in chunks
    ]
    r = httpx.post(f"{get_settings().solr_url}/update?commit=true", json=docs, timeout=60)
    r.raise_for_status()


def search(query: str, k: int) -> list[Hit]:
    params = {"q": query, "defType": "edismax", "qf": TEXT_FIELD, "q.op": "OR",
              "rows": k, "fl": f"id,source_s,page_i,{TEXT_FIELD},score", "wt": "json"}
    r = httpx.get(f"{get_settings().solr_url}/select", params=params, timeout=30)
    r.raise_for_status()
    hits = []
    for d in r.json()["response"]["docs"]:
        text = d[TEXT_FIELD]
        text = text[0] if isinstance(text, list) else text
        hits.append(Hit(d["id"], text, d["source_s"], d.get("page_i") or None, d["score"],
                        {"bm25": d["score"]}))
    return hits


def clear() -> None:
    httpx.post(f"{get_settings().solr_url}/update?commit=true",
               json={"delete": {"query": "*:*"}}, timeout=30).raise_for_status()
