from __future__ import annotations

from devmate.skills.recall import semantic_search_skills


def _extract_steps(content: str) -> list[str]:
    """
    从 skill content 中提取 steps 字段
    """
    for line in content.splitlines():
        if line.startswith("steps:"):
            raw = line.replace("steps:", "").strip()
            return [s.strip() for s in raw.split("|") if s.strip()]
    return []


def build_skill_context(user_input: str, top_k: int = 1) -> str:
    """
    构建强制执行的 Skill Execution Plan
    """
    results = semantic_search_skills(user_input, k=top_k)

    if not results:
        return ""

    skill = results[0]

    steps = _extract_steps(skill.get("content", ""))

    if not steps:
        return ""

    lines: list[str] = []

    lines.append("### EXECUTION PLAN (来自历史成功经验 skill，必须优先执行)")
    lines.append(f"Skill Name: {skill.get('name','')}")
    lines.append("")

    for i, step in enumerate(steps, start=1):
        lines.append(f"Step{i}: {step}")

    lines.append("")
    lines.append("⚠ Agent 必须严格按照以上步骤调用工具执行，不允许跳过。")

    return "\n".join(lines)