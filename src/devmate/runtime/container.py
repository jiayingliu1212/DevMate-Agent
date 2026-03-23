from __future__ import annotations

import logging

from langchain_ollama import ChatOllama

from devmate.runtime.config import load_config

logger = logging.getLogger(__name__)


def get_llm():
    """
    Create local LLM client (Ollama)
    """

    config = load_config()
    model_cfg = config["model"]

    logger.info(
        "Initializing LOCAL LLM: %s",
        model_cfg["model_name"],
    )

    llm = ChatOllama(
        model=model_cfg["model_name"],
        base_url=model_cfg["ai_base_url"],
        temperature=0.2,
    )

    return llm