from __future__ import annotations

from functools import lru_cache

from offline_research_rag.core.config import ConfigLoader
from offline_research_rag.generation.ollama_client import OllamaGenerator
from offline_research_rag.generation.service import GenerationService
from offline_research_rag.ingest.pipeline import IngestionPipeline
from offline_research_rag.retrieval.embeddings import SentenceTransformerEmbedder
from offline_research_rag.retrieval.service import RetrievalService
from offline_research_rag.retrieval.vector_store import QdrantVectorStore


@lru_cache(maxsize=1)
def get_container() -> dict:
    cfg = ConfigLoader().load_all()
    embedding_model = cfg["models"]["embedding"]["model_name"]
    normalize = cfg["models"]["embedding"].get("normalize_embeddings", True)
    embedder = SentenceTransformerEmbedder(model_name=embedding_model, normalize_embeddings=normalize)
    store = QdrantVectorStore(cfg)
    retriever = RetrievalService(cfg, embedder, store)
    llm = OllamaGenerator(
        base_url=cfg["models"]["generation"]["base_url"],
        model=cfg["models"]["generation"]["model"],
        timeout_seconds=cfg["models"]["generation"].get("request_timeout_seconds", 120),
    )
    generator = GenerationService(cfg, llm)
    ingest = IngestionPipeline(cfg, embedder, store)
    return {"config": cfg, "retriever": retriever, "generator": generator, "ingest": ingest, "store": store}
