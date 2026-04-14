# Evaluation

## Scope
v1 focuses on retrieval relevance, citation presence, and latency tracking.

## Dataset format
See `data/eval/sample_eval.yaml`.

## Metrics
- Recall@k for expected document IDs.
- Mean retrieval latency (ms).
- Citation compliance rate.

## Run
```bash
make eval
```
