"""Disk cache for LLM responses during development.

Same input → cached response, no API call, no cost. Set USE_LLM_CACHE=false
in .env before running real evaluations, so you get fresh responses.
"""
import hashlib
import json
import os
from pathlib import Path
from typing import Any, Callable

CACHE_DIR = Path("cache/llm")
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def _cache_key(payload: dict) -> str:
    serialized = json.dumps(payload, sort_keys=True, default=str)
    return hashlib.sha256(serialized.encode()).hexdigest()[:16]


def cached_call(payload: dict, call_fn: Callable[[], Any]) -> Any:
    if os.getenv("USE_LLM_CACHE", "true").lower() != "true":
        return call_fn()

    key = _cache_key(payload)
    cache_file = CACHE_DIR / f"{key}.json"

    if cache_file.exists():
        return json.loads(cache_file.read_text())

    result = call_fn()
    cache_file.write_text(json.dumps(result, default=str))
    return result