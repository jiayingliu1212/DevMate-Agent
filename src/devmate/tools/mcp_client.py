from __future__ import annotations

import logging
import os
from typing import Optional

import certifi
from langchain_mcp_adapters.client import MultiServerMCPClient
from devmate.runtime.config import load_config

# ⭐⭐⭐ 强制指定 TLS 证书路径（关键修复）
os.environ["SSL_CERT_FILE"] = certifi.where()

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

    # ⭐⭐⭐ docker override
    base_url = os.getenv(
        "MCP_BASE_URL",
        f"http://{mcp_cfg['host']}:{mcp_cfg['port']}/mcp",
    )

    logger.info("Connecting MCP client to %s", base_url)

    _client = MultiServerMCPClient(
        {
            "web": {
                "url": base_url,
                "transport": "http",
            }
        }
    )

    return _client