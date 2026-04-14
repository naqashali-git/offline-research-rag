from __future__ import annotations

from fastapi import FastAPI, HTTPException

from offline_research_rag.api.dependencies import get_container
from offline_research_rag.core.models import DocumentInfo, IngestResponse, QueryRequest, QueryResponse

app = FastAPI(title="offline-research-rag", version="0.1.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/query", response_model=QueryResponse)
def query(req: QueryRequest) -> QueryResponse:
    c = get_container()
    retrieved = c["retriever"].retrieve(req.question, req.tags, req.metadata_filters, req.top_k)
    return c["generator"].answer(req.question, retrieved)


@app.post("/ingest", response_model=IngestResponse)
def ingest() -> IngestResponse:
    c = get_container()
    docs, chunks, skipped = c["ingest"].ingest(reindex=False)
    return IngestResponse(indexed_documents=docs, indexed_chunks=chunks, skipped_documents=skipped)


@app.post("/reindex", response_model=IngestResponse)
def reindex() -> IngestResponse:
    c = get_container()
    c["store"].recreate_collection()
    docs, chunks, skipped = c["ingest"].ingest(reindex=True)
    return IngestResponse(indexed_documents=docs, indexed_chunks=chunks, skipped_documents=skipped)


@app.get("/documents", response_model=list[DocumentInfo])
def documents() -> list[DocumentInfo]:
    c = get_container()
    return [DocumentInfo(**{
        "doc_id": d.get("doc_id"),
        "title": d.get("title"),
        "source_path": d.get("source_path", ""),
        "doc_type": d.get("doc_type", "unknown"),
        "tags": d.get("tags", []),
    }) for d in c["store"].list_documents()]


@app.get("/documents/{doc_id}", response_model=DocumentInfo)
def document(doc_id: str) -> DocumentInfo:
    c = get_container()
    d = c["store"].get_document(doc_id)
    if not d:
        raise HTTPException(status_code=404, detail="Document not found")
    return DocumentInfo(
        doc_id=d.get("doc_id"),
        title=d.get("title"),
        source_path=d.get("source_path", ""),
        doc_type=d.get("doc_type", "unknown"),
        tags=d.get("tags", []),
    )
