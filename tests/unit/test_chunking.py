from offline_research_rag.ingest.chunking import chunk_text


def test_chunk_text_deterministic_ids():
    md = {"title": "x"}
    chunks1 = chunk_text("doc1", "# A\n" + "abc " * 500, md, target_chars=200, overlap_chars=50)
    chunks2 = chunk_text("doc1", "# A\n" + "abc " * 500, md, target_chars=200, overlap_chars=50)
    assert [c["chunk_id"] for c in chunks1] == [c["chunk_id"] for c in chunks2]
