# Deployment

## Local (non-Docker)
- Install Python 3.11 and local services (Qdrant, Ollama).
- `make setup`
- Update `.env` and YAML configs.
- `make ingest-sample`, `make run-api`, `make run-ui`.

## Docker Compose
- `make docker-up`
- Pull Ollama model: `ollama pull qwen2.5:7b-instruct`.
- Run ingest/API/UI from host venv or add app container later.

## Production-style Ubuntu migration
- Use systemd units for API/UI.
- Pin model and embedding configs in YAML.
- Mount external private corpus read-only.
- Persist `data/indexes` to dedicated volume.
