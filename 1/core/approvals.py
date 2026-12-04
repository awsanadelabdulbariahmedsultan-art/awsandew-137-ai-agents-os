"""
================================================================================
MODULE    : Human approval gate (nothing leaves the company without the owner)
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
Design rule: a gated action is a function registered by key. The gate stores it
as PENDING. Only approve() can run it, and it runs exactly once.
"""

import json
from typing import Callable, Dict, List, Optional

from core.db import Database, utcnow


class ApprovalGate:
    def __init__(self, db: Database, notifier=None):
        self.db = db
        self.notifier = notifier
        self._actions: Dict[str, Callable[[dict], dict]] = {}

    # ------------------------------------------------------------------ registry
    def register(self, action_key: str, action: Callable[[dict], dict]) -> None:
        self._actions[action_key] = action

    # ------------------------------------------------------------------ requests
    def request(self, department: str, agent_id: str, action_key: str,
                summary: str, payload: Optional[dict] = None) -> dict:
        payload = payload or {}
        requested_at = utcnow()
        approval_id = self.db.execute(
            "company.db",
            """INSERT INTO approvals
               (department, agent_id, action_key, summary, payload, status, requested_at)
               VALUES (?,?,?,?,?,'pending',?)""",
            (department, agent_id, action_key, summary,
             json.dumps(payload, ensure_ascii=False, default=str), requested_at),
        )
        record = self.get(approval_id) or {}
        text = (f"🔔 APPROVAL REQUIRED\n"
                f"#{approval_id} | {department} | {agent_id}\n"
                f"Action: {action_key}\n{summary}")
        print(text)
        if self.notifier:
            self.notifier.send(text)
        return record

    # ------------------------------------------------------------------ decisions
    def approve(self, approval_id: int, actor: str = "ENG.AWSAN") -> dict:
        record = self.get(approval_id)
        if not record:
            return {"ok": False, "error": "approval_not_found"}
        if record["status"] != "pending":
            return {"ok": False, "error": f"already_{record['status']}", "approval": record}

        action = self._actions.get(record["action_key"])
        if action is None:
            self._decide(approval_id, "approved", actor, {"ok": False, "error": "no_action_registered"})
            return {"ok": False, "error": "no_action_registered", "approval": self.get(approval_id)}

        try:
            result = action(record.get("payload") or {})
        except Exception as exc:
            result = {"ok": False, "error": str(exc)}
        self._decide(approval_id, "approved", actor, result)
        return {"ok": True, "approval": self.get(approval_id), "result": result}

    def reject(self, approval_id: int, actor: str = "ENG.AWSAN", reason: str = "") -> dict:
        record = self.get(approval_id)
        if not record:
            return {"ok": False, "error": "approval_not_found"}
        if record["status"] != "pending":
            return {"ok": False, "error": f"already_{record['status']}"}
        self._decide(approval_id, "rejected", actor, {"reason": reason})
        return {"ok": True, "approval": self.get(approval_id)}

    def _decide(self, approval_id: int, status: str, actor: str, result: dict) -> None:
        self.db.execute(
            "company.db",
            "UPDATE approvals SET status=?, decided_at=?, decided_by=?, result=? WHERE id=?",
            (status, utcnow(), actor, json.dumps(result, ensure_ascii=False, default=str), approval_id),
        )

    # ------------------------------------------------------------------ reads
    def get(self, approval_id: int) -> Optional[dict]:
        rows = self.db.query("company.db", "SELECT * FROM approvals WHERE id=?", (approval_id,))
        return self._decode(rows[0]) if rows else None

    def pending(self) -> List[dict]:
        rows = self.db.query("company.db",
                             "SELECT * FROM approvals WHERE status='pending' ORDER BY id DESC")
        return [self._decode(r) for r in rows]

    def all(self, limit: int = 50) -> List[dict]:
        rows = self.db.query("company.db",
                             "SELECT * FROM approvals ORDER BY id DESC LIMIT ?", (limit,))
        return [self._decode(r) for r in rows]

    @staticmethod
    def _decode(row: dict) -> dict:
        for field in ("payload", "result"):
            if isinstance(row.get(field), str) and row[field]:
                try:
                    row[field] = json.loads(row[field])
                except json.JSONDecodeError:
                    pass
        return row
