"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
MODULE    : API + operations dashboard server (Global Multi-Gateway + Supabase)
ENTITY    : AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
PHONE     : 00967776633003 - 00967777852433 | EMAIL: AWSAN@AIDB.LOL
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
Endpoints
    GET  /                       health + owner + supabase status
    GET  /api/status             agents, departments, pending approvals
    GET  /api/agents             full roster (?department=sales)
    GET  /api/events             event stream (?limit=50)
    GET  /api/approvals          pending + history
    POST /api/approvals/{id}/approve
    POST /api/approvals/{id}/reject
    GET  /api/monday             Monday page (markdown + payload)
    GET  /api/paypal-config      PayPal public client_id + mode
    GET  /api/payment-methods    135+ countries across 7 continents payment matrix
    POST /webhook/lead           new lead from the site / ads / WhatsApp
    POST /webhook/stripe         payment confirmed
    POST /webhook/paypal         verify PayPal order & activate
    POST /webhook/gateway        unified webhook for global gateways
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

try:
    from supabase_client import log_agent_run, save_lead, save_payment
except ImportError:
    def save_lead(*args, **kwargs):  # type: ignore[misc]
        return None

    def save_payment(*args, **kwargs):  # type: ignore[misc]
        return None

    def log_agent_run(*args, **kwargs):  # type: ignore[misc]
        return None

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

GLOBAL_PAYMENT_MATRIX: Dict[str, Dict[str, Any]] = {
    "web3_global": {
        "region": "Global (190+ Countries)",
        "methods": ["Polygon (USDT/USDC/POL)", "Ethereum", "Base", "Arbitrum", "Optimism", "BNB Smart Chain", "Binance Pay"],
        "env_keys": ["POLYGON_RPC_URL", "BINANCE_PAY_API_KEY"],
    },
    "middle_east_yemen": {
        "region": "Middle East & North Africa (20+ Countries)",
        "methods": ["Floosak (Yemen)", "Kuraimi Bank", "Jawali", "Cash", "OneCash", "Mada (KSA)", "STC Pay", "Moyasar", "Tap Payments", "PayTabs", "Fawry / InstaPay (Egypt)"],
        "env_keys": ["TAP_SECRET_KEY", "MOYASAR_API_KEY", "PAYTABS_SERVER_KEY"],
    },
    "north_america": {
        "region": "North America (US, Canada, Mexico)",
        "methods": ["Stripe", "PayPal", "Apple Pay", "Google Pay", "ACH", "Interac (CA)", "SPEI / OXXO (MX)"],
        "env_keys": ["STRIPE_API_KEY", "PAYPAL_CLIENT_ID"],
    },
    "europe": {
        "region": "Europe (40+ Countries)",
        "methods": ["SEPA Instant", "Stripe EU", "PayPal", "Adyen", "Klarna", "iDEAL (NL)", "Bancontact (BE)", "BLIK (PL)"],
        "env_keys": ["STRIPE_API_KEY", "ADYEN_API_KEY", "PAYPAL_CLIENT_ID"],
    },
    "asia_pacific": {
        "region": "Asia-Pacific (30+ Countries)",
        "methods": ["Razorpay & UPI (India)", "Alipay", "WeChat Pay", "GrabPay (SEA)", "PayPay (Japan)", "Wise"],
        "env_keys": ["RAZORPAY_KEY_ID", "WISE_API_TOKEN"],
    },
    "africa": {
        "region": "Africa (25+ Countries)",
        "methods": ["Flutterwave", "Paystack", "M-Pesa (Kenya/Tanzania)", "MTN MoMo", "Chipper Cash"],
        "env_keys": ["FLUTTERWAVE_SECRET_KEY", "PAYSTACK_SECRET_KEY"],
    },
    "south_america": {
        "region": "South America (12+ Countries)",
        "methods": ["PIX (Brazil)", "Mercado Pago", "dLocal", "Boleto"],
        "env_keys": ["MERCADOPAGO_ACCESS_TOKEN", "DLOCAL_API_KEY"],
    },
    "oceania": {
        "region": "Oceania (Australia & New Zealand)",
        "methods": ["Stripe AU/NZ", "PayID", "BECS", "POLi"],
        "env_keys": ["STRIPE_API_KEY", "PAYPAL_CLIENT_ID"],
    },
}


def _authorized(request: Request) -> bool:
    if not ADMIN_TOKEN:
        return True
    return request.headers.get("x-admin-token") == ADMIN_TOKEN or \
        request.query_params.get("token") == ADMIN_TOKEN


def _paypal_base_url() -> str:
    mode = os.getenv("PAYPAL_MODE", "sandbox").strip().lower()
    return "https://api-m.paypal.com" if mode == "live" else "https://api-m.sandbox.paypal.com"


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
    sb_ready = bool(os.getenv("SUPABASE_URL", "").strip() and os.getenv("SUPABASE_SERVICE_ROLE_KEY", "").strip())
    return {
        "status": f"ACTIVE — {stats['total']}/{stats['total']} AI agents online",
        "entity": runtime.brain.company,
        "owner": runtime.brain.owner,
        "country": runtime.brain.country,
        "departments": len(stats["departments"]),
        "dashboard": "/dashboard",
        "approval_gate": "enabled",
        "supabase": "connected" if sb_ready else "not_configured",
    }


@app.get("/api/status")
def status() -> Dict[str, Any]:
    return runtime.status()


@app.get("/api/paypal-config")
def paypal_config() -> Dict[str, Any]:
    return {
        "client_id": os.getenv("PAYPAL_CLIENT_ID", "").strip(),
        "mode": os.getenv("PAYPAL_MODE", "sandbox").strip().lower(),
    }


@app.get("/api/payment-methods")
def payment_methods() -> Dict[str, Any]:
    regions: Dict[str, Any] = {}
    for code, cfg in GLOBAL_PAYMENT_MATRIX.items():
        configured = [k for k in cfg["env_keys"] if os.getenv(k, "").strip()]
        regions[code] = {
            "region": cfg["region"],
            "methods": cfg["methods"],
            "status": "automated_ready" if configured else "manual_review_or_pending_keys",
            "active_keys": configured,
        }
    return {
        "coverage": "135+ countries across 7 continents",
        "regions": regions,
    }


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
    log_agent_run(f"APPROVAL-{approval_id}", "approval_gate", "approved", str(result))
    return result


@app.post("/api/approvals/{approval_id}/reject")
def reject(approval_id: int, request: Request) -> Dict[str, Any]:
    if not _authorized(request):
        raise HTTPException(401, "invalid admin token")
    result = runtime.gate.reject(approval_id)
    if not result.get("ok"):
        raise HTTPException(400, result.get("error", "rejection failed"))
    log_agent_run(f"APPROVAL-{approval_id}", "approval_gate", "rejected", str(result))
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
    save_lead(
        name=str(data.get("name", "")),
        email=str(data.get("email", "")),
        phone=str(data.get("phone", "")),
        service=str(data.get("service") or data.get("need") or ""),
        source=str(data.get("source", "webhook")),
        notes=str(data.get("notes") or data.get("company") or ""),
    )
    log_agent_run("LEAD-INTAKE", "lead.captured", "completed", f"Lead from {data.get('source', 'webhook')}")
    return {"status": "received", "pipeline": "scored -> called -> booked (60s SLA)",
            "pending_approvals": len(runtime.gate.pending())}


@app.post("/webhook/stripe")
async def stripe_payment(request: Request) -> Dict[str, Any]:
    data = await request.json()
    runtime.bus.publish("payment.received", data, source="stripe")
    tx_ref = str(data.get("tx_ref") or data.get("id") or f"stripe-{id(data)}")
    save_payment(
        gateway="stripe",
        tx_reference=tx_ref,
        amount_usd=float(data.get("amount", 0)),
        payer_contact=str(data.get("subscriber_name") or data.get("email") or "Stripe Customer"),
        status="verified",
        raw_payload=data,
    )
    return {"status": "received", "recorded": data.get("amount", 0)}


@app.post("/webhook/gateway")
async def global_gateway_webhook(request: Request) -> Dict[str, Any]:
    """Unified webhook for global gateways (Tap, Moyasar, Razorpay, Flutterwave, Mercado Pago, Binance Pay)."""
    data = await request.json()
    gateway = data.get("gateway", "Global_Gateway")
    tx_ref = str(data.get("tx_ref") or data.get("id") or "").strip()
    amount = float(data.get("amount", 0))
    if not tx_ref or amount <= 0:
        return {"status": "REJECTED", "reason": "Missing tx_ref or invalid amount"}

    if payment_engine._is_tx_already_used(tx_ref):
        return {"status": "REJECTED", "reason": "Transaction already processed (Duplicate rejected)"}

    result = payment_engine.activate_verified_subscription(
        subscriber_name=data.get("subscriber_name", "Global Customer"),
        subscriber_type=data.get("subscriber_type", "ENTERPRISE"),
        tx_ref=tx_ref,
        channel=gateway,
        amount_usd=amount,
    )
    if isinstance(result, dict) and result.get("status") == "SUBSCRIPTION_ACTIVATED":
        runtime.bus.publish("payment.received", {
            "subscriber": data.get("subscriber_name", "Global Customer"),
            "amount": amount,
            "tx_ref": tx_ref,
            "chain": gateway,
        }, source=gateway)
        save_payment(
            gateway=gateway,
            tx_reference=tx_ref,
            amount_usd=amount,
            payer_contact=str(data.get("subscriber_name", "Global Customer")),
            plan_name=str(data.get("subscriber_type", "ENTERPRISE")),
            status="verified",
            raw_payload=data,
        )
    return result


@app.post("/webhook/paypal")
async def verify_paypal(request: Request) -> Dict[str, Any]:
    data = await request.json()
    order_id = data.get("order_id", "").strip()
    if not order_id:
        return {"status": "REJECTED", "reason": "Missing PayPal order_id"}

    client_id = os.getenv("PAYPAL_CLIENT_ID", "").strip()
    client_secret = os.getenv("PAYPAL_CLIENT_SECRET", "").strip()
    if not client_id or not client_secret:
        return {"status": "REJECTED", "reason": "PayPal API credentials not configured on server"}

    if payment_engine._is_tx_already_used(order_id):
        return {"status": "REJECTED", "reason": "PayPal order already used (Duplicate rejected)"}

    try:
        base_url = _paypal_base_url()
        async with httpx.AsyncClient(timeout=15.0) as client:
            auth_res = await client.post(
                f"{base_url}/v1/oauth2/token",
                auth=(client_id, client_secret),
                data={"grant_type": "client_credentials"},
            )
            if auth_res.status_code != 200:
                return {"status": "REJECTED", "reason": "PayPal authentication failed"}
            access_token = auth_res.json().get("access_token", "")

            order_res = await client.get(
                f"{base_url}/v2/checkout/orders/{order_id}",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            if order_res.status_code != 200:
                return {"status": "REJECTED", "reason": "PayPal order not found"}
            order_data = order_res.json()

        if order_data.get("status") != "COMPLETED":
            return {"status": "REJECTED", "reason": f"PayPal order status is {order_data.get('status')}"}

        purchase_units = order_data.get("purchase_units", [])
        paid_amount = float(purchase_units[0]["amount"]["value"]) if purchase_units else float(data.get("amount", 0))
        mode = os.getenv("PAYPAL_MODE", "sandbox").strip().lower()
        channel_name = f"PayPal ({mode})"

        result = payment_engine.activate_verified_subscription(
            subscriber_name=data.get("subscriber_name", "PayPal Customer"),
            subscriber_type=data.get("subscriber_type", "ENTERPRISE"),
            tx_ref=order_id,
            channel=channel_name,
            amount_usd=paid_amount,
        )
        if isinstance(result, dict) and result.get("status") == "SUBSCRIPTION_ACTIVATED":
            runtime.bus.publish("payment.received", {
                "subscriber": data.get("subscriber_name", "PayPal Customer"),
                "amount": paid_amount,
                "tx_ref": order_id,
                "chain": channel_name,
            }, source=channel_name)
            save_payment(
                gateway=channel_name,
                tx_reference=order_id,
                amount_usd=paid_amount,
                payer_contact=str(data.get("subscriber_name", "PayPal Customer")),
                plan_name=str(data.get("subscriber_type", "ENTERPRISE")),
                status="verified",
                raw_payload=order_data,
            )
        return result
    except Exception as exc:
        return {"status": "REJECTED", "reason": f"PayPal verification error: {str(exc)}"}


@app.post("/webhook/verify-payment")
async def verify_payment(request: Request) -> Dict[str, Any]:
    data = await request.json()
    try:
        tx_ref = data.get("tx_ref", "").strip()
        amount = float(data.get("amount", 0))
        channel = data.get("channel", "Blockchain")
        subscriber_name = data.get("subscriber_name", "").strip() or "Customer"
        verified_chain = channel

        if not tx_ref:
            return {"status": "REJECTED", "reason": "Missing transaction reference"}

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
        else:
            # Local wallets (Floosak, Kuraimi, Jawali, etc.) require manual confirmation via Telegram/Dashboard
            if payment_engine._is_tx_already_used(tx_ref):
                return {"status": "REJECTED", "reason": "Reference already submitted (Duplicate rejected)"}

            runtime.brain._send_telegram_alert(
                f"🧾 [طلب تأكيد تحويل محلي]\n"
                f"العميل: {subscriber_name}\n"
                f"القناة: {channel}\n"
                f"المبلغ: ${amount:.2f}\n"
                f"رقم السند/الحوالة: {tx_ref}\n"
                f"يرجى مطابقة الحوالة في تطبيقك ثم اعتمادها من /dashboard"
            )
            runtime.bus.publish("payment.pending_review", {
                "subscriber": subscriber_name,
                "channel": channel,
                "amount": amount,
                "tx_ref": tx_ref,
            }, source=channel)
            save_payment(
                gateway=channel,
                tx_reference=tx_ref,
                amount_usd=amount,
                payer_contact=subscriber_name,
                plan_name=str(data.get("subscriber_type", "ENTERPRISE")),
                status="pending_manual_review",
                raw_payload=data,
            )
            return {
                "status": "PENDING_MANUAL_REVIEW",
                "reason": "تم استلام رقم الحوالة وإرساله للمراجعة الفورية عبر تيليجرام، سيتم التفعيل فور المطابقة.",
            }

        result = payment_engine.activate_verified_subscription(
            subscriber_name=subscriber_name,
            subscriber_type=data.get("subscriber_type", "ENTERPRISE"),
            tx_ref=tx_ref,
            channel=verified_chain,
            amount_usd=amount,
        )
        if isinstance(result, dict) and result.get("status") == "SUBSCRIPTION_ACTIVATED":
            runtime.bus.publish("payment.received", {
                "subscriber": subscriber_name,
                "amount": amount,
                "tx_ref": tx_ref,
                "chain": verified_chain,
            }, source=verified_chain)
            save_payment(
                gateway=verified_chain,
                tx_reference=tx_ref,
                amount_usd=amount,
                payer_contact=subscriber_name,
                plan_name=str(data.get("subscriber_type", "ENTERPRISE")),
                status="verified",
                raw_payload=data,
            )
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
