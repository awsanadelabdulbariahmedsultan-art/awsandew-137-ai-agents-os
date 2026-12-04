"""
================================================================================
MODULE    : Higgsfield video ad adapter
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
from typing import Any, Dict

from integrations.http import has_key, is_dry_run, post_json


def render_ad(hook: str, duration: int = 20) -> Dict[str, Any]:
    if is_dry_run() or not has_key("HIGGSFIELD_API_KEY"):
        return {"ok": True, "mode": "dry-run", "provider": "higgsfield",
                "hook": hook, "duration": duration,
                "outputs": [f"dry-run://ad-{i}.mp4" for i in range(1, 4)],
                "render_seconds": 240}
    response = post_json("https://api.higgsfield.ai/v1/generate",
                         {"prompt": hook, "duration": duration},
                         {"Authorization": f"Bearer {os.getenv('HIGGSFIELD_API_KEY', '')}"})
    return {"ok": response.get("ok", False), "mode": "live", "provider": "higgsfield",
            "response": response}
