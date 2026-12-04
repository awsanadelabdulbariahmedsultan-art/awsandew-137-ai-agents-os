"""
================================================================================
MODULE    : HubSpot + Cal.com adapters
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
from datetime import datetime, timedelta, timezone
from typing import Any, Dict

from integrations.http import has_key, is_dry_run, post_json


def upsert_contact(lead: Dict[str, Any]) -> Dict[str, Any]:
    if is_dry_run() or not has_key("HUBSPOT_ACCESS_TOKEN"):
        return {"ok": True, "mode": "dry-run", "provider": "hubspot",
                "contact_id": f"hs_dry_{abs(hash(lead.get('email') or lead.get('name')))}"}
    response = post_json(
        "https://api.hubapi.com/crm/v3/objects/contacts",
        {"properties": {"email": lead.get("email", ""), "firstname": lead.get("name", ""),
                        "company": lead.get("company", ""), "phone": lead.get("phone", "")}},
        {"Authorization": f"Bearer {os.getenv('HUBSPOT_ACCESS_TOKEN', '')}"},
    )
    return {"ok": response.get("ok", False), "mode": "live", "response": response}


def book_meeting(lead: Dict[str, Any], minutes: int = 30) -> Dict[str, Any]:
    start = datetime.now(timezone.utc) + timedelta(days=1)
    if is_dry_run() or not has_key("CALCOM_API_KEY"):
        return {"ok": True, "mode": "dry-run", "provider": "cal.com",
                "slot": start.replace(microsecond=0).isoformat(),
                "duration_minutes": minutes,
                "link": "https://cal.com/awsandew/discovery"}
    response = post_json(
        "https://api.cal.com/v1/bookings",
        {"eventTypeId": os.getenv("CALCOM_EVENT_TYPE_ID", ""),
         "start": start.isoformat(), "responses": {"name": lead.get("name", ""),
                                                  "email": lead.get("email", "")}},
        {"Authorization": f"Bearer {os.getenv('CALCOM_API_KEY', '')}"},
    )
    return {"ok": response.get("ok", False), "mode": "live", "response": response}
