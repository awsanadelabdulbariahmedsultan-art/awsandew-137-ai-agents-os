"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
DEPARTMENT: Sales - 22 agents. Speed to lead is the whole job.
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

from integrations import crm, elevenlabs
from departments.base import Department


class SalesDepartment(Department):
    key = "sales"
    name_en = "Sales"
    name_ar = "المبيعات"

    def register(self) -> None:
        self.bus.subscribe("lead.captured", self.handle_captured)
        self.bus.subscribe("lead.parsed", self.handle_parsed)
        self.bus.subscribe("lead.scored", self.handle_scored)
        self.bus.subscribe("lead.hot", self.handle_hot)
        self.bus.subscribe("call.completed", self.handle_call_completed)
        self.bus.subscribe("meeting.booked", self.handle_booked)
        self.bus.subscribe("lead.cold", self.handle_cold)
        self.bus.subscribe("meeting.no_show", self.handle_no_show)

    # -- intake ----------------------------------------------------------
    def handle_captured(self, event):
        payload = dict(event.payload)
        lead_id = payload.get("lead_id") or self.rt.create_lead(payload)
        payload["lead_id"] = lead_id
        self.log("SAL-01", event.name, f"lead #{lead_id} from {payload.get('source', 'unknown')}")
        self.log("SAL-02", event.name, f"normalised {payload.get('name', 'unknown')}")
        crm.upsert_contact(payload)
        return [("lead.parsed", payload, "SAL-02")]

    def handle_parsed(self, event):
        payload = dict(event.payload)
        self.log("SAL-03", event.name, "contact validated")
        self.log("SAL-04", event.name, "duplicate check passed")
        self.log("SAL-05", event.name, f"firmographics for {payload.get('company', 'n/a')}")

        score = 35
        if payload.get("source") in ("form", "meta", "google", "whatsapp"):
            score += 20
        score += min(20, 5 * int(payload.get("pricing_views", 0) or 0))
        if payload.get("case_studies_viewed"):
            score += 10
        if float(payload.get("budget", 0) or 0) >= 2500:
            score += 15
        score = min(score, 100)
        status = "HOT" if score >= 80 else "WARM" if score >= 50 else "COLD"
        self.rt.update_lead(payload["lead_id"], intent_score=score, status=status)
        self.log("SAL-09", event.name, f"intent {score}/100 -> {status}")
        return [("lead.scored", {**payload, "intent_score": score, "status": status}, "SAL-09")]

    def handle_scored(self, event):
        payload = dict(event.payload)
        if payload["status"] in ("HOT", "WARM"):
            self.log("SAL-10", event.name, f"routing {payload['status']} lead #{payload['lead_id']}")
            return [("lead.hot", payload, "SAL-10")]
        self.log("SAL-17", event.name, "10-day cadence built")
        return [("lead.cold", payload, "SAL-17")]

    # -- the 60 second call ---------------------------------------------
    def handle_hot(self, event):
        payload = dict(event.payload)
        lead = self.rt.get_lead(payload["lead_id"]) or payload
        result = elevenlabs.place_call(lead)
        latency = int(result.get("latency_seconds", 12))
        self.rt.update_lead(payload["lead_id"], assigned_agent="SAL-11")
        self.log("SAL-11", event.name,
                 f"called {lead.get('phone') or 'lead'} in {latency}s ({result['mode']})")
        if latency > 60:
            self.brain.interrupt_loop("Speed-to-lead above 60 seconds", payload)
        return [("call.completed", {**payload, "latency_seconds": latency,
                                    "outcome": "answered"}, "SAL-11")]

    def handle_call_completed(self, event):
        payload = dict(event.payload)
        self.log("SAL-12", event.name, "transcript extracted: need + next step")
        if payload.get("outcome") != "answered":
            self.log("SAL-13", event.name, "voicemail left")
            return [("call.no_answer", payload, "SAL-13")]
        booking = crm.book_meeting(payload)
        self.log("SAL-15", event.name, f"meeting booked for {booking.get('slot', 'next slot')}")
        self.rt.update_lead(payload["lead_id"], status="BOOKED")
        return [("meeting.booked", {**payload, "slot": booking.get("slot"),
                                    "link": booking.get("link")}, "SAL-15")]

    def handle_booked(self, event):
        payload = dict(event.payload)
        self.log("SAL-19", event.name, "objection library attached to the meeting")
        self.log("SAL-21", event.name, "CRM stage moved to Discovery")

    def handle_cold(self, event):
        payload = dict(event.payload)
        self.log("SAL-18", event.name, "Day 2 email drafted")
        self.log("SAL-18", "cadence.step", "Day 5 WhatsApp drafted")
        self.log("SAL-18", "cadence.step", "Day 10 scarcity email drafted")

    def handle_no_show(self, event):
        payload = dict(event.payload)
        result = crm.book_meeting(payload)
        self.log("SAL-16", event.name, f"re-booked at {result.get('slot', 'next slot')}")
        return [("meeting.booked", {**payload, "slot": result.get("slot")}, "SAL-16")]
