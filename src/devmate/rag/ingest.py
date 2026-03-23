import logging

from devmate.rag.loader import load_documents
from devmate.rag.chunker import chunk_documents
from devmate.rag.vector_store import persist_documents

logger = logging.getLogger(__name__)


def run_ingestion(docs_path: str) -> None:
    logger.info("Starting RAG ingestion pipeline")

    docs = load_documents(docs_path)
    chunks = chunk_documents(docs)

    persist_documents(chunks)

    logger.info("RAG ingestion finished")

