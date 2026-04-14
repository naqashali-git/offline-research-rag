# Ingestion Runbook

- Configure external corpus path in `configs/app.yaml` or `RAG_CORPUS_PATH` env.
- Add sidecar metadata with `<filename>.meta.yaml`.
- Run `python scripts/ingest_sample.py` for example data or call `POST /ingest`.
- Use `POST /reindex` after major corpus changes.
