"""The 137 number must be true in code, not only in the README."""

from agents import registry

EXPECTED = {"sales": 22, "deals": 18, "marketing": 22, "operations": 20,
            "intelligence": 16, "customer": 20, "back_office": 19}


def test_total_is_137():
    assert len(registry.all_agents()) == 137


def test_department_distribution():
    stats = registry.stats()
    assert stats["departments"] == EXPECTED
    assert sum(EXPECTED.values()) == 137


def test_ids_are_unique_and_ordered():
    ids = [agent.id for agent in registry.all_agents()]
    assert len(ids) == len(set(ids))
    assert ids[0] == "SAL-01"
    assert "BKO-19" in ids


def test_every_agent_is_complete():
    for agent in registry.all_agents():
        assert agent.name_en and agent.name_ar and agent.duty and agent.kpi
        assert agent.trigger, agent.id
        assert agent.approval in ("auto", "owner", "none")


def test_owner_gates_exist_for_money_and_outbound():
    gated = {a.id for a in registry.all_agents() if a.approval == "owner"}
    assert "DEA-07" in gated   # proposal
    assert "MKT-07" in gated   # video ad publish
    assert "OPS-16" in gated   # invoice
    assert len(gated) == registry.stats()["owner_approval_required"]


def test_triggers_are_events_or_cron():
    for agent in registry.all_agents():
        assert agent.trigger.startswith("cron:") or "." in agent.trigger, agent.id
