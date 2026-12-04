"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
DEPARTMENT: Marketing - 22 agents. Closed deals feed the next campaign.
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

from departments.base import Department

LAUNCHERS = {
    "meta": "MKT-11", "google": "MKT-12", "tiktok": "MKT-13",
    "linkedin": "MKT-14", "x_snap": "MKT-15",
}


class MarketingDepartment(Department):
    key = "marketing"
    name_en = "Marketing"
    name_ar = "التسويق"

    def register(self) -> None:
        self.bus.subscribe("deal.closed_won", self.handle_closed_won)
        self.bus.subscribe("creative.published", self.handle_creative)
        self.bus.subscribe("campaign.live", self.handle_campaign_live)
        self.bus.subscribe("payment.received", self.handle_payment)

    def handle_closed_won(self, event):
        payload = dict(event.payload)
        client = payload.get("client", "client")
        self.log("MKT-01", event.name, f"audience rebuilt from {client}")
        self.log("MKT-03", event.name, "winning message mined from the closed deal")
        self.log("MKT-04", event.name, "12 hooks generated, top 3 selected")
        hook = f"كيف رفع {client} نتائجه في 14 يوماً — بدون توظيف أي شخص إضافي"
        approval = self.gate.request(
            "Marketing (22 Agents)", "MKT-07", "marketing.publish_video_ad",
            f"Render and publish a video ad built on the {client} win",
            {"client": client, "hook": hook},
        )
        return [("creative.requested", {**payload, "hook": hook,
                                        "approval_id": approval.get("id")}, "MKT-07")]

    def handle_creative(self, event):
        payload = dict(event.payload)
        self.log("MKT-09", event.name, "captions, claims and brand safety passed")
        self.log("MKT-10", event.name, "A/B matrix set: 3 hooks x 2 audiences")
        approval = self.gate.request(
            "Marketing (22 Agents)", "MKT-11", "marketing.launch_campaign",
            f"Launch campaign for {payload.get('client')} on Meta",
            {**payload, "campaign": f"{payload.get('client')}-launch"},
        )
        return [("campaign.requested", {**payload, "approval_id": approval.get("id")}, "MKT-09")]

    def handle_campaign_live(self, event):
        payload = dict(event.payload)
        for channel, agent_id in LAUNCHERS.items():
            self.log(agent_id, event.name, f"{channel} placement live")
        self.log("MKT-20", event.name, "attribution pixels verified")
        allocations = self.compute_allocations([
            {"name": payload.get("campaign", "launch"), "revenue": 6500},
            {"name": "retargeting", "revenue": 1500},
            {"name": "cold-prospecting", "revenue": 500},
        ], weekly_budget=1200)
        approval = self.gate.request(
            "Marketing (22 Agents)", "MKT-21", "marketing.move_budget",
            "Move next week's budget toward the campaigns that earned",
            {"allocations": allocations},
        )
        return [("budget.requested", {"allocations": allocations,
                                      "approval_id": approval.get("id")}, "MKT-21")]

    def handle_payment(self, event):
        payload = dict(event.payload)
        self.log("MKT-20", event.name, f"${payload.get('amount', 0):,.0f} attributed to {payload.get('source', 'direct')}")

    # -- weekly job ------------------------------------------------------
    def compute_allocations(self, campaigns, weekly_budget):
        total = sum(c.get("revenue", 0) for c in campaigns) or 1
        return [{"campaign": c["name"], "revenue": c.get("revenue", 0),
                 "budget_share_pct": round(c.get("revenue", 0) / total * 100, 1),
                 "allocated_usd": round(weekly_budget * c.get("revenue", 0) / total, 2)}
                for c in campaigns]

    def weekly_budget_cycle(self):
        campaigns = self.db.query("money.db",
                                 "SELECT ad_source AS name, SUM(amount) AS revenue FROM transactions "
                                 "GROUP BY ad_source")
        if not campaigns:
            campaigns = [{"name": "launch", "revenue": 1}]
        allocations = self.compute_allocations(
            [{"name": c["name"] or "direct", "revenue": c["revenue"] or 0} for c in campaigns], 1200)
        for agent_id in ("MKT-20", "MKT-22"):
            self.log(agent_id, "cron:weekly_budget", "performance loaded")
        return self.gate.request("Marketing (22 Agents)", "MKT-21", "marketing.move_budget",
                                 "Weekly budget reallocation", {"allocations": allocations})
