PYTHON ?= python3.11
VENV ?= .venv
ACTIVATE = . $(VENV)/bin/activate

setup:
	$(PYTHON) -m venv $(VENV)
	$(ACTIVATE) && pip install --upgrade pip
	$(ACTIVATE) && pip install -e .[dev]

run-api:
	$(ACTIVATE) && uvicorn offline_research_rag.api.main:app --host 0.0.0.0 --port 8000 --reload

run-ui:
	$(ACTIVATE) && streamlit run src/offline_research_rag/ui/app.py --server.port 8501

ingest-sample:
	$(ACTIVATE) && python scripts/ingest_sample.py

reindex:
	$(ACTIVATE) && python scripts/reindex.py

eval:
	$(ACTIVATE) && python scripts/run_eval.py

test:
	$(ACTIVATE) && pytest -q

docker-up:
	docker compose up -d

docker-down:
	docker compose down
