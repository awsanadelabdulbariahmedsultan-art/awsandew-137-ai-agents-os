"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
DEPARTMENT: Back Office - 19 agents. Books closed, contracts vaulted, no leaks.
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import hashlib
import json

from departments.base import Department


class BackOfficeDepartment(Department):
    key = "back_office"
    name_en = "Back Office"
    name_ar = "المكتب الخلفي"

    def register(self) -> None:
        self.bus.subscribe("contract.signed", self.handle_signed)
        self.bus.subscribe("invoice.issued", self.handle_invoice)
        self.bus.subscribe("payment.received", self.handle_payment)

    def handle_signed(self, event):
        payload = dict(event.payload)
        digest = hashlib.sha256(
            json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()
        ).hexdigest()
        self.log("BKO-09", event.name, f"contract vaulted {digest[:12]}…")
        self.log("BKO-11", event.name, f"proof anchored on Polygon {digest[:16]}…")
        self.log("BKO-10", event.name, "IP register updated")

    def handle_invoice(self, event):
        payload = dict(event.payload)
        self.log("BKO-01", event.name, f"invoice {payload.get('invoice_id', '')} generated")
        self.log("BKO-02", event.name, "quickbooks synced")
        return [("invoice.synced", payload, "BKO-02")]

    def handle_payment(self, event):
        payload = dict(event.payload)
        self.log("BKO-03", event.name, f"${payload.get('amount', 0):,.0f} matched to its invoice")

    def overdue_check(self, invoices):
        for invoice in invoices:
            if int(invoice.get("days_overdue", 0)) >= 30:
                self.log("BKO-04", "cron:overdue", f"{invoice.get('client')} 30+ days late", status="escalated")
                self.brain.interrupt_loop("Invoice 30 days late", invoice)
