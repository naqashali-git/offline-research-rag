# Server Migration Runbook

- Keep same repository and YAML configs.
- Update paths for mounted corpus and persistent indexes.
- Swap to stronger Ollama model tag in `configs/models.yaml`.
- Optionally increase chunk and top-k settings after benchmarking.
