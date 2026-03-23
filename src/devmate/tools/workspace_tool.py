from __future__ import annotations

import logging
from pathlib import Path
from langchain_core.tools import tool

logger = logging.getLogger(__name__)

# ⭐ Step6 execution memory
CREATED_FILES: set[str] = set()
EDITED_FILES: set[str] = set()

# ⭐ 真正的 sandbox root
WORKSPACE_ROOT = Path.cwd() / "workspace"
WORKSPACE_ROOT.mkdir(exist_ok=True)


def _safe_resolve(path: str) -> Path:
    """防止路径逃出 workspace"""
    resolved = (WORKSPACE_ROOT / path).resolve()

    if not str(resolved).startswith(str(WORKSPACE_ROOT.resolve())):
        raise ValueError("Path escapes workspace root")

    return resolved


@tool
def project_tree(depth: int = 4) -> str:
    """
    查看 workspace 项目结构
    """
    logger.info("Tool: project_tree")

    if not WORKSPACE_ROOT.exists():
        return "Workspace empty."

    lines = []

    for p in sorted(WORKSPACE_ROOT.rglob("*")):
        rel = p.relative_to(WORKSPACE_ROOT)
        lines.append(str(rel))

    return "\n".join(lines) if lines else "Workspace empty."


@tool
def create_file(file_path: str, content: str = "", overwrite: bool = False) -> str:
    """
    在 workspace 内创建文件
    """
    logger.info(f"Tool: create_file {file_path}")

    path = _safe_resolve(file_path)

    if path.exists() and not overwrite:
        return f"File already exists: {file_path}"

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

    CREATED_FILES.add(file_path)

    return f"Created file in workspace: {file_path}"


@tool
def edit_file(file_path: str, new_content: str) -> str:
    """
    修改 workspace 内已有文件
    """
    logger.info(f"Tool: edit_file {file_path}")

    path = _safe_resolve(file_path)

    if not path.exists():
        return f"File not found: {file_path}"

    path.write_text(new_content, encoding="utf-8")

    EDITED_FILES.add(file_path)

    return f"Updated file in workspace: {file_path}"


@tool
def read_file(file_path: str) -> str:
    """
    读取文件内容
    """
    logger.info(f"Tool: read_file {file_path}")

    path = _safe_resolve(file_path)

    if not path.exists():
        return f"File not found: {file_path}"

    return path.read_text(encoding="utf-8")