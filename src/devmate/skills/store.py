from __future__ import annotations

import json
import logging
from pathlib import Path

from devmate.skills.schema import Skill

logger = logging.getLogger(__name__)

SKILLS_DIR = Path(".devmate/skills")
SKILLS_DIR.mkdir(parents=True, exist_ok=True)


def _skill_path(skill_id: str) -> Path:
    return SKILLS_DIR / f"{skill_id}.json"


def save_skill(skill: Skill) -> str:
    path = _skill_path(skill.skill_id)
    path.write_text(
        json.dumps(skill.to_dict(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    logger.info("Saved skill: %s", skill.name)
    return str(path)


def load_skill(skill_id: str) -> Skill | None:
    path = _skill_path(skill_id)
    if not path.exists():
        return None

    data = json.loads(path.read_text(encoding="utf-8"))
    return Skill(**data)


def list_skills() -> list[Skill]:
    skills: list[Skill] = []

    for path in sorted(SKILLS_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        skills.append(Skill(**data))

    return skills
