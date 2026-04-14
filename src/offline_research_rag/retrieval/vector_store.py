from __future__ import annotations

from typing import Any

from qdrant_client import QdrantClient
from qdrant_client.http import models as qm


class QdrantVectorStore:
    def __init__(self, config: dict, vector_size: int = 384) -> None:
        self.collection = config["retrieval"]["collection_name"]
        qdrant_url = config.get("qdrant_url")
        if qdrant_url:
            self.client = QdrantClient(url=qdrant_url)
        else:
            self.client = QdrantClient(path=config["paths"]["qdrant_local_path"])
        if not self.client.collection_exists(self.collection):
            self.client.create_collection(
                self.collection,
                vectors_config=qm.VectorParams(size=vector_size, distance=qm.Distance.COSINE),
            )

    def upsert_chunks(self, chunks: list[dict[str, Any]], vectors: list[list[float]]) -> None:
        points = []
        for c, v in zip(chunks, vectors, strict=True):
            payload = {
                **c["metadata"],
                "doc_id": c["doc_id"],
                "chunk_id": c["chunk_id"],
                "text": c["text"],
                "section": c.get("section"),
            }
            points.append(qm.PointStruct(id=self._point_id(c["chunk_id"]), vector=v, payload=payload))
        self.client.upsert(collection_name=self.collection, points=points)

    def search(self, query_vector: list[float], top_k: int, filters: dict | None = None) -> list[dict[str, Any]]:
        q_filter = self._to_filter(filters or {})
        points = self.client.search(
            collection_name=self.collection,
            query_vector=query_vector,
            limit=top_k,
            query_filter=q_filter,
        )
        return [{"score": p.score, **(p.payload or {})} for p in points]

    def list_documents(self, limit: int = 100) -> list[dict[str, Any]]:
        points, _ = self.client.scroll(collection_name=self.collection, limit=limit, with_payload=True)
        docs = {}
        for p in points:
            payload = p.payload or {}
            doc_id = payload.get("doc_id")
            if doc_id and doc_id not in docs:
                docs[doc_id] = payload
        return list(docs.values())

    def get_document(self, doc_id: str) -> dict[str, Any] | None:
        docs = [d for d in self.list_documents(limit=1000) if d.get("doc_id") == doc_id]
        return docs[0] if docs else None

    def recreate_collection(self, vector_size: int = 384) -> None:
        self.client.recreate_collection(
            collection_name=self.collection,
            vectors_config=qm.VectorParams(size=vector_size, distance=qm.Distance.COSINE),
        )

    @staticmethod
    def _point_id(chunk_id: str) -> int:
        return int(chunk_id[:12], 16)

    @staticmethod
    def _to_filter(filters: dict[str, Any]) -> qm.Filter | None:
        must = []
        tags = filters.get("tags")
        if tags:
            must.append(qm.FieldCondition(key="tags", match=qm.MatchAny(any=tags)))
        for k, v in filters.items():
            if k == "tags":
                continue
            must.append(qm.FieldCondition(key=k, match=qm.MatchValue(value=v)))
        return qm.Filter(must=must) if must else None
