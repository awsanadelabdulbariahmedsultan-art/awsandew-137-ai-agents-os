"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
MODULE    : API + operations dashboard server
ENTITY    : AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
PHONE     : 00967776633003 - 00967777852433 | EMAIL: AWSAN@AIDB.LOL
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
Endpoints
    GET  /                       health + owner
    GET  /api/status             agents, departments, pending approvals
    GET  /api/agents             full roster (?department=sales)
    GET  /api/events             event stream (?limit=50)
    GET  /api/approvals          pending + history
    POST /api/approvals/{id}/approve
    POST /api/approvals/{id}/reject
    GET  /api/monday             Monday page (markdown + payload)
    POST /webhook/lead           new lead from the site / ads / WhatsApp
    POST /webhook/stripe         payment confirmed
    POST /webhook/verify-payment verify blockchain/local transfer & activate
    POST /api/demo/lead          replay the video flow from the dashboard
    GET  /dashboard              live operations console
"""

import os
from contextlib import asynccontextmanager
from typing import Any, Dict, List, Optional, Tuple

import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse

from agents import registry
from core.runtime import Runtime
from payment_verifier import PaymentVerificationEngine

runtime = Runtime(echo=True)

if not hasattr(runtime.brain, "spawn_dynamic_agent"):
    def _spawn_dynamic_agent(department: str = "Operations", task_id: str = "") -> Dict[str, Any]:
        ops_agents = registry.by_department("operations")
        agent_uid = (
            getattr(ops_agents[0], "id", None)
            or getattr(ops_agents[0], "name", None)
            or f"OPS-{task_id[:8]}"
        ) if ops_agents else f"OPS-{task_id[:8]}"
        return {"agent_uid": agent_uid, "department": department, "task_id": task_id}
    runtime.brain.spawn_dynamic_agent = _spawn_dynamic_agent

if not hasattr(runtime.brain, "_send_telegram_alert"):
    def _send_telegram_alert(message: str) -> None:
        token = os.getenv("TELEGRAM_BOT_TOKEN", "")
        chat_id = os.getenv("TELEGRAM_CHAT_ID", "")
        if token and chat_id:
            try:
                httpx.post(
                    f"https://api.telegram.org/bot{token}/sendMessage",
                    json={"chat_id": chat_id, "text": message},
                    timeout=5.0,
                )
            except Exception as exc:
                print(f"[TELEGRAM ALERT ERROR] {exc}")
        else:
            print(f"[TELEGRAM ALERT] {message}")
    runtime.brain._send_telegram_alert = _send_telegram_alert

payment_engine = PaymentVerificationEngine(runtime.brain)
ADMIN_TOKEN = os.getenv("AWSAN_ADMIN_TOKEN", "")

EVM_RPC_ENV_VARS: List[Tuple[str, str]] = [
    ("Polygon", "POLYGON_RPC_URL"),
    ("Ethereum", "ETH_RPC_URL"),
    ("Base", "BASE_RPC_URL"),
    ("Arbitrum", "ARB_RPC_URL"),
    ("Optimism", "OP_RPC_URL"),
    ("BNB Smart Chain", "BSC_RPC_URL"),
]


def _authorized(request: Request) -> bool:
    if not ADMIN_TOKEN:
        return True
    return request.headers.get("x-admin-token") == ADMIN_TOKEN or \
        request.query_params.get("token") == ADMIN_TOKEN


@asynccontextmanager
async def lifespan(app: FastAPI):
    print(runtime.brain.generate_system_status())
    yield


app = FastAPI(title="AWSAN DEW — 137 AI Agents OS", version="4.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


# --------------------------------------------------------------------- system
@app.get("/")
def home() -> Dict[str, Any]:
    stats = registry.stats()
    return {
        "status": f"ACTIVE — {stats['total']}/{stats['total']} AI agents online",
        "entity": runtime.brain.company,
        "owner": runtime.brain.owner,
        "country": runtime.brain.country,
        "departments": len(stats["departments"]),
        "dashboard": "/dashboard",
        "approval_gate": "enabled",
    }


@app.get("/api/status")
def status() -> Dict[str, Any]:
    return runtime.status()


@app.get("/api/agents")
def agents(department: Optional[str] = None) -> Dict[str, Any]:
    if department and department not in registry.DEPARTMENTS:
        raise HTTPException(404, "unknown department")
    items = registry.by_department(department) if department else registry.all_agents()
    return {
        "count": len(items),
        "departments": {
            key: {"name_en": info["name_en"], "name_ar": info["name_ar"],
                  "count": info["count"], "color": info["color"], "mission": info["mission"]}
            for key, info in registry.DEPARTMENTS.items()
        },
        "agents": [agent.to_dict() for agent in items],
    }


@app.get("/api/events")
def events(limit: int = 60) -> Dict[str, Any]:
    rows = runtime.bus.history(min(limit, 300))
    return {"count": len(rows), "events": rows}


# --------------------------------------------------------------------- approvals
@app.get("/api/approvals")
def approvals() -> Dict[str, Any]:
    return {"pending": runtime.gate.pending(), "history": runtime.gate.all(40)}


@app.post("/api/approvals/{approval_id}/approve")
def approve(approval_id: int, request: Request) -> Dict[str, Any]:
    if not _authorized(request):
        raise HTTPException(401, "invalid admin token")
    result = runtime.gate.approve(approval_id)
    if not result.get("ok"):
        raise HTTPException(400, result.get("error", "approval failed"))
    return result


@app.post("/api/approvals/{approval_id}/reject")
def reject(approval_id: int, request: Request) -> Dict[str, Any]:
    if not _authorized(request):
        raise HTTPException(401, "invalid admin token")
    result = runtime.gate.reject(approval_id)
    if not result.get("ok"):
        raise HTTPException(400, result.get("error", "rejection failed"))
    return result


# --------------------------------------------------------------------- reporting
@app.get("/api/monday")
def monday() -> Dict[str, Any]:
    return {"markdown": runtime.brain.monday_markdown(), "payload": runtime.brain.monday_payload()}


# --------------------------------------------------------------------- webhooks
@app.post("/webhook/lead")
async def receive_new_lead(request: Request) -> Dict[str, Any]:
    data = await request.json()
    runtime.bus.publish("lead.captured", data, source=data.get("source", "webhook"))
    return {"status": "received", "pipeline": "scored -> called -> booked (60s SLA)",
            "pending_approvals": len(runtime.gate.pending())}


@app.post("/webhook/stripe")
async def stripe_payment(request: Request) -> Dict[str, Any]:
    data = await request.json()
    runtime.bus.publish("payment.received", data, source="stripe")
    return {"status": "received", "recorded": data.get("amount", 0)}


@app.post("/webhook/verify-payment")
async def verify_payment(request: Request) -> Dict[str, Any]:
    data = await request.json()
    try:
        tx_ref = data.get("tx_ref", "").strip()
        amount = float(data.get("amount", 0))
        channel = data.get("channel", "Blockchain")
        verified_chain = channel

        if channel == "Blockchain":
            rpc_candidates: List[Tuple[str, Optional[str]]] = [
                (name, os.getenv(var, "").strip())
                for name, var in EVM_RPC_ENV_VARS
                if os.getenv(var, "").strip()
            ] or [("Polygon", None)]

            verified_ok = False
            last_reason = "Unverified transaction"
            for chain_name, rpc_url in rpc_candidates:
                check = payment_engine.verify_evm_blockchain_tx(tx_ref, amount, rpc_url=rpc_url)
                if check.get("verified"):
                    verified_ok = True
                    verified_chain = f"Blockchain ({chain_name})"
                    break
                last_reason = check.get("reason", last_reason)
                if "already used" in last_reason.lower():
                    break

            if not verified_ok:
                return {"status": "REJECTED", "reason": last_reason}

        result = payment_engine.activate_verified_subscription(
            subscriber_name=data.get("subscriber_name", ""),
            subscriber_type=data.get("subscriber_type", "ENTERPRISE"),
            tx_ref=tx_ref,
            channel=verified_chain,
            amount_usd=amount,
        )
        if isinstance(result, dict) and result.get("status") == "SUBSCRIPTION_ACTIVATED":
            runtime.bus.publish("payment.received", {
                "subscriber": data.get("subscriber_name", ""),
                "amount": amount,
                "tx_ref": tx_ref,
                "chain": verified_chain,
            }, source=verified_chain)
        return result
    except Exception as exc:
        return {"status": "REJECTED", "reason": str(exc)}


@app.post("/api/demo/lead")
def demo_lead() -> Dict[str, Any]:
    """Fire the same scenario the video shows, straight from the dashboard."""
    payload = {
        "name": "شركة نماء للتجزئة", "company": "Namaa Retail",
        "email": "growth@namaa-retail.com", "phone": "+967 777 000 111",
        "need": "حملة نمو متكاملة", "source": "form",
        "pricing_views": 3, "case_studies_viewed": True, "budget": 6500,
    }
    runtime.bus.publish("lead.captured", payload, source="dashboard")
    return {"status": "flow started", "pending_approvals": len(runtime.gate.pending())}


# --------------------------------------------------------------------- dashboard
@app.get("/dashboard")
def dashboard():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard", "index.html")
    if not os.path.exists(path):
        return JSONResponse({"error": "dashboard not installed"}, status_code=404)
    return FileResponse(path)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
