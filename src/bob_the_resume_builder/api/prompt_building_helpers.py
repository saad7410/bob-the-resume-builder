from __future__ import annotations

import json
import os
from datetime import date
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()


def _get_required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(f"Missing required environment variable: {name}")
    return value


def _load_truth_json_as_string() -> str:
    truth_json_path = _get_required_env("SOURCE_OF_TRUTH")
    truth_path = Path(truth_json_path)

    if not truth_path.exists():
        raise FileNotFoundError(f"truth.json file not found: {truth_path}")

    with truth_path.open("r", encoding="utf-8") as f:
        truth_data = json.load(f)

    return json.dumps(truth_data, ensure_ascii=False, indent=2)