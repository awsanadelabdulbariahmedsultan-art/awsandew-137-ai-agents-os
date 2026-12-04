"""End-to-end: the exact flow the video promises, with the gate enforced."""

import os

os.environ.setdefault("DRY_RUN", "1")

from core.runtime import Runtime  # noqa: E402

LEAD = {
    "name": "Namaa Retail", "company": "Namaa Retail",
    "email": "growth@namaa-retail.com", "phone": "+967777000111",
    "need": "growth campaign", "source": "form",
    "pricing_views": 3, "case_studies_viewed": True, "budget": 6500,
}


def runtime(tmp_path) -> Runtime:
    return Runtime(echo=False, db_dir=str(tmp_path / "db"))


def event_names(rt: Runtime):
    return [row["name"] for row in rt.bus.history(500)]


def test_lead_to_meeting_in_under_60_seconds(tmp_path):
    rt = runtime(tmp_path)
    rt.bus.publish("lead.captured", LEAD, source="test")
    names = event_names(rt)
    assert "lead.scored" in names
    assert "call.completed" in names
    assert "meeting.booked" in names
    assert rt.get_lead(1)["status"] == "BOOKED"


def test_gate_blocks_the_proposal_until_approved(tmp_path):
    rt = runtime(tmp_path)
    rt.bus.publish("lead.captured", LEAD, source="test")
    pending = rt.gate.pending()
    assert len(pending) == 1
    assert pending[0]["action_key"] == "deals.send_proposal"
    assert "proposal.sent" not in event_names(rt)

    assert rt.gate.approve(pending[0]["id"])["ok"] is True
    assert "proposal.sent" in event_names(rt)


def test_rejected_action_never_executes(tmp_path):
    rt = runtime(tmp_path)
    rt.bus.publish("lead.captured", LEAD, source="test")
    pending = rt.gate.pending()[0]
    assert rt.gate.reject(pending["id"])["ok"] is True
    assert "proposal.sent" not in event_names(rt)
    assert rt.gate.pending() == []


def test_full_deal_to_invoice_chain(tmp_path):
    rt = runtime(tmp_path)
    rt.bus.publish("lead.captured", LEAD, source="test")

    for action in ("deals.send_proposal", "deals.send_contract"):
        approval = next(a for a in rt.gate.pending() if a["action_key"] == action)
        assert rt.gate.approve(approval["id"])["ok"]

    rt.bus.publish("contract.signed", {"client": "Namaa Retail", "value": 6500,
                                       "source": "referral"}, source="test")

    project = rt.db.query("projects.db", "SELECT * FROM projects")[0]
    assert project["client"] == "Namaa Retail"
    assert project["source"] == "referral"

    for action in ("marketing.publish_video_ad", "marketing.launch_campaign",
                   "marketing.move_budget"):
        approval = next(a for a in rt.gate.pending() if a["action_key"] == action)
        assert rt.gate.approve(approval["id"])["ok"]

    rt.bus.publish("project.progress", {"project_id": project["id"], "progress": 100,
                                        "client": "Namaa Retail"}, source="test")
    invoice = next(a for a in rt.gate.pending() if a["action_key"] == "operations.issue_invoice")
    assert rt.gate.approve(invoice["id"])["ok"]

    transactions = rt.db.query("money.db", "SELECT * FROM transactions")
    assert len(transactions) == 1
    assert transactions[0]["amount"] == 6500
    assert transactions[0]["invoice_status"] == "issued"

    payload = rt.brain.monday_payload()
    assert payload["total_revenue_usd"] == 6500
    assert payload["revenue_by_source"][0]["source"] == "referral"
    assert rt.gate.pending() == []


def test_bad_review_interrupts_the_loop(tmp_path):
    rt = runtime(tmp_path)
    rt.bus.publish("review.received", {"client": "Namaa Retail", "rating": 1}, source="test")
    assert any("save_offer" in a["action_key"] for a in rt.gate.pending())


def test_monday_page_writes_a_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    rt = runtime(tmp_path)
    text = rt.brain.publish_monday()
    assert "Where the money came from" in text
    assert (tmp_path / "reports").exists()
