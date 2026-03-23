from __future__ import annotations

import logging
from pathlib import Path
from typing import List

from langchain_core.documents import Document

logger = logging.getLogger(__name__)


SUPPORTED_EXTENSIONS = {".txt", ".md"}


def load_documents(docs_path: str) -> List[Document]:
    """
    Load all supported documents from a directory.

    Args:
        docs_path: path to documents folder

    Returns:
        List[Document]
    """

    base_path = Path(docs_path)

    if not base_path.exists():
        raise FileNotFoundError(f"Docs path not found: {docs_path}")

    documents: List[Document] = []

    for file in base_path.rglob("*"):
        if file.suffix.lower() in SUPPORTED_EXTENSIONS:
            logger.info("Loading document: %s", file)

            text = file.read_text(encoding="utf-8")

            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": str(file),
                        "file_name": file.name,
                    },
                )
            )

    logger.info("Loaded %s documents", len(documents))

    return documents

