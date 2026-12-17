from __future__ import annotations

import asyncio
import json
from typing import Any

TOOLS_REQUIRING_APPROVAL = {"write_file"}


async def ask_for_approval(tool_name: str, arguments: dict[str, Any]) -> bool:
    details = json.dumps(arguments, ensure_ascii=False, indent=2)
    prompt = (
        f"\n模型想调用工具: {tool_name}\n"
        f"参数: \n{details}\n\n"
        "允许执行吗? 输入 y 或 是 同意,其他输入将拒绝: "
    )
    answer = await asyncio.to_thread(input, prompt)
    return answer.strip().lower() in {"y", "yes", "是"}

