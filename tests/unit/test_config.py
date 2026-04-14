from offline_research_rag.core.config import ConfigLoader


def test_load_all_contains_expected_sections():
    cfg = ConfigLoader().load_all()
    assert "paths" in cfg
    assert "models" in cfg
    assert "ingestion" in cfg
