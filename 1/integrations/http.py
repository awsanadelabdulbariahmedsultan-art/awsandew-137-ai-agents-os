"""
================================================================================
MODULE    : Shared HTTP client with DRY_RUN fallback
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import json
import os
import urllib.error
import urllib.request
from typing import Any, Dict, Optional


def is_dry_run() -> bool:
    return os.getenv("DRY_RUN", "1") not in ("0", "false", "False")


def has_key(name: str) -> bool:
    value = os.getenv(name, "")
    return bool(value) and not value.startswith("your_")


def post_json(url: str, payload: Dict[str, Any], headers: Optional[Dict[str, str]] = None,
              timeout: int = 20) -> Dict[str, Any]:
    data = json.dumps(payload).encode()
    request = urllib.request.Request(url, data=data, method="POST")
    request.add_header("Content-Type", "application/json")
    for key, value in (headers or {}).items():
        request.add_header(key, value)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return {"ok": True, "status": response.status,
                    "body": json.loads(response.read().decode() or "{}")}
    except urllib.error.HTTPError as exc:
        return {"ok": False, "status": exc.code, "error": exc.read().decode()[:400]}
    except Exception as exc:
        return {"ok": False, "status": 0, "error": str(exc)}
