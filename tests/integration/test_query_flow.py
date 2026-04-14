from offline_research_rag.generation.service import GenerationService
from offline_research_rag.retrieval.service import RetrievalService


class FakeEmbedder:
    def embed(self, texts):
        return [[0.1, 0.2, 0.3] for _ in texts]


class FakeStore:
    def search(self, query_vector, top_k, filters=None):
        return [
            {
                "doc_id": "paper1_txt",
                "chunk_id": "abc123",
                "title": "Offline RAG for Private Research",
                "source_path": "examples/sample_corpus/paper1.txt",
                "text": "Strict citation prompting reduced hallucination risk.",
            }
        ]


class FakeLLM:
    def generate(self, prompt, temperature=0.0, max_tokens=512):
        return "Strict citation prompting reduced hallucination risk [paper1_txt:abc123]."


def test_basic_retrieve_and_generate():
    cfg = {"retrieval": {"top_k": 3}, "generation": {"max_context_chunks": 3, "temperature": 0.0, "max_tokens": 200}}
    retriever = RetrievalService(cfg, FakeEmbedder(), FakeStore())
    generator = GenerationService(cfg, FakeLLM())
    results = retriever.retrieve("what reduced hallucination risk", tags=[], metadata_filters={})
    resp = generator.answer("what reduced hallucination risk", results)
    assert "[paper1_txt:abc123]" in resp.answer
    assert resp.citations
