"""
================================================================================
MODULE    : Claude adapter (writing, scoring, reasoning)
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
from typing import Any, Dict

from integrations.http import has_key, is_dry_run, post_json

DEFAULT_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-5")


def complete(prompt: str, system: str = "", max_tokens: int = 800) -> Dict[str, Any]:
    if is_dry_run() or not has_key("ANTHROPIC_API_KEY"):
        return {"ok": True, "mode": "dry-run", "model": DEFAULT_MODEL,
                "text": f"[dry-run] would ask Claude: {prompt[:160]}"}
    response = post_json(
        "https://api.anthropic.com/v1/messages",
        {"model": DEFAULT_MODEL, "max_tokens": max_tokens,
         "system": system or "You are the operating brain of AWSAN DEW marketing agency.",
         "messages": [{"role": "user", "content": prompt}]},
        {"x-api-key": os.getenv("ANTHROPIC_API_KEY", ""),
         "anthropic-version": "2023-06-01"},
    )
    body = (response.get("body") or {})
    text = "".join(part.get("text", "") for part in body.get("content", []) if isinstance(part, dict))
    return {"ok": response.get("ok", False), "mode": "live", "model": DEFAULT_MODEL, "text": text}
