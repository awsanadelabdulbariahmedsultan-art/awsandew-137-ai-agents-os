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

from brain_core import CompanyBrain
from departments.sales_department import SalesDepartmentAgents
from departments.deals_department import DealsDepartmentAgents
from departments.marketing_department import MarketingDepartmentAgents
from departments.operations_department import OperationsDepartmentAgents
from departments.intelligence_department import IntelligenceDepartmentAgents
from departments.customer_department import CustomerDepartmentAgents
from departments.back_office_department import BackOfficeDepartmentAgents
from servers.background_servers import SignalServer, RenderServer, AgentServer

def run_agency_os():
    brain = CompanyBrain()
    print(brain.generate_system_status())

    sales = SalesDepartmentAgents(brain)
    deals = DealsDepartmentAgents(brain)
    marketing = MarketingDepartmentAgents(brain)
    operations = OperationsDepartmentAgents(brain)
    intelligence = IntelligenceDepartmentAgents(brain)
    customer = CustomerDepartmentAgents(brain)
    back_office = BackOfficeDepartmentAgents(brain)

    signal_srv = SignalServer(brain)
    render_srv = RenderServer(brain)
    agent_srv = AgentServer(brain)

    # 1. Sales Intent & 60-Second Callback
    lead = sales.buyer_intent_scout({"company": "Al-Noor Medical Group", "pricing_views": 3, "case_studies_viewed": True})
    sales.sixty_second_caller({"name": "Dr. Tariq", "company": "Al-Noor Medical Group", "need": "Full Marketing Funnel"})

    # 2. Deals Discount Guardrail (>10% interrupts loop)
    deals.evaluate_proposal(lead, requested_discount=15.0)

    # 3. Marketing Revenue-Based Budget Mover
    marketing.budget_mover_revenue_based(
        weekly_budget=2000.0,
        campaigns=[
            {"name": "Live in 14 days - Video", "revenue": 9400},
            {"name": "Book online - Video", "revenue": 4200},
            {"name": "Lowest price - Search", "revenue": 0},
        ]
    )

    # 4. Operations Project Kickoff & Invoice Trigger
    operations.project_setup_on_sign({"client_name": "Al-Noor Medical Group", "service_type": "Growth System", "status": "SIGNED"})
    operations.invoice_trigger_on_launch("Al-Noor Medical Group", 6500.0, progress=100)

    # 5. Customer & Back Office Loop Interruptions
    customer.process_feedback({"client": "Brightline", "rating": 2, "comment": "Delay in ad report"})
    back_office.check_overdue_invoices([{"client": "Oakridge", "days_overdue": 32, "amount": 4500}])

    # 6. Monday Executive Notion Page
    report = intelligence.generate_monday_notion_page(
        revenue_data=[
            {"source": "Video ads - Live in 14 days", "amount": 9400},
            {"source": "Referrals from clients", "amount": 6200},
            {"source": "Google search", "amount": 2400},
        ],
        risks=["Oakridge Law - quiet for 9 days", "Build for Brightline - 1 day late"],
        next_actions=["Approve 2 proposals", "Put more budget on the 14-day ad"]
    )
    print(report)

if __name__ == "__main__":
    run_agency_os()
