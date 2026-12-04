"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
DEPARTMENT: Customer - 20 agents. Keep the client alive and buying more.
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

from departments.base import Department


class CustomerDepartment(Department):
    key = "customer"
    name_en = "Customer"
    name_ar = "خدمة العملاء"

    def register(self) -> None:
        self.bus.subscribe("project.created", self.handle_created)
        self.bus.subscribe("project.completed", self.handle_completed)
        self.bus.subscribe("ticket.received", self.handle_ticket)
        self.bus.subscribe("review.received", self.handle_review)
        self.bus.subscribe("payment.received", self.handle_payment)

    def handle_created(self, event):
        payload = dict(event.payload)
        self.log("CST-12", event.name, f"onboarding concierge opened for {payload.get('client')}")
        self.log("CST-13", event.name, "day-7 and day-30 check-in calls scheduled")
        self.log("CST-07", event.name, "knowledge pack shared with the client")

    def handle_completed(self, event):
        payload = dict(event.payload)
        self.log("CST-08", event.name, "review request queued at peak satisfaction")
        self.log("CST-20", event.name, "monthly report scheduled")
        return [("review.requested", payload, "CST-08")]

    def handle_ticket(self, event):
        payload = dict(event.payload)
        self.log("CST-04", event.name, f"ticket classified: {payload.get('type', 'general')}")
        self.log("CST-01", event.name, "answer drafted from the knowledge base")
        if payload.get("wants_human"):
            self.log("CST-06", event.name, "escalating: client asked for a person", status="escalated")
            self.brain.interrupt_loop("Customer wants a person", payload)
            return None
        self.log("CST-05", event.name, "SLA timer started (first reply < 2 min)")
        return [("ticket.answered", payload, "CST-01")]

    def handle_review(self, event):
        payload = dict(event.payload)
        rating = int(payload.get("rating", 5))
        if rating <= 2:
            self.log("CST-10", event.name, f"bad review ({rating}/5) caught", status="escalated")
            self.brain.interrupt_loop("Bad review posted", payload)
            approval = self.gate.request(
                "Customer (20 Agents)", "CST-19", "customer.save_offer",
                f"Send a save offer to {payload.get('client')}",
                payload,
            )
            return [("churn.flagged", {**payload, "approval_id": approval.get("id")}, "CST-10")]
        self.log("CST-11", event.name, "happy client turned into a testimonial")
        return None

    def handle_payment(self, event):
        payload = dict(event.payload)
        self.log("CST-15", event.name, "upsell window evaluated")
        self.log("CST-17", event.name, "referral ask scheduled for day 45")
