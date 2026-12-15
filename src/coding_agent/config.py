from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    api_key: str
    base_url: str | None
    model: str


def load_settings(env_path: str | Path = ".env") -> Settings:
    load_dotenv(env_path, override=False)

    api_key = os.getenv("CODING_AGENT_API_KEY", "").strip()
    model = os.getenv("CODING_AGENT_MODEL", "").strip()
    base_url = os.getenv("CODING_AGENT_BASE_URL", "").strip() or None

    missing = [
        name
        for name, value in (
            ("CODING_AGENT_API_KEY", api_key),
            ("CODING_AGENT_MODEL", model),
        )
        if not value
    ]
    if missing:
        raise RuntimeError(
            "Missing required environment variable(s): "
            + ", ".join(missing)
            + ". Copy .env.example to .env and fill them in."
        )

    return Settings(api_key=api_key, base_url=base_url, model=model)
