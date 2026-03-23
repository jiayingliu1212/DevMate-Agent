from __future__ import annotations

import os, certifi
os.environ["SSL_CERT_FILE"] = certifi.where()

import asyncio
import logging
from typing import Any

from devmate.agent.react_agent import (
    build_chat_agent,
    build_code_agent,
)
from devmate.runtime.logging import setup_logging
from devmate.skills.injection import build_skill_context
from devmate.tools.workspace_tool import CREATED_FILES
from devmate.skills.auto_learn import auto_learn_skill

logger = logging.getLogger("devmate.cli")


def detect_intent(user_input: str) -> str:
    text = user_input.lower().strip()

    build_keywords = [
        "创建", "新建", "生成", "开发", "实现", "搭建",
        "build", "create", "generate", "implement", "develop",
        "写一个", "做一个", "做个", "帮我写"
    ]

    edit_keywords = [
        "修改", "编辑", "修复", "优化", "重构",
        "edit", "modify", "fix", "refactor", "improve"
    ]

    if any(k in text for k in build_keywords):
        return "BUILD"

    if any(k in text for k in edit_keywords):
        return "EDIT"

    return "CHAT"


def extract_final_text(result: Any) -> str:
    messages = result.get("messages", [])

    if not messages:
        return "No response returned."

    last_message = messages[-1]
    content = getattr(last_message, "content", "")

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts: list[str] = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                text_parts.append(item.get("text", ""))

        return "\n".join(part for part in text_parts if part)

    return str(content)


async def async_main() -> None:
    setup_logging()
    logger.info("DevMate Step6 CLI started")

    chat_agent = await build_chat_agent()
    code_agent = await build_code_agent()

    while True:
        user_input = input(">>> ").strip()

        # ⭐⭐⭐⭐⭐ 输入安全层（关键）
        user_input = user_input.encode("utf-8", "ignore").decode("utf-8")

        if user_input.lower() in {"exit", "quit"}:
            logger.info("CLI exiting")
            break

        intent = detect_intent(user_input)
        logger.info("Detected intent: %s", intent)

        skill_context = ""
        if intent in {"BUILD", "EDIT"}:
            skill_context = build_skill_context(user_input)

        if skill_context:
            logger.info("Skill context injected")
            enhanced_input = (
                f"{skill_context}\n\n"
                f"当前用户请求：\n{user_input}"
            )
        else:
            enhanced_input = user_input

        state = {
            "messages": [
                {"role": "user", "content": enhanced_input},
            ]
        }

        agent = chat_agent if intent == "CHAT" else code_agent

        for step in range(8):
            logger.info("Agent reasoning step %s", step + 1)

            result = await agent.ainvoke(state)

            messages = result.get("messages", [])
            last = messages[-1]

            state = result

            if not getattr(last, "tool_calls", None):
                break

        answer = extract_final_text(state)

        logger.info("Agent final response")
        print(answer)

        if intent in {"BUILD", "EDIT"} and len(CREATED_FILES) >= 2:
            logger.info("Auto learning skill from execution trace")

            await auto_learn_skill(
                user_goal=user_input,
                agent_plan="auto_generated",
                created_files=list(CREATED_FILES),
            )

        CREATED_FILES.clear()


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()