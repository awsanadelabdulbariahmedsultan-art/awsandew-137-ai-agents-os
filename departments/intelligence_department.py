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

from typing import List, Dict

class IntelligenceDepartmentAgents:
    """Intelligence Department - 16 AI Agents"""
    def __init__(self, brain):
        self.brain = brain
        self.department = "Intelligence (16 Agents)"

    def generate_monday_notion_page(self, revenue_data: List[Dict], risks: List[str], next_actions: List[str]) -> str:
        total = sum(r["amount"] for r in revenue_data)
        rev_str = "\n".join([f"  * {r['source']}: ${r['amount']:,.2f}" for r in revenue_data])
        risk_str = "\n".join([f"  * {rk}" for rk in risks])
        act_str = "\n".join([f"  [ ] {ac}" for ac in next_actions])
        return f"""
        === NOTION: MONDAY PAGE (7:00 AM) ===
        Entity: AWSAN DEW FOR MARKETING SERVICES
        Weekly Revenue: ${total:,.2f} | Items At Risk: {len(risks)}

        1. Where the money came from:
{rev_str}

        2. What's at risk:
{risk_str}

        3. What to do next (Awaiting ENG.AWSAN Approval):
{act_str}
        =======================================
        """
