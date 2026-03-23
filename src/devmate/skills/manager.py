from __future__ import annotations

from devmate.skills.schema import Skill
from devmate.skills.store import save_skill, list_skills
from devmate.skills.recall import rebuild_skill_index, recall_skills


def create_and_save_skill(
    name: str,
    description: str,
    trigger_hint: str,
    steps: list[str] | None = None,
    tags: list[str] | None = None,
    example_input: str = "",
    example_output: str = "",
) -> str:
    skill = Skill.create(
        name=name,
        description=description,
        trigger_hint=trigger_hint,
        steps=steps,
        tags=tags,
        example_input=example_input,
        example_output=example_output,
    )
    path = save_skill(skill)
    rebuild_skill_index()
    return path


def get_skill_summaries() -> list[dict]:
    return [
        {
            "skill_id": skill.skill_id,
            "name": skill.name,
            "description": skill.description,
            "trigger_hint": skill.trigger_hint,
        }
        for skill in list_skills()
    ]


def search_skills(query: str, k: int = 3) -> list[dict]:
    return recall_skills(query, k=k)
