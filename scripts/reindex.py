from offline_research_rag.api.dependencies import get_container


def main() -> None:
    c = get_container()
    c["store"].recreate_collection()
    docs, chunks, skipped = c["ingest"].ingest(reindex=True)
    print({"indexed_documents": docs, "indexed_chunks": chunks, "skipped_documents": skipped})


if __name__ == "__main__":
    main()
