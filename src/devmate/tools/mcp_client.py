from __future__ import annotations

import logging
from typing import Optional

from langchain_mcp_adapters.client import MultiServerMCPClient
from devmate.runtime.config import load_config

logger = logging.getLogger(__name__)

_client: Optional[MultiServerMCPClient] = None


async def get_mcp_client() -> MultiServerMCPClient:
    """
    Async singleton MCP client
    """
    global _client

    if _client is not None:
        return _client

    config = load_config()
    mcp_cfg = config["mcp"]

    url = f"http://{mcp_cfg['host']}:{mcp_cfg['port']}/mcp"

    logger.info("Connecting MCP client to %s", url)

    _client = MultiServerMCPClient(
        {
            "web": {
                "url": url,
                "transport": "http",
            }
        }
    )

    return _client