"""
================================================================================
MODULE    : Runtime - wires the brain, the bus, the gate and the 7 departments
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import json
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional

from agents import registry
from brain_core import CompanyBrain
from core.approvals import ApprovalGate
from core.db import Database, utcnow
from core.events import Event, EventBus
from integrations import crm, elevenlabs, higgsfield, stripe_gateway
from integrations.telegram import Notifier


class Runtime:
    def __init__(self, echo: bool = True, db_dir: str | None = None):
        self.echo = echo
        self.db = Database(db_dir)
        self.db.init_all()
        self.notifier = Notifier(echo=echo)
        self.gate = ApprovalGate(self.db, self.notifier)
        self.brain = CompanyBrain(self.db, self.notifier, self.gate)
        self.bus = EventBus(self.db, echo=echo)
        self.departments: Dict[str, Any] = {}
        self._install_departments()
        self._register_actions()

    # ------------------------------------------------------------------ wiring
    def _install_departments(self) -> None:
        from departments import (back_office_department, customer_department,
                                 deals_department, intelligence_department,
                                 marketing_department, operations_department,
                                 sales_department)
        classes = {
            "sales": sales_department.SalesDepartment,
            "deals": deals_department.DealsDepartment,
            "marketing": marketing_department.MarketingDepartment,
            "operations": operations_department.OperationsDepartment,
            "intelligence": intelligence_department.IntelligenceDepartment,
            "customer": customer_department.CustomerDepartment,
            "back_office": back_office_department.BackOfficeDepartment,
        }
        for key, cls in classes.items():
            department = cls(self)
            department.register()
            self.departments[key] = department

    # ------------------------------------------------------------------ logging
    def log(self, agent_id: str, event_name: str, status: str = "ok", detail: str = "") -> None:
        agent = registry.get(agent_id)
        self.db.execute(
            "company.db",
            "INSERT INTO agent_runs (agent_id, agent_name, event_name, status, detail, created_at) "
            "VALUES (?,?,?,?,?,?)",
            (agent.id, agent.name_en, event_name, status, detail, utcnow()),
        )
        if self.echo:
            print(f"      ↳ {agent.id} {agent.name_en:<26} {detail}")

    # ------------------------------------------------------------------ business data
    def create_lead(self, data: Dict[str, Any]) -> int:
        lead_id = self.db.execute(
            "customers.db",
            "INSERT INTO leads (name,email,phone,company,need,source,intent_score,status,assigned_agent,updated_at) "
            "VALUES (?,?,?,?,?,?,?,?,?,?)",
            (data.get("name"), data.get("email"), data.get("phone"), data.get("company"),
             data.get("need"), data.get("source"), data.get("intent_score", 0),
             data.get("status", "new"), data.get("assigned_agent", ""), utcnow()),
        )
        return lead_id

    def get_lead(self, lead_id: int) -> Optional[dict]:
        rows = self.db.query("customers.db", "SELECT * FROM leads WHERE id=?", (lead_id,))
        return rows[0] if rows else None

    def update_lead(self, lead_id: int, **fields) -> None:
        if not fields:
            return
        fields["updated_at"] = utcnow()
        clause = ", ".join(f"{key}=?" for key in fields)
        self.db.execute("customers.db", f"UPDATE leads SET {clause} WHERE id=?",
                        tuple(fields.values()) + (lead_id,))

    def create_project(self, client: str, service: str, days: int = 14,
                       source: str = "direct") -> int:
        deadline = (datetime.now(timezone.utc) + timedelta(days=days)).date().isoformat()
        return self.db.execute(
            "projects.db",
            "INSERT INTO projects (client, service_type, deadline, health_score, status, progress, created_at, source) "
            "VALUES (?,?,?,?,?,?,?,?)",
            (client, service, deadline, 100, "active", 0, utcnow(), source),
        )

    def progress_project(self, project_id: int, progress: int) -> None:
        status = "completed" if progress >= 100 else "active"
        self.db.execute("projects.db",
                        "UPDATE projects SET progress=?, status=? WHERE id=?",
                        (progress, status, project_id))

    def record_transaction(self, client: str, amount: float, source: str,
                           invoice_status: str = "open") -> int:
        return self.db.execute(
            "money.db",
            "INSERT INTO transactions (client, amount, ad_source, invoice_status, created_at) "
            "VALUES (?,?,?,?,?)",
            (client, amount, source, invoice_status, utcnow()),
        )

    # ------------------------------------------------------------------ gated actions
    def _register_actions(self) -> None:
        """The only way a gated action executes. Each one publishes its own event."""

        def send_proposal(payload: dict) -> dict:
            self.log("DEA-07", "proposal.sent", detail=f"proposal for {payload.get('client')}")
            self.bus.publish("proposal.sent", payload, source="DEA-07")
            return {"ok": True, "proposal_id": f"PROP-{payload.get('deal_id', 0)}"}

        def send_contract(payload: dict) -> dict:
            self.log("DEA-09", "contract.sent", detail=f"contract for {payload.get('client')}")
            self.bus.publish("contract.sent", payload, source="DEA-09")
            return {"ok": True, "contract_id": f"CTR-{payload.get('deal_id', 0)}"}

        def publish_video_ad(payload: dict) -> dict:
            result = higgsfield.render_ad(payload.get("hook", ""))
            self.log("MKT-07", "creative.published",
                     detail=f"{len(result.get('outputs', []))} ads rendered, {result['mode']}")
            self.bus.publish("creative.published", {**payload, "ads": result.get("outputs", [])},
                             source="MKT-07")
            return result

        def move_budget(payload: dict) -> dict:
            allocations = payload.get("allocations", [])
            self.log("MKT-21", "budget.moved",
                     detail=", ".join(f"{a['campaign']}={a['budget_share_pct']}%" for a in allocations))
            self.bus.publish("budget.moved", payload, source="MKT-21")
            return {"ok": True, "allocations": allocations}

        def issue_invoice(payload: dict) -> dict:
            result = stripe_gateway.create_invoice(
                payload.get("client", ""), float(payload.get("amount", 0)), payload.get("service", ""))
            invoice_id = result.get("invoice_id", "")
            self.db.execute("money.db",
                            "UPDATE transactions SET invoice_status='issued' WHERE id=?",
                            (payload.get("transaction_id"),))
            self.log("OPS-16", "invoice.issued",
                     detail=f"{payload.get('client')} ${payload.get('amount')} ({result['mode']})")
            self.bus.publish("invoice.issued",
                             {**payload, "invoice_id": invoice_id, "mode": result["mode"]},
                             source="OPS-16")
            return {"ok": True, "invoice_id": invoice_id}

        def save_offer(payload: dict) -> dict:
            self.log("CST-19", "churn.save_offer_sent", detail=f"save offer to {payload.get('client')}")
            self.bus.publish("churn.save_offer_sent", payload, source="CST-19")
            return {"ok": True}

        def launch_campaign(payload: dict) -> dict:
            self.log("MKT-11", "campaign.live", detail=f"{payload.get('campaign')} live on Meta")
            self.bus.publish("campaign.live", payload, source="MKT-11")
            return {"ok": True}

        for key, action in {
            "deals.send_proposal": send_proposal,
            "deals.send_contract": send_contract,
            "marketing.publish_video_ad": publish_video_ad,
            "marketing.move_budget": move_budget,
            "operations.issue_invoice": issue_invoice,
            "customer.save_offer": save_offer,
            "marketing.launch_campaign": launch_campaign,
        }.items():
            self.gate.register(key, action)

    # ------------------------------------------------------------------ helpers
    def approvals_pending(self) -> List[dict]:
        return self.gate.pending()

    def auto_approve_all(self, actor: str = "ENG.AWSAN") -> List[dict]:
        results = []
        for approval in self.gate.pending():
            results.append(self.gate.approve(approval["id"], actor))
        return results

    def status(self) -> Dict[str, Any]:
        stats = registry.stats()
        return {
            "entity": self.brain.company,
            "owner": self.brain.owner,
            "agents": stats,
            "pending_approvals": len(self.gate.pending()),
            "departments": [
                {"key": key, "name_en": info["name_en"], "name_ar": info["name_ar"],
                 "count": stats["departments"][key], "color": info["color"],
                 "mission": info["mission"]}
                for key, info in registry.DEPARTMENTS.items()
            ],
        }
