from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from typing import Any

BLOCKED_NAMES = {".env"}
BLOCKED_DIRS = {".git", ".venv"}


def read_file(path: str) -> str:
    """Read a UTF-8 text file from inside the current project."""
    root = Path.cwd().resolve()
    target = (root / path).resolve()

    try:
        target.relative_to(root)
    except ValueError:
        return f"错误：路径必须在项目目录内：{path}"

    if target.name in BLOCKED_NAMES or any(part in BLOCKED_DIRS for part in target.parts):
        return f"错误：不允许读取该文件：{path}"

    if not target.exists():
        return f"错误：文件不存在：{path}"
    if not target.is_file():
        return f"错误：这不是一个文件：{path}"

    try:
        return target.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return f"错误：{path} 不是 UTF-8 文本文件"


READ_FILE_TOOL: dict[str, Any] = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "从项目中读取一个 UTF-8 文本文件。",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "相对于项目根目录的路径，例如 pyproject.toml",
                }
            },
            "required": ["path"],
        },
    },
}

TOOLS: list[dict[str, Any]] = [READ_FILE_TOOL]
TOOL_FUNCTIONS: dict[str, Callable[..., str]] = {"read_file": read_file}
