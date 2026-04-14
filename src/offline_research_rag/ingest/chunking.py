from __future__ import annotations

import hashlib
import re
from typing import Any


def split_sections(text: str) -> list[tuple[str, str]]:
    lines = text.splitlines()
    sections: list[tuple[str, list[str]]] = []
    current_title = "untitled"
    current_lines: list[str] = []
    for line in lines:
        if re.match(r"^(#{1,6}\s+|\\section\{|##\s)", line.strip()):
            sections.append((current_title, current_lines))
            current_title = line.strip()
            current_lines = []
        else:
            current_lines.append(line)
    sections.append((current_title, current_lines))
    return [(t, "\n".join(l).strip()) for t, l in sections if "\n".join(l).strip()]


def chunk_text(doc_id: str, text: str, metadata: dict[str, Any], target_chars: int, overlap_chars: int) -> list[dict[str, Any]]:
    chunks: list[dict[str, Any]] = []
    sec_idx = 0
    for section, body in split_sections(text):
        start = 0
        while start < len(body):
            end = min(len(body), start + target_chars)
            chunk_text_value = body[start:end].strip()
            if not chunk_text_value:
                break
            chunk_idx = len(chunks)
            basis = f"{doc_id}:{sec_idx}:{chunk_idx}:{hashlib.sha1(chunk_text_value.encode()).hexdigest()}"
            chunk_id = hashlib.sha1(basis.encode()).hexdigest()[:16]
            chunks.append(
                {
                    "doc_id": doc_id,
                    "chunk_id": chunk_id,
                    "text": chunk_text_value,
                    "section": section,
                    "metadata": metadata,
                }
            )
            if end == len(body):
                break
            start = max(0, end - overlap_chars)
        sec_idx += 1
    return chunks
