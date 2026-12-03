"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
ENTITY    : AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN
COUNTRY   : YEMEN
ID NUMBER : 01010305468
PHONE     : 00967776633003 - 00967777852433
EMAIL     : AWSAN@AIDB.LOL
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

class SignalServer:
    """Monitors live external signals: site visits, hiring, and Stripe payments"""
    def __init__(self, brain):
        self.brain = brain
        self.streams = ["visits", "hiring", "payments"]

class RenderServer:
    """Handles asynchronous media generation: Higgsfield videos, ElevenLabs voice, and ad creatives"""
    def __init__(self, brain):
        self.brain = brain
        self.queues = ["videos", "voice", "ads"]

class AgentServer:
    """Executes n8n/Python workflows, replies, calls, and execution traces"""
    def __init__(self, brain):
        self.brain = brain
        self.workers = ["replies", "leads", "calls", "workflows", "traces"]
