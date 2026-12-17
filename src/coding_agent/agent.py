from __future__ import annotations

import json
from typing import Any

from coding_agent.config import load_settings
from coding_agent.llm import LLMClient
from coding_agent.tools import TOOL_FUNCTIONS, TOOLS
from coding_agent.permissions import TOOLS_REQUIRING_APPROVAL, ask_for_approval

SYSTEM_PROMPT = (
    "你是 Coding-Agent，一个终端编程助手。"
    "需要查看或修改项目时，请使用提供的工具。"
    "传给工具的文件路径必须相对于项目根目录。"
    "信息足够时，直接回答用户。"
)

MAX_STEPS = 8


async def run_agent(prompt: str) -> str:
    client = LLMClient(load_settings())
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ]

    for _ in range(MAX_STEPS):
        assistant = await client.complete(messages, tools=TOOLS)
        tool_calls = assistant.tool_calls or []

        #没有调用工具，返回文本
        if not tool_calls:
            return assistant.content or ""

        #把这一轮模型想调用的工具记录进 messages
        messages.append(
            {
                "role": "assistant",
                "content": assistant.content,
                "tool_calls": [
                    {
                        "id": call.id,
                        "type": "function",
                        "function": {
                            "name": call.function.name,
                            "arguments": call.function.arguments,
                        },
                    }
                    for call in tool_calls
                ],
            }
        )

        for call in tool_calls:
            name = call.function.name
            raw_arguments = call.function.arguments
            print(f"[tool] {name} {raw_arguments}")

            try:
                arguments = json.loads(raw_arguments)
            except json.JSONDecodeError as exc:
                result = f"错误：工具参数不是合法的 JSON：{exc}"
            else:
                if not isinstance(arguments, dict):
                    result = f"错误：{name} 的参数必须是一个 JSON 对象"
                elif name not in TOOL_FUNCTIONS:
                    result = f"错误：未知工具：{name}"
                elif name in TOOLS_REQUIRING_APPROVAL and not (
                    await ask_for_approval(name, arguments)
                ):
                    result = "用户拒绝了这次工具调用"
                else:
                    try:
                        result = TOOL_FUNCTIONS[name](**arguments)
                    except Exception as exc:
                        result = f"错误：{name} 执行失败：{exc}"

            #把工具执行结果塞回 messages
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": str(result),
                }
            )

    return "错误：已达到最大步数，仍未得到最终回答。"









