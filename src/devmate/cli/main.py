from __future__ import annotations

import asyncio
import logging
import sys
from typing import Any

from devmate.agent.react_agent import build_agent
from devmate.runtime.logging import setup_logging
from devmate.skills.injection import build_skill_context
from devmate.tools.workspace_tool import CREATED_FILES
from devmate.skills.auto_learn import auto_learn_skill

logger = logging.getLogger("devmate.cli")


def extract_final_text(result: Any) -> str:
    """
    Extract the final assistant text from LangChain agent output.
    """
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

    agent = await build_agent()

    while True:
        user_input = input(">>> ").strip()

        if user_input.lower() in {"exit", "quit"}:
            logger.info("CLI exiting")
            break

        # ⭐ Skill Recall
        skill_context = build_skill_context(user_input)

        if skill_context:
            logger.info("Skill context injected")

            enhanced_input = (
                f"{skill_context}\n\n"
                f"当前用户请求：\n{user_input}\n\n"
                "请严格按照 skill 执行开发任务。"
            )
        else:
            enhanced_input = user_input

        state = {
            "messages": [
                {"role": "user", "content": enhanced_input},
            ]
        }

        # ⭐⭐⭐⭐⭐ Autonomous Agent Loop ⭐⭐⭐⭐⭐
        for step in range(8):   # 最大执行8轮防止死循环
            logger.info("Agent reasoning step %s", step + 1)

            result = await agent.ainvoke(state)

            messages = result.get("messages", [])
            last = messages[-1]

            state = result

            # ⭐ 如果已经是 final text → break
            if not getattr(last, "tool_calls", None):
                break

        answer = extract_final_text(state)

        logger.info("Agent final response")
        print(answer)

        # ⭐⭐⭐ 自动 Skill 学习 ⭐⭐⭐
        if CREATED_FILES:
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