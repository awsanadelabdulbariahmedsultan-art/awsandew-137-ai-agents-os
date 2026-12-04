"""
================================================================================
MODULE    : Event bus (publish / subscribe with persistence)
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
Every department reacts to events, never to another department directly. This is
what makes "when Sales closes a deal, Operations already knows" true in code.
"""

import json
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional

from core.db import Database, utcnow

Handler = Callable[["Event"], Optional[list]]


@dataclass
class Event:
    name: str
    payload: dict = field(default_factory=dict)
    source: str = "system"
    id: int = 0
    created_at: str = ""

    def to_dict(self) -> dict:
        return {"id": self.id, "name": self.name, "payload": self.payload,
                "source": self.source, "created_at": self.created_at}


class EventBus:
    MAX_DEPTH = 8

    def __init__(self, db: Database, echo: bool = True):
        self.db = db
        self.echo = echo
        self._subs: Dict[str, List[Handler]] = {}
        self.trace: List[Event] = []
        self._depth = 0

    def subscribe(self, pattern: str, handler: Handler) -> None:
        self._subs.setdefault(pattern, []).append(handler)

    def _matches(self, pattern: str, name: str) -> bool:
        if pattern == "*":
            return True
        if pattern.endswith(".*"):
            return name.startswith(pattern[:-1]) or name.split(".")[0] == pattern[:-2]
        return pattern == name

    def publish(self, name: str, payload: Optional[dict] = None, source: str = "system") -> Event:
        payload = payload or {}
        created = utcnow()
        event_id = self.db.execute(
            "company.db",
            "INSERT INTO events (name, payload, source, created_at) VALUES (?,?,?,?)",
            (name, json.dumps(payload, ensure_ascii=False, default=str), source, created),
        )
        event = Event(name=name, payload=payload, source=source, id=event_id, created_at=created)
        self.trace.append(event)
        if self.echo:
            print(f"[{created[11:19]}] EVENT {name:<26} <- {source}")
        self._depth += 1
        try:
            self._dispatch(event)
        finally:
            self._depth -= 1
        return event

    def _dispatch(self, event: Event) -> None:
        if self._depth > self.MAX_DEPTH:
            print(f"[bus] depth guard reached on {event.name}")
            return
        for pattern, handlers in list(self._subs.items()):
            if not self._matches(pattern, event.name):
                continue
            for handler in handlers:
                try:
                    produced = handler(event)
                except Exception as exc:  # one broken agent must not stop the company
                    print(f"[bus] handler error on {event.name}: {exc}")
                    produced = None
                for child in produced or []:
                    self.publish(child[0], child[1] if len(child) > 1 else {},
                                 source=child[2] if len(child) > 2 else "agent")

    def history(self, limit: int = 100) -> List[dict]:
        rows = self.db.query("company.db",
                             "SELECT * FROM events ORDER BY id DESC LIMIT ?", (limit,))
        for row in rows:
            try:
                row["payload"] = json.loads(row.get("payload") or "{}")
            except json.JSONDecodeError:
                row["payload"] = {}
        return rows
