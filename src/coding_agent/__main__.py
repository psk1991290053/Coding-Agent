from __future__ import annotations

import argparse
import asyncio
import sys

from coding_agent.agent import run_agent


def main() -> None:
    parser = argparse.ArgumentParser(prog="coding-agent", description="A terminal coding agent.")
    parser.add_argument("prompt", help="Message to send to the model")
    args = parser.parse_args()

    try:
        answer = asyncio.run(run_agent(args.prompt))
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1) from None
    else:
        print(answer)


if __name__ == "__main__":
    main()
