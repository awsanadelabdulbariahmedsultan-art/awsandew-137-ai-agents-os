"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
MODULE    : Background servers (signal intake, media rendering, agent execution)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
These are the three intake lanes of the company. Each one only translates an
external signal into an internal event; the departments do the actual work.
"""


class SignalServer:
    """Monitors live external signals: site visits, hiring, payments."""

    def __init__(self, bus):
        self.bus = bus
        self.streams = ["visits", "hiring", "payments"]

    def lead(self, payload: dict) -> dict:
        return self.bus.publish("lead.captured", payload, source="signal-server").to_dict()

    def payment(self, payload: dict) -> dict:
        return self.bus.publish("payment.received", payload, source="signal-server").to_dict()

    def session(self, payload: dict) -> dict:
        return self.bus.publish("session.ping", payload, source="signal-server").to_dict()


class RenderServer:
    """Handles asynchronous media generation: video ads, voice, creatives."""

    def __init__(self, bus):
        self.bus = bus
        self.queues = ["videos", "voice", "ads"]

    def enqueue(self, queue: str, payload: dict) -> dict:
        if queue not in self.queues:
            raise ValueError(f"unknown render queue: {queue}")
        return {"queue": queue, "status": "queued", "payload": payload}


class AgentServer:
    """Executes n8n/Python workflows, replies, calls and execution traces."""

    def __init__(self, bus):
        self.bus = bus
        self.workers = ["replies", "leads", "calls", "workflows", "traces"]

    def trace(self, payload: dict) -> dict:
        return {"worker": "traces", "events": len(self.bus.history(limit=1)), "payload": payload}
