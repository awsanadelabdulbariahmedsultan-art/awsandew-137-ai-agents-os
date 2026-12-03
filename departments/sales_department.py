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

from typing import Dict, Any, List

class SalesDepartmentAgents:
    """Sales Department - 22 AI Agents"""
    def __init__(self, brain):
        self.brain = brain
        self.department = "Sales (22 Agents)"

    def buyer_intent_scout(self, visitor_data: Dict[str, Any]) -> Dict[str, Any]:
        score = visitor_data.get("pricing_views", 0) * 30 + (4 if visitor_data.get("case_studies_viewed") else 0)
        status = "HOT" if score >= 80 else "WARM" if score >= 50 else "COLD"
        return {"company": visitor_data.get("company"), "intent_score": min(score, 100), "status": status}

    def sixty_second_caller(self, lead_form: Dict[str, Any]) -> Dict[str, Any]:
        payload = {
            "lead_name": lead_form.get("name"),
            "company": lead_form.get("company"),
            "need": lead_form.get("need"),
            "callback_target": "< 60 seconds (ElevenLabs)",
            "booking": "Cal.com 30-min Discovery -> HubSpot"
        }
        self.brain.request_human_approval(self.department, "60-Second Caller & Meeting Booker", payload)
        return payload

    def follow_up_engine(self, lead_name: str, company: str) -> List[Dict[str, Any]]:
        return [
            {"day": 2, "channel": "Email", "content": f"Hi {lead_name}, here are 3 campaigns we launched recently."},
            {"day": 5, "channel": "WhatsApp", "content": f"Quick one {lead_name}: still planning the new campaign for {company}?"},
            {"day": 10, "channel": "Email", "content": "We have one onboarding slot left this month for you."}
        ]
