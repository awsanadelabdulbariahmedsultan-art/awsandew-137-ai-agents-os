"""
================================================================================
MODULE    : ElevenLabs voice agent (the 60-second caller)
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
from typing import Any, Dict

from integrations.http import has_key, is_dry_run, post_json

FIRST_SCRIPT = (
    "مرحباً {name}، معك مساعد النمو من مؤسسة أوسان دو لخدمات التسويق. "
    "وصلنا طلبك بخصوص {need}. عندي موعد متاح خلال 30 دقيقة، هل يناسبك؟"
)


def place_call(lead: Dict[str, Any]) -> Dict[str, Any]:
    script = FIRST_SCRIPT.format(name=lead.get("name", "عميلنا"),
                                 need=lead.get("need", "التسويق والنمو"))
    if is_dry_run() or not has_key("ELEVENLABS_API_KEY"):
        return {"ok": True, "mode": "dry-run", "provider": "elevenlabs",
                "agent_id": os.getenv("ELEVENLABS_AGENT_ID", "awsandew-60s-caller"),
                "to": lead.get("phone", ""), "script": script, "latency_seconds": 12}
    response = post_json(
        "https://api.elevenlabs.io/v1/convai/conversation",
        {"agent_id": os.getenv("ELEVENLABS_AGENT_ID", ""),
         "to_number": lead.get("phone", ""),
         "conversation_config_override": {"agent": {"first_message": script}}},
        {"xi-api-key": os.getenv("ELEVENLABS_API_KEY", "")},
    )
    return {"ok": response.get("ok", False), "mode": "live", "provider": "elevenlabs",
            "response": response, "script": script}
