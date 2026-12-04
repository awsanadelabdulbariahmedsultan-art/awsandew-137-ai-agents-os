"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
DEPARTMENT: Operations - 20 agents. Signature in, delivery out, invoice out.
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

from departments.base import Department

STAGES = ["Discovery", "Strategy", "Creative", "Build", "Launch"]


class OperationsDepartment(Department):
    key = "operations"
    name_en = "Operations"
    name_ar = "العمليات"

    def register(self) -> None:
        self.bus.subscribe("deal.closed_won", self.handle_won)
        self.bus.subscribe("project.created", self.handle_created)
        self.bus.subscribe("project.progress", self.handle_progress)
        self.bus.subscribe("project.completed", self.handle_completed)
        self.bus.subscribe("invoice.issued", self.handle_invoice)
        self.bus.subscribe("task.blocked", self.handle_blocked)

    def handle_won(self, event):
        payload = dict(event.payload)
        client = payload.get("client", "client")
        self.log("OPS-01", event.name, f"contract intake for {client}")
        project_id = self.rt.create_project(client, "AI Marketing System", days=14,
                                           source=payload.get("source", "direct"))
        self.log("OPS-02", event.name, f"project #{project_id} scaffolded: {' > '.join(STAGES)}")
        return [("project.created", {**payload, "project_id": project_id,
                                     "stages": STAGES}, "OPS-02")]

    def handle_created(self, event):
        payload = dict(event.payload)
        self.log("OPS-03", event.name, "designer, media buyer, account manager assigned")
        self.log("OPS-04", event.name, "kickoff email queued")
        self.log("OPS-05", event.name, "client portal invite sent")
        self.log("OPS-06", event.name, "14-day timeline planned backwards from launch")
        self.log("OPS-07", event.name, "tasks created and dated")

    def handle_progress(self, event):
        payload = dict(event.payload)
        project_id = payload["project_id"]
        progress = int(payload.get("progress", 0))
        self.rt.progress_project(project_id, progress)
        self.log("OPS-14", event.name, f"project #{project_id} at {progress}%")
        if progress >= 100:
            return [("project.completed", payload, "OPS-14")]
        return None

    def handle_completed(self, event):
        payload = dict(event.payload)
        client = payload.get("client", "client")
        self.log("OPS-19", event.name, "post-launch retro written")
        self.log("OPS-18", event.name, "handover pack sent to Customer desk")
        amount = float(payload.get("value", 6500.0))
        rows = self.db.query("projects.db", "SELECT source FROM projects WHERE id=?",
                             (payload.get("project_id"),))
        source = payload.get("source") or (rows[0]["source"] if rows else None) or "direct"
        transaction_id = self.rt.record_transaction(client, amount, source, "draft")
        approval = self.gate.request(
            "Operations (20 Agents)", "OPS-16", "operations.issue_invoice",
            f"Invoice {client} ${amount:,.0f} now that delivery is complete",
            {**payload, "amount": amount, "transaction_id": transaction_id,
             "service": "AI Marketing System"},
        )
        return [("invoice.requested", {**payload, "approval_id": approval.get("id"),
                                       "amount": amount}, "OPS-16")]

    def handle_invoice(self, event):
        payload = dict(event.payload)
        self.log("OPS-17", event.name, "payment reminder scheduled for due date")

    def handle_blocked(self, event):
        payload = dict(event.payload)
        self.brain.interrupt_loop("Task blocked more than 24h", payload)
