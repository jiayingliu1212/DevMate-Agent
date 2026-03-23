from __future__ import annotations

import logging

from fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import JSONResponse

from devmate.mcp.tavily_tool import search_web
from devmate.runtime.config import load_config
from devmate.runtime.logging import setup_logging

logger = logging.getLogger(__name__)

mcp = FastMCP("DevMate MCP Server")


@mcp.tool
def search_web_tool(
    query: str,
    max_results: int = 5,
    topic: str = "general",
) -> dict:
    """
    Search the web with Tavily.

    Args:
        query: User search query.
        max_results: Maximum number of results to return.
        topic: Search topic. Common values: general, news, finance.
    """
    return search_web(
        query=query,
        max_results=max_results,
        topic=topic,
    )


@mcp.custom_route("/health", methods=["GET"])
async def health_check(request: Request) -> JSONResponse:
    return JSONResponse({"status": "ok", "service": "devmate-mcp"})


def main() -> None:
    setup_logging()

    config = load_config()
    mcp_config = config.get("mcp", {})

    host = mcp_config.get("host", "127.0.0.1")
    port = int(mcp_config.get("port", 8000))

    logger.info(
        "Starting DevMate MCP server on host=%s port=%s endpoint=/mcp",
        host,
        port,
    )

    mcp.run(
        transport="http",
        host=host,
        port=port,
    )


if __name__ == "__main__":
    main()

