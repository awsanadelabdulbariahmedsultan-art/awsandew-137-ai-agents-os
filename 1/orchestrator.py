"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
MODULE    : Orchestrator CLI
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
Commands
    python orchestrator.py demo      # replays the exact flow shown in the video
    python orchestrator.py status    # 137 agents, departments, pending approvals
    python orchestrator.py agents    # full agent roster
    python orchestrator.py monday    # generate the Monday page now
    python orchestrator.py serve     # run the API + operations dashboard
"""

import argparse
import os
import shutil
import sys

from core.runtime import Runtime


DEMO_LEAD = {
    "name": "شركة نماء للتجزئة",
    "company": "Namaa Retail",
    "email": "growth@namaa-retail.com",
    "phone": "+967 777 000 111",
    "need": "حملة نمو متكاملة مع ربط المتجر",
    "source": "form",
    "pricing_views": 3,
    "case_studies_viewed": True,
    "budget": 6500,
}


def banner(text: str) -> None:
    print("\n" + "=" * 74)
    print(f"  {text}")
    print("=" * 74)


def run_demo(auto_approve: bool = True, target: str = "all") -> dict:
    rt = Runtime(echo=True)
    banner("SCENE 1 — A lead fills the form (Sales, 22 agents)")
    rt.bus.publish("lead.captured", DEMO_LEAD, source="website-form")

    if target == "lead":
        return finish(rt)

    banner("SCENE 2 — Deals turns the meeting into a signed contract (18 agents)")
    if auto_approve:
        approve_stage(rt, "deals.send_proposal")
    if rt.gate.pending() and not auto_approve:
        return finish(rt)
    if auto_approve:
        approve_stage(rt, "deals.send_contract")

    rt.bus.publish("contract.signed",
                   {"client": "Namaa Retail", "value": 6500, "deal_id": 1,
                    "source": "referral"}, source="pandadoc")

    banner("SCENE 3 — The win feeds Marketing, Operations and the Back Office")
    if auto_approve:
        approve_stage(rt, "marketing.publish_video_ad")
        approve_stage(rt, "marketing.launch_campaign")
        approve_stage(rt, "marketing.move_budget")

    banner("SCENE 4 — Delivery finishes and the invoice goes out (Operations)")
    project = rt.db.query("projects.db", "SELECT * FROM projects ORDER BY id DESC LIMIT 1")
    if project:
        rt.bus.publish("project.progress",
                       {"project_id": project[0]["id"], "client": project[0]["client"],
                        "progress": 100, "value": 6500}, source="asana")
    if auto_approve:
        approve_stage(rt, "operations.issue_invoice")

    rt.bus.publish("payment.received",
                   {"client": "Namaa Retail", "amount": 6500,
                    "source": "referral", "invoice_id": "in_dry"}, source="stripe")

    banner("SCENE 5 — Monday page: money in, risk, next move (Intelligence)")
    rt.bus.publish("monday.run", {}, source="scheduler")
    return finish(rt)


def approve_stage(rt: Runtime, action_key: str) -> None:
    for approval in rt.gate.pending():
        if approval["action_key"] == action_key:
            print(f"\n  ✔ owner approves #{approval['id']} — {approval['summary']}")
            result = rt.gate.approve(approval["id"])
            if not result.get("ok"):
                print(f"  ✖ approval failed: {result.get('error')}")
            return


def finish(rt: Runtime) -> dict:
    banner("RESULT")
    if rt.gate.pending():
        print("  Awaiting your approval in the dashboard:")
        for approval in rt.gate.pending():
            print(f"   #{approval['id']}  {approval['action_key']:<28} {approval['summary']}")
    print("\n" + rt.brain.monday_markdown())
    print("\nRun `python orchestrator.py serve` and open /dashboard to approve live.")
    return {"pending": len(rt.gate.pending()), "events": len(rt.bus.history(500))}


def cmd_status() -> None:
    rt = Runtime(echo=False)
    print(rt.brain.generate_system_status())
    pending = rt.gate.pending()
    if pending:
        print(f"\nPending approvals ({len(pending)}):")
        for approval in pending:
            print(f"  #{approval['id']} {approval['action_key']} — {approval['summary']}")


def cmd_agents() -> None:
    from agents import registry

    for dept, info in registry.DEPARTMENTS.items():
        print(f"\n{info['name_en']} ({info['name_ar']}) — {len(registry.by_department(dept))} agents")
        for agent in registry.by_department(dept):
            gate = "OWNER" if agent.approval == "owner" else "auto "
            print(f"  {agent.id}  {gate}  {agent.name_en:<30} | {agent.trigger}")


def cmd_monday() -> None:
    rt = Runtime(echo=False)
    print(rt.brain.publish_monday())


def cmd_serve() -> None:
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=int(os.getenv("PORT", "8000")), reload=False)


def main() -> None:
    parser = argparse.ArgumentParser(description="AWSAN DEW 137 AI Agents OS")
    parser.add_argument("command", nargs="?", default="status",
                        choices=["demo", "status", "agents", "monday", "serve"])
    parser.add_argument("--manual", action="store_true",
                        help="stop at every approval gate instead of auto-approving")
    parser.add_argument("--target", default="all", choices=["all", "lead"])
    parser.add_argument("--fresh", action="store_true", help="wipe demo databases first")
    args = parser.parse_args()

    if args.fresh and os.path.isdir("databases"):
        shutil.rmtree("databases")
        print("databases wiped")

    if args.command == "demo":
        run_demo(auto_approve=not args.manual, target=args.target)
    elif args.command == "status":
        cmd_status()
    elif args.command == "agents":
        cmd_agents()
    elif args.command == "monday":
        cmd_monday()
    elif args.command == "serve":
        cmd_serve()


if __name__ == "__main__":
    sys.exit(main())
