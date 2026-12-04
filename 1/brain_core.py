"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
MODULE    : Company Brain - the shared memory every agent reads and writes
ENTITY    : AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
PHONE     : 00967776633003 - 00967777852433 | EMAIL: AWSAN@AIDB.LOL
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
The brain is not a chatbot. It is the single memory that makes a closed deal in
Sales visible to Operations, Marketing and Back Office at the same moment.
"""

import os
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional

from core.db import Database

KNOWLEDGE_DIR = os.getenv("AWSAN_KNOWLEDGE_DIR", "knowledge_base")
KNOWLEDGE_CATEGORIES = [
    "institution", "brand", "customers", "offers",
    "policies", "processes", "reporting", "sales-playbook",
]


class CompanyBrain:
    def __init__(self, db: Optional[Database] = None, notifier=None, gate=None):
        self.owner = "ENG.AWSAN ADEL ABDULBARI AHMED SULTAN"
        self.country = "YEMEN"
        self.owner_id = "01010305468"
        self.phones = ["00967776633003", "00967777852433"]
        self.email = "AWSAN@AIDB.LOL"
        self.company = "AWSAN DEW FOR MARKETING SERVICES"
        self.company_ar = "مؤسسة أوسان دو لخدمات التسويق"
        self.db = db or Database()
        self.notifier = notifier
        self.gate = gate
        self.knowledge_dir = KNOWLEDGE_DIR

    # ------------------------------------------------------------------ knowledge
    def _ensure_structure(self) -> None:
        os.makedirs(self.knowledge_dir, exist_ok=True)
        for category in KNOWLEDGE_CATEGORIES:
            os.makedirs(os.path.join(self.knowledge_dir, category), exist_ok=True)

    def load_institution_knowledge(self) -> Dict[str, List[str]]:
        loaded: Dict[str, List[str]] = {}
        for category in KNOWLEDGE_CATEGORIES:
            path = os.path.join(self.knowledge_dir, category)
            if os.path.isdir(path):
                loaded[category] = sorted(f for f in os.listdir(path) if f.endswith(".md"))
        return loaded

    def knowledge_context(self, categories: Optional[List[str]] = None) -> str:
        """Returns the readable knowledge every agent can reason over."""
        blocks: List[str] = []
        for category in categories or KNOWLEDGE_CATEGORIES:
            path = os.path.join(self.knowledge_dir, category)
            if not os.path.isdir(path):
                continue
            for filename in sorted(os.listdir(path)):
                if not filename.endswith(".md"):
                    continue
                with open(os.path.join(path, filename), "r", encoding="utf-8") as handle:
                    blocks.append(f"## {category}/{filename}\n{handle.read().strip()}")
        return "\n\n".join(blocks)

    # ------------------------------------------------------------------ alerts
    def notify(self, text: str) -> dict:
        if self.notifier:
            return self.notifier.send(text)
        print(text)
        return {"delivered": False, "mode": "console"}

    def request_human_approval(self, department: str, agent_name: str,
                               action_payload: Dict[str, Any]) -> dict:
        if self.gate:
            return self.gate.request(department, agent_name, "generic.review",
                                     "Manual review requested", action_payload)
        self.notify(f"🔔 APPROVAL REQUIRED — {department} / {agent_name}: {action_payload}")
        return {"status": "pending", "agent": agent_name}

    def interrupt_loop(self, trigger_name: str, context: Dict[str, Any]) -> dict:
        text = (f"🚨 LOOP INTERRUPTED — {trigger_name}\n"
                f"Owner: {self.owner}\nDetails: {context}")
        print(text)
        return self.notify(text)

    # ------------------------------------------------------------------ monday page
    def _week_start(self) -> str:
        now = datetime.now(timezone.utc)
        start = now - timedelta(days=now.weekday())
        return start.replace(hour=0, minute=0, second=0, microsecond=0).isoformat()

    def monday_payload(self) -> Dict[str, Any]:
        week_start = self._week_start()
        revenue_rows = self.db.query(
            "money.db",
            "SELECT ad_source, COALESCE(SUM(amount),0) AS total FROM transactions "
            "WHERE created_at >= ? AND invoice_status IN ('issued','paid') "
            "GROUP BY ad_source ORDER BY total DESC",
            (week_start,),
        )
        revenue_by_source = [
            {"source": row["ad_source"] or "direct / referral", "amount": round(row["total"], 2)}
            for row in revenue_rows
        ]
        total_revenue = round(sum(item["amount"] for item in revenue_by_source), 2)

        today = datetime.now(timezone.utc).date().isoformat()
        late_projects = self.db.query(
            "projects.db",
            "SELECT client, deadline, progress FROM projects "
            "WHERE status != 'completed' AND deadline IS NOT NULL AND deadline < ?",
            (today,),
        )
        pending_approvals = self.gate.pending() if self.gate else []
        leads = self.db.query(
            "customers.db", "SELECT status, COUNT(*) AS n FROM leads GROUP BY status"
        )
        lead_stats = {row["status"] or "new": row["n"] for row in leads}

        risks: List[str] = []
        for project in late_projects:
            risks.append(f"Project late: {project['client']} (deadline {project['deadline']}, {project['progress']}% done)")
        if pending_approvals:
            risks.append(f"{len(pending_approvals)} decision(s) waiting on the owner")
        if total_revenue == 0:
            risks.append("No revenue booked this week yet")

        actions: List[str] = []
        for approval in pending_approvals[:3]:
            actions.append(f"Approve #{approval['id']}: {approval['summary']}")
        if not actions:
            actions.append("Review the top 3 at-risk clients with the Customer desk")

        return {
            "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
            "week_start": week_start,
            "entity": self.company,
            "total_revenue_usd": total_revenue,
            "revenue_by_source": revenue_by_source,
            "risks": risks,
            "actions": actions,
            "pending_approvals": len(pending_approvals),
            "leads": lead_stats,
        }

    def monday_markdown(self) -> str:
        data = self.monday_payload()
        lines = [
            f"# Monday Page — {data['generated_at'][:10]}",
            f"**{self.company}** ({self.company_ar}) · Owner: {self.owner}",
            "",
            f"## 1. Where the money came from — ${data['total_revenue_usd']:,.2f} this week",
        ]
        if data["revenue_by_source"]:
            lines += [f"- {item['source']}: ${item['amount']:,.2f}" for item in data["revenue_by_source"]]
        else:
            lines.append("- No transactions recorded yet.")
        lines += ["", f"## 2. What is at risk — {len(data['risks'])} item(s)"]
        lines += [f"- {risk}" for risk in data["risks"]] or ["- Nothing at risk. Rare, enjoy it."]
        lines += ["", "## 3. What to do next"]
        lines += [f"- [ ] {action}" for action in data["actions"]]
        lines += ["", f"_Pipeline: {data['leads']} · Pending approvals: {data['pending_approvals']}_"]
        return "\n".join(lines)

    def publish_monday(self) -> str:
        report = self.monday_markdown()
        os.makedirs("reports", exist_ok=True)
        filename = f"reports/monday-{datetime.now(timezone.utc).date().isoformat()}.md"
        with open(filename, "w", encoding="utf-8") as handle:
            handle.write(report + "\n")
        self.notify(report)
        return report

    # ------------------------------------------------------------------ status
    def generate_monday_page(self) -> str:
        return self.monday_markdown()

    def generate_system_status(self) -> str:
        from agents import registry

        stats = registry.stats()
        knowledge = self.load_institution_knowledge()
        total_files = sum(len(files) for files in knowledge.values())
        lines = [
            "=" * 68,
            f" company status --monday ({datetime.now(timezone.utc).date().isoformat()})",
            f" Entity   : {self.company} ({self.company_ar})",
            f" Owner    : {self.owner} | ID: {self.owner_id} | {self.country}",
            f" Contact  : {' / '.join(self.phones)} | {self.email}",
            "=" * 68,
            f" - AI Agents        : {stats['total']} registered across {len(stats['departments'])} departments",
            f" - Approval gates   : {stats['owner_approval_required']} actions require the owner",
            f" - Knowledge Base   : {len(knowledge)} modules ({total_files} files loaded)",
            f" - Pending approvals: {len(self.gate.pending()) if self.gate else 0}",
            "=" * 68,
        ]
        return "\n".join(lines)
