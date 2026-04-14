from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str
    tags: list[str] = Field(default_factory=list)
    metadata_filters: dict[str, Any] = Field(default_factory=dict)
    top_k: int | None = None


class Citation(BaseModel):
    doc_id: str
    chunk_id: str
    title: str | None = None
    source_path: str


class QueryResponse(BaseModel):
    answer: str
    citations: list[Citation]
    grounded: bool = True


class IngestResponse(BaseModel):
    indexed_documents: int
    indexed_chunks: int
    skipped_documents: int


class DocumentInfo(BaseModel):
    doc_id: str
    title: str | None = None
    source_path: str
    doc_type: str
    tags: list[str] = Field(default_factory=list)


@dataclass
class ParsedDocument:
    source_path: str
    content: str
    metadata: dict[str, Any]
