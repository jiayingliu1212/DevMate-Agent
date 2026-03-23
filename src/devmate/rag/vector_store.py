from __future__ import annotations

import logging
from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma

from devmate.rag.embedder import get_embedder

logger = logging.getLogger(__name__)


VECTOR_DB_DIR = Path(".devmate/chroma")


def persist_documents(chunks: List[Document]) -> None:
    """
    Create or update vector database.
    """

    logger.info("Persisting %s chunks to vector store", len(chunks))

    embeddings = get_embedder()

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(VECTOR_DB_DIR),
    )

    db.persist()

    logger.info("Vector store persisted at %s", VECTOR_DB_DIR)


def load_vector_store() -> Chroma:
    """
    Load existing vector database.
    """

    logger.info("Loading vector store")

    embeddings = get_embedder()

    db = Chroma(
        persist_directory=str(VECTOR_DB_DIR),
        embedding_function=embeddings,
    )

    return db

