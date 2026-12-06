import json
import os
import urllib.request
import urllib.error

SUPABASE_URL = os.getenv("SUPABASE_URL", "").rstrip("/")
SUPABASE_SERVICE_ROLE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")


def _post_row(table: str, payload: dict) -> dict | None:
    if not SUPABASE_URL or not SUPABASE_SERVICE_ROLE_KEY:
        return None
    url = f"{SUPABASE_URL}/rest/v1/{table}"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={
            "apikey": SUPABASE_SERVICE_ROLE_KEY,
            "Authorization": f"Bearer {SUPABASE_SERVICE_ROLE_KEY}",
            "Content-Type": "application/json",
            "Prefer": "return=representation",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body) if body else {"ok": True}
    except urllib.error.HTTPError as e:
        print(f"[Supabase] HTTP {e.code} on {table}: {e.read().decode('utf-8', 'ignore')}")
        return None
    except Exception as e:
        print(f"[Supabase] Error on {table}: {e}")
        return None


def save_lead(name: str, email: str = "", phone: str = "", service: str = "", source: str = "website", notes: str = ""):
    return _post_row("leads", {
        "name": name,
        "email": email,
        "phone": phone,
        "service": service,
        "source": source,
        "notes": notes,
    })


def save_payment(gateway: str, tx_reference: str, amount_usd: float, currency: str = "USD",
                 payer_contact: str = "", plan_name: str = "", status: str = "verified", raw_payload: dict | None = None):
    return _post_row("payments", {
        "gateway": gateway,
        "tx_reference": tx_reference,
        "amount_usd": amount_usd,
        "currency": currency,
        "payer_contact": payer_contact,
        "plan_name": plan_name,
        "status": status,
        "raw_payload": raw_payload or {},
    })


def log_agent_run(agent_code: str, task_type: str, status: str = "completed", summary: str = ""):
    return _post_row("agent_logs", {
        "agent_code": agent_code,
        "task_type": task_type,
        "status": status,
        "summary": summary,
    })
