# offline-research-rag

Local-first, fully offline Retrieval-Augmented Generation (RAG) for private research corpora.

## Highlights
- **Offline by design**: no cloud inference/retrieval dependencies.
- **Grounded answering**: answers only from retrieved evidence, with citations.
- **Defensive ingestion**: handles messy files + sidecar metadata YAML.
- **Portable architecture**: laptop-first defaults, server-ready layout.
- **Dual runtime**: local Python execution and Docker Compose stack.

## Tech Stack (locked)
- Python 3.11
- FastAPI + Uvicorn
- Streamlit
- Qdrant
- Ollama
- sentence-transformers
- PyMuPDF
- python-docx
- pytest
- Docker Compose
- YAML configuration

## Quickstart (No Docker)
1. Create virtual env and install dependencies:
   ```bash
   make setup
   ```
2. Copy env file and adjust values:
   ```bash
   cp .env.example .env
   ```
3. Start Qdrant + Ollama locally (or via Docker services).
4. Ingest sample corpus:
   ```bash
   make ingest-sample
   ```
5. Run API:
   ```bash
   make run-api
   ```
6. Run UI:
   ```bash
   make run-ui
   ```

## Docker Quickstart
```bash
make docker-up
make ingest-sample
make run-api
make run-ui
```

## Privacy posture
- Real corpus stays **outside** this repository.
- Configure corpus paths in `configs/app.yaml` and `.env`.
- Runtime artifacts are excluded from git.

## Documentation
- Architecture: `docs/architecture.md`
- Deployment: `docs/deployment.md`
- Evaluation: `docs/evaluation.md`
- Runbooks: `docs/runbooks/`
- ADRs: `docs/adr/`

## License
MIT (`LICENSE`)
