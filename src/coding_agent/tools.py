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


def write_file(path: str, content: str) -> str:
    """Write a UTF-8 text file inside the current project."""
    root = Path.cwd().resolve()
    target = (root / path).resolve()

    try:
        target.relative_to(root)
    except ValueError:
        return f"错误：路径必须在项目目录内：{path}"

    if target.name in BLOCKED_NAMES or any(part in BLOCKED_DIRS for part in target.parts):
        return f"错误：不允许写入该文件：{path}"

    if target.exists() and target.is_dir():
        return f"错误：目标是一个目录：{path}"

    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    except OSError as exc:
        return f"错误：写入文件失败：{exc}"

    return f"已写入文件：{path}"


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

WRITE_FILE_TOOL: dict[str, Any] = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "向项目中写入一个 UTF-8 文本文件；会覆盖已有文件。",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "相对于项目根目录的路径，例如 hello.txt",
                },
                "content": {
                    "type": "string",
                    "description": "要写入的完整文本内容。",
                },
            },
            "required": ["path", "content"],
        },
    },
}

TOOLS: list[dict[str, Any]] = [READ_FILE_TOOL, WRITE_FILE_TOOL]
TOOL_FUNCTIONS: dict[str, Callable[..., str]] = {
    "read_file": read_file,
    "write_file": write_file,
}
