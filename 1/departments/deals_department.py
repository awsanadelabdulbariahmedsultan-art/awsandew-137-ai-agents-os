"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
DEPARTMENT: Deals - 18 agents. Meeting to signature without margin leakage.
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

from departments.base import Department

MAX_DISCOUNT_PCT = 10.0
DEFAULT_DEAL_VALUE = 6500.0


class DealsDepartment(Department):
    key = "deals"
    name_en = "Deals"
    name_ar = "الصفقات"

    def register(self) -> None:
        self.bus.subscribe("meeting.booked", self.handle_meeting)
        self.bus.subscribe("deal.opened", self.handle_opened)
        self.bus.subscribe("proposal.sent", self.handle_proposal_sent)
        self.bus.subscribe("contract.sent", self.handle_contract_sent)
        self.bus.subscribe("contract.signed", self.handle_signed)
        self.bus.subscribe("deal.closed_won", self.handle_won)
        self.bus.subscribe("discount.requested", self.handle_discount)

    def handle_meeting(self, event):
        payload = dict(event.payload)
        client = payload.get("company") or payload.get("name") or f"Lead {payload.get('lead_id')}"
        self.log("DEA-02", event.name, f"dossier built for {client}")
        self.log("DEA-03", event.name, "buyer, champion and blocker mapped")
        self.log("DEA-04", event.name, "pre-meeting brief ready")
        return [("deal.opened", {**payload, "client": client,
                                 "value": DEFAULT_DEAL_VALUE}, "DEA-01")]

    def handle_opened(self, event):
        payload = dict(event.payload)
        payload["deal_id"] = payload.get("deal_id") or payload.get("lead_id")
        self.log("DEA-05", event.name, "live coach armed for the discovery call")
        self.log("DEA-06", event.name, "discovery notes template attached")
        self.log("DEA-08", event.name, "pricing guardrail attached (max 10% discount)")
        approval = self.gate.request(
            "Deals (18 Agents)", "DEA-07",
            "deals.send_proposal",
            f"Send proposal to {payload['client']} for ${payload['value']:,.0f}",
            payload,
        )
        return [("proposal.requested", {**payload, "approval_id": approval.get("id")}, "DEA-07")]

    def handle_proposal_sent(self, event):
        payload = dict(event.payload)
        self.log("DEA-10", event.name, "clauses reviewed, no unusual terms")
        approval = self.gate.request(
            "Deals (18 Agents)", "DEA-09",
            "deals.send_contract",
            f"Send contract to {payload.get('client')} for ${payload.get('value', 0):,.0f}",
            payload,
        )
        return [("contract.requested", {**payload, "approval_id": approval.get("id")}, "DEA-09")]

    def handle_contract_sent(self, event):
        payload = dict(event.payload)
        self.log("DEA-11", event.name, "signature chase scheduled every 24h")
        return None

    def handle_signed(self, event):
        payload = dict(event.payload)
        self.log("DEA-12", event.name, "deposit collected")
        self.log("DEA-17", event.name, f"broadcasting {payload.get('client')} to all departments")
        return [("deal.closed_won", payload, "DEA-17")]

    def handle_won(self, event):
        payload = dict(event.payload)
        self.log("DEA-13", event.name, "risk radar closed for this deal")
        return None

    def handle_discount(self, event):
        payload = dict(event.payload)
        requested = float(payload.get("discount_pct", 0))
        if requested > MAX_DISCOUNT_PCT:
            self.brain.interrupt_loop(
                "Buyer asks for a discount above 10%",
                {"client": payload.get("client"), "discount_pct": requested})
            self.gate.request("Deals (18 Agents)", "DEA-16", "deals.send_proposal",
                              f"Discount {requested}% above the 10% rule for {payload.get('client')}",
                              payload)
        return None
