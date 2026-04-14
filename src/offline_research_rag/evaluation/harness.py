from __future__ import annotations

import time
from pathlib import Path

import yaml


def run_eval(dataset_path: str, retriever, generator) -> dict:
    data = yaml.safe_load(Path(dataset_path).read_text(encoding="utf-8"))
    total = len(data.get("queries", []))
    hit = 0
    citation_ok = 0
    latencies = []
    for q in data.get("queries", []):
        start = time.perf_counter()
        retrieved = retriever.retrieve(q["question"], tags=[], metadata_filters={}, top_k=5)
        resp = generator.answer(q["question"], retrieved)
        elapsed_ms = (time.perf_counter() - start) * 1000
        latencies.append(elapsed_ms)
        doc_ids = {r.get("doc_id") for r in retrieved}
        if set(q.get("expected_doc_ids", [])).intersection(doc_ids):
            hit += 1
        if not q.get("required_citation") or ("[" in resp.answer and "]" in resp.answer):
            citation_ok += 1
    return {
        "total": total,
        "recall_at_5": hit / total if total else 0.0,
        "citation_compliance": citation_ok / total if total else 0.0,
        "avg_latency_ms": sum(latencies) / len(latencies) if latencies else 0.0,
    }
