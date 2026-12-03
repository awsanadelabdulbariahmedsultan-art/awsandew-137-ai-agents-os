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

from typing import List, Dict, Any

class BackOfficeDepartmentAgents:
    """Back Office Department - 19 AI Agents"""
    def __init__(self, brain):
        self.brain = brain
        self.department = "Back Office (19 Agents)"

    def check_overdue_invoices(self, invoices: List[Dict[str, Any]]):
        for inv in invoices:
            if inv.get("days_overdue", 0) >= 30:
                self.brain.interrupt_loop("Invoice 30 days late", inv)

    def notify_new_hire_ready(self, candidate: Dict[str, Any]):
        self.brain.interrupt_loop("New hire ready", candidate)
