from __future__ import annotations

import requests
import streamlit as st

API_URL = st.secrets.get("api_url", "http://localhost:8000") if hasattr(st, "secrets") else "http://localhost:8000"

st.title("offline-research-rag demo")
st.caption("Strictly grounded, citation-required answers over local corpus.")

question = st.text_area("Research question", placeholder="What improved retrieval relevance?")
tags = st.text_input("Tag filter (comma-separated)", "")

col1, col2 = st.columns(2)
with col1:
    ask = st.button("Ask")
with col2:
    reindex = st.button("Reindex (dev)")

if reindex:
    r = requests.post(f"{API_URL}/reindex", timeout=120)
    st.write(r.json())

if ask and question.strip():
    payload = {"question": question, "tags": [t.strip() for t in tags.split(",") if t.strip()]}
    resp = requests.post(f"{API_URL}/query", json=payload, timeout=120)
    resp.raise_for_status()
    data = resp.json()
    st.subheader("Answer")
    st.write(data["answer"])
    st.subheader("Citations")
    for c in data.get("citations", []):
        st.markdown(f"- `{c['doc_id']}:{c['chunk_id']}` — {c.get('title') or c.get('source_path')}")
