"""
================================================================================
MODULE    : Stripe adapter (deposits and invoices)
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
from typing import Any, Dict

from integrations.http import has_key, is_dry_run, post_json


def create_invoice(client: str, amount_usd: float, description: str = "") -> Dict[str, Any]:
    if is_dry_run() or not has_key("STRIPE_SECRET_KEY"):
        return {"ok": True, "mode": "dry-run", "provider": "stripe",
                "invoice_id": f"in_dry_{abs(hash(client)) % 100000}",
                "client": client, "amount": amount_usd, "status": "open"}
    response = post_json(
        "https://api.stripe.com/v1/invoices",
        {"customer": client, "description": description,
         "auto_advance": True, "collection_method": "send_invoice"},
        {"Authorization": f"Bearer {os.getenv('STRIPE_SECRET_KEY', '')}"},
    )
    return {"ok": response.get("ok", False), "mode": "live", "provider": "stripe",
            "response": response}
