from __future__ import annotations

import logging
from typing import List

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

logger = logging.getLogger(__name__)


def chunk_documents(
    documents: List[Document],
    chunk_size: int = 500,
    chunk_overlap: int = 100,
) -> List[Document]:
    """
    Split documents into smaller chunks for embedding.

    Args:
        documents: raw loaded documents
        chunk_size: size of each chunk
        chunk_overlap: overlap between chunks

    Returns:
        chunked documents
    """

    logger.info(
        "Chunking %s documents (size=%s overlap=%s)",
        len(documents),
        chunk_size,
        chunk_overlap,
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ".", " ", ""],
    )

    chunks = splitter.split_documents(documents)

    logger.info("Generated %s chunks", len(chunks))

    return chunks