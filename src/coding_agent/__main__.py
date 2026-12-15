from __future__ import annotations

import argparse
import asyncio
import sys

from coding_agent.config import load_settings
from coding_agent.llm import LLMClient

SYSTEM_PROMPT = "You are Coding-Agent, a terminal coding assistant."


async def run_chat(prompt: str) -> None:
    settings = load_settings()
    client = LLMClient(settings)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ]

    async for text in client.stream_text(messages):
        print(text, end="", flush=True)
    print()


def main() -> None:
    parser = argparse.ArgumentParser(prog="coding-agent", description="A terminal coding agent.")
    parser.add_argument("prompt", help="Message to send to the model")
    args = parser.parse_args()

    try:
        asyncio.run(run_chat(args.prompt))
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1) from None


if __name__ == "__main__":
    main()
