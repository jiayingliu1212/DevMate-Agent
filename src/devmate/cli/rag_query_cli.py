import logging

from devmate.runtime.logging import setup_logging
from devmate.rag.retriever import get_retriever

logger = logging.getLogger("rag-query-cli")


def main():

    setup_logging()

    retriever = get_retriever()

    logger.info("RAG query CLI started")

    while True:

        query = input("RAG >>> ")

        if query.lower() in {"exit", "quit"}:
            break

        docs = retriever.invoke(query)

        print("\n📄 Retrieved chunks:\n")

        for i, d in enumerate(docs):
            print(f"[Chunk {i+1}]")
            print(d.page_content)
            print("-" * 40)


if __name__ == "__main__":
    main()