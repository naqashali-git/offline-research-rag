from __future__ import annotations

import json
from pathlib import Path

from offline_research_rag.ingest.chunking import chunk_text
from offline_research_rag.ingest.metadata import deterministic_doc_id, file_hash, merge_metadata, sidecar_metadata
from offline_research_rag.ingest.parsers import ParserRouter


class IngestionPipeline:
    def __init__(self, config: dict, embedder, vector_store) -> None:
        self.config = config
        self.embedder = embedder
        self.vector_store = vector_store
        self.router = ParserRouter()

    def _load_state(self) -> dict:
        p = Path(self.config["paths"]["processed_state_path"])
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
        return {}

    def _save_state(self, state: dict) -> None:
        p = Path(self.config["paths"]["processed_state_path"])
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(state, indent=2), encoding="utf-8")

    def ingest(self, reindex: bool = False) -> tuple[int, int, int]:
        include_ext = {e.lower() for e in self.config["ingestion"]["include_extensions"]}
        state = {} if reindex else self._load_state()
        indexed_docs = 0
        indexed_chunks = 0
        skipped = 0

        for base in self.config["paths"]["corpus_paths"]:
            for path in Path(base).rglob("*"):
                if not path.is_file() or path.suffix.lower() not in include_ext:
                    continue
                fhash = file_hash(path)
                if state.get(str(path)) == fhash:
                    skipped += 1
                    continue
                content = self.router.parse(path)
                md = merge_metadata(path, sidecar_metadata(path))
                doc_id = deterministic_doc_id(path)
                chunks = chunk_text(
                    doc_id=doc_id,
                    text=content,
                    metadata=md,
                    target_chars=self.config["ingestion"]["chunking"]["target_chars"],
                    overlap_chars=self.config["ingestion"]["chunking"]["overlap_chars"],
                )
                vectors = self.embedder.embed([c["text"] for c in chunks])
                self.vector_store.upsert_chunks(chunks, vectors)
                state[str(path)] = fhash
                indexed_docs += 1
                indexed_chunks += len(chunks)
        self._save_state(state)
        return indexed_docs, indexed_chunks, skipped
