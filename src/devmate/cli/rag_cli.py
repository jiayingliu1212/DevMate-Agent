import logging

from devmate.runtime.logging import setup_logging
from devmate.rag.loader import load_documents
from devmate.rag.chunker import chunk_documents


def main():
    setup_logging()
    logger = logging.getLogger("rag-cli")

    docs = load_documents("docs")
    chunks = chunk_documents(docs)

    logger.info("First chunk preview:")
    print(chunks[0].page_content)


if __name__ == "__main__":
    main()