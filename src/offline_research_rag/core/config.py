from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml


class ConfigLoader:
    def __init__(self, root: Path | None = None) -> None:
        self.root = root or Path.cwd()

    def load_yaml(self, path: str) -> dict[str, Any]:
        p = Path(path)
        if not p.is_absolute():
            p = self.root / p
        with p.open("r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}

    def load_all(self) -> dict[str, Any]:
        app_cfg = self.load_yaml(os.getenv("APP_CONFIG", "configs/app.yaml"))
        models_cfg = self.load_yaml(os.getenv("MODELS_CONFIG", "configs/models.yaml"))
        ing_cfg = self.load_yaml(os.getenv("INGESTION_CONFIG", "configs/ingestion.yaml"))
        return self._apply_env_overrides({**app_cfg, **models_cfg, **ing_cfg})

    def _apply_env_overrides(self, cfg: dict[str, Any]) -> dict[str, Any]:
        corpus = os.getenv("RAG_CORPUS_PATH")
        if corpus:
            cfg.setdefault("paths", {})["corpus_paths"] = [corpus]
        qdrant_url = os.getenv("RAG_QDRANT_URL")
        if qdrant_url:
            cfg["qdrant_url"] = qdrant_url
        ollama_url = os.getenv("RAG_OLLAMA_URL")
        if ollama_url:
            cfg.setdefault("models", {}).setdefault("generation", {})["base_url"] = ollama_url
        return cfg
