from __future__ import annotations


class RetrievalService:
    def __init__(self, config: dict, embedder, vector_store) -> None:
        self.config = config
        self.embedder = embedder
        self.vector_store = vector_store

    def retrieve(self, question: str, tags: list[str], metadata_filters: dict, top_k: int | None = None) -> list[dict]:
        vec = self.embedder.embed([question])[0]
        merged = {**metadata_filters}
        if tags:
            merged["tags"] = tags
        k = top_k or self.config["retrieval"]["top_k"]
        return self.vector_store.search(vec, top_k=k, filters=merged)
