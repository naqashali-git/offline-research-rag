from offline_research_rag.ingest.parsers import ParserRouter


def test_router_supports_required_extensions():
    router = ParserRouter()
    supported = set(router._map.keys())
    assert {".pdf", ".docx", ".txt", ".md", ".tex", ".pptx", ".ipynb", ".csv", ".eml"}.issubset(supported)
