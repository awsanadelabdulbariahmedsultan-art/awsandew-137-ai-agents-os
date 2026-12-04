"""
================================================================================
MODULE    : Shared department behaviour
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

from typing import Callable, List

from agents import registry


class Department:
    key = ""
    name_en = ""
    name_ar = ""

    def __init__(self, runtime):
        self.rt = runtime
        self.bus = runtime.bus
        self.gate = runtime.gate
        self.db = runtime.db
        self.brain = runtime.brain

    # -- helpers ---------------------------------------------------------
    def agents(self):
        return registry.by_department(self.key)

    def log(self, agent_id: str, event_name: str, detail: str = "", status: str = "ok") -> None:
        self.rt.log(agent_id, event_name, status, detail)

    def on(self, *event_names: str) -> Callable:
        def decorator(fn):
            for name in event_names:
                self.bus.subscribe(name, fn)
            return fn
        return decorator

    @property
    def headcount(self) -> int:
        return len(self.agents())

    def register(self) -> None:  # pragma: no cover - overridden
        raise NotImplementedError
