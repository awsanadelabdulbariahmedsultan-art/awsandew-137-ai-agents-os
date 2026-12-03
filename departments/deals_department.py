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

from typing import Dict, Any

class DealsDepartmentAgents:
    """Deals Department - 18 AI Agents"""
    def __init__(self, brain):
        self.brain = brain
        self.department = "Deals (18 Agents)"

    def meeting_prep_and_coach(self, company: str) -> Dict[str, Any]:
        return {"company": company, "brief": "LinkedIn + HubSpot dossier ready", "coach": "Live objection handling active"}

    def evaluate_proposal(self, lead_info: Dict[str, Any], requested_discount: float = 0.0, unusual_clause: bool = False) -> Dict[str, Any]:
        if requested_discount > 10.0:
            self.brain.interrupt_loop("Buyer asks for a discount (>10%)", {"lead": lead_info, "requested_discount": requested_discount})
            return {"status": "INTERRUPTED_OWNER_APPROVAL_REQUIRED"}
        if unusual_clause:
            self.brain.interrupt_loop("Unusual contract clause", {"lead": lead_info})
            return {"status": "INTERRUPTED_LEGAL_REVIEW_REQUIRED"}

        payload = {"client": lead_info.get("company"), "tool": "PandaDoc + Stripe Deposit", "discount": requested_discount}
        self.brain.request_human_approval(self.department, "Proposal Writer & Contract", payload)
        return payload
