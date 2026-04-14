from __future__ import annotations

import logging.config
from pathlib import Path

import yaml


def configure_logging(path: str = "configs/logging.yaml") -> None:
    p = Path(path)
    if p.exists():
        with p.open("r", encoding="utf-8") as f:
            cfg = yaml.safe_load(f)
        logging.config.dictConfig(cfg["logging"])
    else:
        logging.basicConfig(level=logging.INFO)
