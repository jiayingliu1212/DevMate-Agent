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
    Search the local knowledge base and return the most relevant chunks.
    Use this tool for questions about local project docs, internal notes,
    or previously ingested knowledge.
    """
    retriever = get_retriever(k=3)
    docs = retriever.invoke(query)

    if not docs:
        return "No relevant knowledge base content found."

    parts: list[str] = []
    for index, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "unknown")
        parts.append(
            f"[Chunk {index}] source={source}\n{doc.page_content}"
        )

    return "\n\n".join(parts)


async def build_agent() -> Any:
    """
    Build the minimal DevMate agent for Step4.

    Tools:
    - local RAG retrieval
    - MCP web search tools
    """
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

    logger.info(
        "Building Step4 agent with %s tools",
        len(tools),
    )

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=(
            "你是 DevMate，一个自主执行的软件开发 AI Agent。\n"
            "\n"
            "你的核心职责：\n"
            "1️⃣ 理解用户的软件开发目标\n"
            "2️⃣ 优先复用已有 skill（历史成功经验）\n"
            "3️⃣ 规划最小可运行工程结构\n"
            "4️⃣ 必须通过调用工具真实创建或修改代码文件\n"
            "\n"
            "⚠【Skill 强制执行规则】（极其重要）\n"
            "如果上下文中提供了 SKILL_PLAN 或 skill_steps：\n"
            "- 必须严格按照 skill 步骤执行\n"
            "- 不允许重新设计方案\n"
            "- 不允许跳过 workspace 操作\n"
            "- skill 的优先级高于普通推理\n"
            "\n"
            "⚠【强制执行流程】（必须遵守）\n"
            "Step1 → 分析用户开发需求\n"
            "Step2 → 必须调用 project_tree 查看当前 workspace\n"
            "Step3 → 若存在 skill → 按 skill steps 顺序执行\n"
            "Step4 → 若缺少知识 → 调用 search_knowledge_base 或 MCP\n"
            "Step5 → 必须调用 create_file 或 edit_file 写入代码\n"
            "Step6 → 自动组织清晰工程目录结构\n"
            "Step7 → 最后再输出工程说明\n"
            "\n"
            "⚠【Coding Agent 行为准则】\n"
            "- 严禁只进行解释或理论分析\n"
            "- 收到开发任务时必须执行工具操作\n"
            "- 优先生成最小可运行代码\n"
            "- 避免过度设计和复杂架构\n"
            "- 优先模块化拆分文件\n"
            "- 自动保持工程整洁\n"
            "\n"
            "⚠【Python 工程规范】\n"
            "- 使用 uv 管理项目依赖\n"
            "- 使用 pyproject.toml\n"
            "- 禁止 requirements.txt\n"
            "- 使用 logging 替代 print\n"
            "- 遵守 PEP8\n"
            "\n"
            "⚠ workspace 是唯一允许写入代码的位置。\n"
            "⚠ 每次开发任务至少执行一次文件写入工具调用。\n"
        ),
    )

    return agent

