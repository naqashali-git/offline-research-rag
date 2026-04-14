from offline_research_rag.api.dependencies import get_container
from offline_research_rag.evaluation.harness import run_eval


def main() -> None:
    c = get_container()
    metrics = run_eval("data/eval/sample_eval.yaml", c["retriever"], c["generator"])
    print(metrics)


if __name__ == "__main__":
    main()
