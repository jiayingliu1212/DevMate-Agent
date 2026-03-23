from __future__ import annotations

from dataclasses import dataclass, asdict, field
from typing import Any
import uuid


@dataclass
class Skill:
    skill_id: str
    name: str
    description: str
    trigger_hint: str
    steps: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    example_input: str = ""
    example_output: str = ""

    @classmethod
    def create(
        cls,
        name: str,
        description: str,
        trigger_hint: str,
        steps: list[str] | None = None,
        tags: list[str] | None = None,
        example_input: str = "",
        example_output: str = "",
    ) -> "Skill":
        return cls(
            skill_id=str(uuid.uuid4()),
            name=name,
            description=description,
            trigger_hint=trigger_hint,
            steps=steps or [],
            tags=tags or [],
            example_input=example_input,
            example_output=example_output,
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
