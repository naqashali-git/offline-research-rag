from pathlib import Path

from offline_research_rag.ingest.metadata import deterministic_doc_id, merge_metadata


def test_doc_id_is_stable(tmp_path: Path):
    p = tmp_path / "My-File.txt"
    p.write_text("x")
    assert deterministic_doc_id(p) == "my_file"


def test_metadata_has_required_fields(tmp_path: Path):
    p = tmp_path / "a.txt"
    p.write_text("x")
    md = merge_metadata(p, {})
    for key in ["title", "authors", "year", "tags", "source_path"]:
        assert key in md
