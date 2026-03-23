from __future__ import annotations

import logging
from pathlib import Path
from typing import List

from langchain_chroma import Chroma
from langchain_core.documents import Document

from devmate.rag.embedder import get_embedder

logger = logging.getLogger(__name__)

VECTOR_DB_DIR = Path(".devmate/chroma")


def get_retriever(k: int = 3):
    """
    Load persisted vector store and create retriever.
    """

    logger.info("Loading vector store from %s", VECTOR_DB_DIR)

    embeddings = get_embedder()

    db = Chroma(
        persist_directory=str(VECTOR_DB_DIR),
        embedding_function=embeddings,
    )

    retriever = db.as_retriever(search_kwargs={"k": k})

    return retriever