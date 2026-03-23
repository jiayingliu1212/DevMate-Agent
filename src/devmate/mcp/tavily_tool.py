from __future__ import annotations

import logging
from functools import lru_cache
from typing import Any

from tavily import TavilyClient

from devmate.runtime.config import load_config

logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def get_tavily_client() -> TavilyClient:
    config = load_config()
    api_key = config["search"]["tavily_api_key"]

    if not api_key or api_key in {"xxx", "dummy"}:
        raise ValueError(
            "Tavily API key is missing. Please set [search].tavily_api_key "
            "in config.toml."
        )

    return TavilyClient(api_key=api_key)


def search_web(
    query: str,
    max_results: int = 5,
    topic: str = "general",
) -> dict[str, Any]:
    """
    Search the web via Tavily and return a compact, MCP-friendly payload.
    """
    if not query or not query.strip():
        raise ValueError("query must not be empty")

    client = get_tavily_client()

    logger.info(
        "Calling Tavily search. query=%s, max_results=%s, topic=%s",
        query,
        max_results,
        topic,
    )

    response = client.search(
        query=query,
        max_results=max_results,
        topic=topic,
        include_answer=True,
        include_raw_content=False,
    )

    results: list[dict[str, Any]] = []
    for item in response.get("results", []):
        results.append(
            {
                "title": item.get("title"),
                "url": item.get("url"),
                "content": item.get("content"),
                "score": item.get("score"),
            }
        )

    payload = {
        "query": response.get("query", query),
        "answer": response.get("answer"),
        "results": results,
        "response_time": response.get("response_time"),
    }

    logger.info("Tavily search completed. result_count=%s", len(results))
    return payload

