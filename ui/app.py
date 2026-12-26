import os

import httpx
import streamlit as st

API = os.getenv("API_URL", "http://localhost:8000")
st.set_page_config(page_title="hybrid-rag-eval", layout="wide")
st.title("Hybrid RAG")


@st.cache_data(ttl=60)
def get_models() -> tuple[str, list[str]]:
    try:
        r = httpx.get(f"{API}/models", timeout=10).json()
        return r["default"], r["models"] or [r["default"]]
    except httpx.HTTPError:
        return "", []


with st.sidebar:
    mode = st.selectbox("Search mode", ["hybrid_rerank", "hybrid", "vector", "bm25"])
    k = st.slider("Top-k", 1, 10, 5)
    default, models = get_models()
    if default and default not in models:
        models = [default, *models]
    model = st.selectbox("LLM model", models, index=models.index(default) if default else 0)
    if st.button("Refresh models"):
        get_models.clear()
        st.rerun()
    up = st.file_uploader("Add document", type=["pdf", "docx", "txt", "md"])
    if up and st.button("Index"):
        r = httpx.post(f"{API}/ingest", files={"file": (up.name, up.getvalue())}, timeout=600)
        st.success(f"{r.json()['chunks']} chunks indexed")

q = st.text_input("Question")
if q:
    with st.spinner("Searching..."):
        r = httpx.post(f"{API}/ask", json={"question": q, "mode": mode, "k": k, "model": model},
                       timeout=300).json()
    st.caption(f"Model: {r.get('model', model)}")
    st.markdown(r["answer"])
    st.subheader("Retrieved chunks")
    for i, h in enumerate(r["hits"], start=1):
        page = f", p. {h['page']}" if h["page"] else ""
        with st.expander(f"[{i}] {h['source']}{page}  ·  score {h['score']:.3f}"):
            st.write(h["text"])
            st.json(h["scores"])
