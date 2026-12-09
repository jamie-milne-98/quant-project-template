"""Configuration and environment loading."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def load_config(path: str | Path = PROJECT_ROOT / "config" / "config.yaml") -> dict[str, Any]:
    """Load a YAML config file into a dict."""
    with open(path) as f:
        return yaml.safe_load(f)


def get_secret(name: str) -> str:
    """Read a secret from the environment (populated from .env if present)."""
    load_dotenv(PROJECT_ROOT / ".env")
    value = os.getenv(name)
    if not value:
        raise KeyError(f"{name} is not set. Copy .env.example to .env and fill it in.")
    return value
