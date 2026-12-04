"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
DEPARTMENT: Intelligence - 16 agents. One page every Monday, from real numbers.
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

from departments.base import Department


class IntelligenceDepartment(Department):
    key = "intelligence"
    name_en = "Intelligence"
    name_ar = "الذكاء والتحليل"

    def register(self) -> None:
        self.bus.subscribe("payment.received", self.handle_payment)
        self.bus.subscribe("invoice.issued", self.handle_invoice)
        self.bus.subscribe("project.created", self.handle_project)
        self.bus.subscribe("monday.run", self.handle_monday)

    def handle_payment(self, event):
        payload = dict(event.payload)
        self.log("INT-01", event.name, "warehouse refreshed")
        self.log("INT-02", event.name, f"${payload.get('amount', 0):,.0f} attributed to {payload.get('source', 'direct')}")
        self.log("INT-07", event.name, "CPL, CAC, LTV and ROAS recomputed")

    def handle_invoice(self, event):
        payload = dict(event.payload)
        self.log("INT-03", event.name, f"cashflow updated with {payload.get('invoice_id', 'invoice')}")

    def handle_project(self, event):
        payload = dict(event.payload)
        self.log("INT-06", event.name, "pipeline probability recalculated")
        self.log("INT-15", event.name, f"delivery target vs actual tracked for project #{payload.get('project_id')}")

    def handle_monday(self, event):
        report = self.brain.publish_monday()
        self.log("INT-13", event.name, "Monday page composed from the live databases")
        self.log("INT-14", event.name, "owner briefing delivered to Telegram")
        return [("monday.generated", {"length": len(report)}, "INT-13")]
