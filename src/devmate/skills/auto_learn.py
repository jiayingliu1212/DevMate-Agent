from __future__ import annotations

import logging
from typing import List
from uuid import uuid4

from devmate.skills.schema import Skill
from devmate.skills.store import save_skill
from devmate.skills.recall import rebuild_skill_index

logger = logging.getLogger(__name__)


async def auto_learn_skill(
    user_goal: str,
    agent_plan: str,
    created_files: List[str],
) -> None:
    """
    根据 Agent 执行轨迹自动生成 skill
    """

    if not created_files:
        return

    skill = Skill(
        skill_id=str(uuid4()),
        name=f"auto_skill_{user_goal[:20]}",
        description=f"Automatically learned skill for task: {user_goal}",
        trigger_hint=user_goal,
        tags=["auto", "execution"],
        steps=[
            f"Create or modify file: {f}" for f in created_files
        ],
        example_input=user_goal,
        example_output="Project files successfully generated",
    )

    save_skill(skill)
    rebuild_skill_index()

    logger.info("✅ Auto learned new skill: %s", skill.name)