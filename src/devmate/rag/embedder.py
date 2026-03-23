from __future__ import annotations

import logging
from langchain_ollama import OllamaEmbeddings
from devmate.runtime.config import load_config

logger = logging.getLogger(__name__)


def get_embedder() -> OllamaEmbeddings:
    config = load_config()
    model_cfg = config["model"]

    model_name = model_cfg["embedding_model_name"]
    base_url = model_cfg["ai_base_url"]

    logger.info("Initializing LOCAL embedding model: %s", model_name)

    return OllamaEmbeddings(
        model=model_name,
        base_url=base_url,
    )