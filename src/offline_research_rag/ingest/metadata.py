from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import yaml

REQUIRED_FIELDS = [
    "title",
    "authors",
    "year",
    "project",
    "doc_type",
    "visibility",
    "venue",
    "tags",
    "source_path",
    "version",
]


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()


def deterministic_doc_id(path: Path) -> str:
    return path.stem.replace(".", "_").replace("-", "_").lower()


def sidecar_metadata(path: Path) -> dict[str, Any]:
    sidecar = path.with_name(path.name + ".meta.yaml")
    if sidecar.exists():
        return yaml.safe_load(sidecar.read_text(encoding="utf-8")) or {}
    return {}


def merge_metadata(path: Path, extra: dict[str, Any]) -> dict[str, Any]:
    md: dict[str, Any] = {
        "title": path.stem,
        "authors": [],
        "year": None,
        "project": "default",
        "doc_type": path.suffix.lstrip(".").lower(),
        "visibility": "private",
        "venue": None,
        "tags": [],
        "source_path": str(path),
        "version": "v1",
    }
    md.update(extra)
    for key in REQUIRED_FIELDS:
        md.setdefault(key, None)
    return md
