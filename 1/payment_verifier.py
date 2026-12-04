"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - Real-Time Payment Verification Engine
ENTITY    : AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
PHONE     : 00967776633003 - 00967777852433 | EMAIL: AWSAN@AIDB.LOL
WALLET    : 0xA37B4a7BB6b62A48cC7D54d5baa40493623B5F40
PAYPAL    : awsan.sultan@gmail.com
LOCAL ACC : 00967777852433
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
import json
import hashlib
import sqlite3
import urllib.request
from datetime import datetime
from typing import Dict, Any

class PaymentVerificationEngine:
    def __init__(self, brain):
        self.brain = brain
        self.official_wallet = "0xA37B4a7BB6b62A48cC7D54d5baa40493623B5F40".lower()
        self.official_paypal = "awsan.sultan@gmail.com".lower()
        self.official_local_acc = "00967777852433"
        self.default_rpc = os.getenv("POLYGON_RPC_URL", "https://polygon-rpc.com")
        self._init_ledger()

    def _init_ledger(self):
        """إنشاء سجل مالي غير قابل للتكرار لمنع استخدام أي إيصال مرتين"""
        with sqlite3.connect("databases/money.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS verified_payments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tx_reference TEXT UNIQUE,
                    subscriber_name TEXT,
                    subscriber_type TEXT,
                    payment_channel TEXT,
                    net_amount_usd REAL,
                    network_fee_usd REAL,
                    certificate_hash TEXT,
                    verified_at TIMESTAMP
                )
            """)

    def _is_tx_already_used(self, tx_ref: str) -> bool:
        with sqlite3.connect("databases/money.db") as conn:
            cur = conn.execute("SELECT 1 FROM verified_payments WHERE tx_reference = ?", (tx_ref,))
            return cur.fetchone() is not None

    def verify_evm_blockchain_tx(self, tx_hash: str, expected_amount_usd: float, rpc_url: str = None) -> Dict[str, Any]:
        """خوارزمية التحقق المباشر من معاملة البلوكتشين عبر عقدة RPC"""
        target_rpc = rpc_url or self.default_rpc
        if self._is_tx_already_used(tx_hash):
            return {"verified": False, "reason": "Transaction hash already used (Duplicate rejected)"}

        payload = json.dumps({
            "jsonrpc": "2.0",
            "method": "eth_getTransactionReceipt",
            "params": [tx_hash],
            "id": 1
        }).encode("utf-8")

        try:
            req = urllib.request.Request(
                target_rpc,
                data=payload,
                headers={"Content-Type": "application/json", "User-Agent": "AwsanDewOS/4.0"}
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                result = json.loads(resp.read().decode()).get("result")

            if not result:
                return {"verified": False, "reason": "Transaction not found or still pending confirmation"}

            status_ok = result.get("status") == "0x1"
            to_address = (result.get("to") or "").lower()
            logs_str = json.dumps(result.get("logs", [])).lower()

            wallet_matched = (to_address == self.official_wallet) or (self.official_wallet[2:] in logs_str)

            if status_ok and wallet_matched:
                return {
                    "verified": True,
                    "channel": "Blockchain Web3 (EVM/Polygon)",
                    "tx_hash": tx_hash,
                    "destination": self.official_wallet,
                    "net_amount_usd": expected_amount_usd
                }
            return {"verified": False, "reason": "Transaction failed or destination wallet mismatch"}
        except Exception as e:
            return {"verified": False, "reason": f"Blockchain RPC verification error: {str(e)}"}

    def activate_verified_subscription(self, subscriber_name: str, subscriber_type: str, tx_ref: str, channel: str, amount_usd: float, fee_usd: float = 0.0) -> Dict[str, Any]:
        """تسجيل الدفعة المؤكدة، إصدار شهادة حقوق الطرفين، وتفعيل وكلاء الاشتراك"""
        if self._is_tx_already_used(tx_ref):
            return {"status": "REJECTED", "reason": "Duplicate transaction reference"}

        cert_raw = f"{self.brain.company}|{subscriber_name}|{tx_ref}|{amount_usd}|{datetime.utcnow().isoformat()}"
        cert_hash = hashlib.sha256(cert_raw.encode()).hexdigest()

        with sqlite3.connect("databases/money.db") as conn:
            conn.execute("""
                INSERT INTO verified_payments (tx_reference, subscriber_name, subscriber_type, payment_channel, net_amount_usd, network_fee_usd, certificate_hash, verified_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (tx_ref, subscriber_name, subscriber_type, channel, amount_usd, fee_usd, cert_hash, datetime.utcnow().isoformat()))

        agent = self.brain.spawn_dynamic_agent(department="Operations", task_id=tx_ref[:10])

        alert_msg = (
            f"💰 [CONFIRMED REVENUE - {self.brain.company}]\n"
            f"Subscriber: {subscriber_name} ({subscriber_type})\n"
            f"Channel: {channel}\n"
            f"Net Received: ${amount_usd:,.2f} (Fee: ${fee_usd:,.2f})\n"
            f"TX Ref: {tx_ref}\n"
            f"Rights Certificate (SHA-256): {cert_hash[:16]}...\n"
            f"Assigned Agent: {agent['agent_uid']}"
        )
        self.brain._send_telegram_alert(alert_msg)

        return {
            "status": "SUBSCRIPTION_ACTIVATED",
            "subscriber": subscriber_name,
            "certificate_hash": cert_hash,
            "assigned_agent": agent
        }
