from __future__ import annotations

from sentence_transformers import SentenceTransformer


class SentenceTransformerEmbedder:
    def __init__(self, model_name: str, normalize_embeddings: bool = True) -> None:
        self.model = SentenceTransformer(model_name)
        self.normalize_embeddings = normalize_embeddings

    def embed(self, texts: list[str]) -> list[list[float]]:
        vecs = self.model.encode(texts, normalize_embeddings=self.normalize_embeddings)
        return [v.tolist() for v in vecs]
