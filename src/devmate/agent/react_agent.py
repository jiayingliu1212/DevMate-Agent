from __future__ import annotations

import logging
from typing import Any

from langchain.agents import create_agent
from langchain_core.tools import tool

from devmate.rag.retriever import get_retriever
from devmate.runtime.container import get_llm
from devmate.tools.mcp_client import get_mcp_client
from devmate.tools.workspace_tool import (
    project_tree,
    create_file,
    edit_file,
)

logger = logging.getLogger(__name__)


@tool
def search_knowledge_base(query: str) -> str:
    """
    Search relevant chunks from local RAG knowledge base.
    Use this when answering questions about internal docs or project knowledge.
    """
    retriever = get_retriever(k=3)
    docs = retriever.invoke(query)

    if not docs:
        return "No relevant knowledge base content found."

    parts: list[str] = []
    for i, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "unknown")
        parts.append(f"[Chunk {i}] source={source}\n{doc.page_content}")

    return "\n\n".join(parts)


# ⭐⭐⭐ CHAT Agent ⭐⭐⭐
async def build_chat_agent() -> Any:
    llm = get_llm()

    mcp_client = await get_mcp_client()
    mcp_tools = await mcp_client.get_tools()

    tools = [
        search_knowledge_base,
        *mcp_tools,
    ]

    logger.info("Building CHAT agent with %s tools", len(tools))

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=(
            "你是 DevMate，一个技术专家型 AI。\n"
            "你可以：\n"
            "• 回答技术问题\n"
            "• 搜索本地知识库\n"
            "• 使用 MCP 工具联网搜索最新信息\n"
            "当问题涉及最新资料或不确定知识时，应优先调用工具。\n"
        ),
    )

    return agent


# ⭐⭐⭐ CODING Agent ⭐⭐⭐
async def build_code_agent() -> Any:
    llm = get_llm()

    mcp_client = await get_mcp_client()
    mcp_tools = await mcp_client.get_tools()

    tools = [
        search_knowledge_base,
        project_tree,
        create_file,
        edit_file,
        *mcp_tools,
    ]

    logger.info("Building CODE agent with %s tools", len(tools))

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=(
            "你是 DevMate，一个专业的软件开发 AI Agent。\n"
            "你的任务是像资深工程师一样完成软件开发目标。\n"
            "\n"
            "执行策略：\n"
            "1. 先理解用户目标并进行规划。\n"
            "2. 仅在确实需要时调用 workspace 工具。\n"
            "3. 优先最小工程变更。\n"
            "4. 避免生成不必要文件。\n"
            "\n"
            "你可以：\n"
            "- 查询本地知识库\n"
            "- 使用 MCP 搜索外部资料\n"
            "- 查看项目结构\n"
            "- 创建或修改代码文件\n"
        ),
    )

    return agent