# Architecture

## Overview
`offline-research-rag` separates ingestion, retrieval, and generation for maintainability and future reranking.

## Components
- **Ingestion pipeline**: file discovery, parser routing, metadata merge, chunking, embedding, indexing.
- **Vector store**: Qdrant collection for chunk vectors + payload metadata.
- **Generation**: Ollama client with strict grounded prompt templates.
- **API**: FastAPI endpoints for health/query/ingest/reindex/document listing.
- **UI**: Streamlit app for local demo and developer workflows.

## Data flow
1. Discover local corpus files from configured external paths.
2. Parse supported document types.
3. Merge inferred metadata + sidecar YAML metadata.
4. Chunk section-aware text.
5. Embed chunks using sentence-transformers.
6. Upsert into Qdrant with deterministic IDs.
7. Retrieve top-k chunks with optional metadata filters.
8. Generate grounded answer with citations.

## Security & privacy
- No cloud APIs.
- Private corpus not committed to repository.
- Structured logs avoid sensitive raw text.
