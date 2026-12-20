"""Tests for the EA-TRL instrument, intake form and deterministic scoring engine."""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_maturity_instrument as builder  # noqa: E402
import ea_trl_scoring as eng  # noqa: E402

INSTRUMENT = eng.load_instrument()
OVERLAY = eng.load_overlay()
FIXTURE = json.loads((ROOT / "tests/fixtures/ea_trl_synthetic_responses.json").read_text(encoding="utf-8"))
SEED = ROOT / "maturity/seed/finance_agent_task_inventory.csv"


def _all(score, evidence=True):
    return {i["item_id"]: {"score": score, "evidence": ["sha256:x"] if evidence else []}
            for i in INSTRUMENT["items"]}


# ---------------------------------------------------------------- instrument and intake

def test_instrument_in_sync_with_improvement_plan():
    assert builder.main(["--check"]) == 0


def test_instrument_has_114_items_in_12_weighted_dimensions():
    assert len(INSTRUMENT["items"]) == 114
    assert len(INSTRUMENT["dimensions"]) == 12
    assert abs(sum(d["weight"] for d in INSTRUMENT["dimensions"]) - 1.0) < 1e-9
    expected = {"STR": 9, "GRC": 12, "DAT": 10, "PLT": 10, "MAL": 10, "APR": 13,
                "SEC": 9, "ETH": 8, "TAL": 8, "VAL": 8, "OBS": 9, "ECO": 8}
    assert {d["code"]: d["item_count"] for d in INSTRUMENT["dimensions"]} == expected
    assert next(d for d in INSTRUMENT["dimensions"] if d["code"] == "APR")["weight"] == 0.14


def test_every_cap_rule_points_at_a_gate_item():
    items = {i["item_id"]: i for i in INSTRUMENT["items"]}
    for rule in INSTRUMENT["cap_rules"]:
        for iid in rule["item_ids"]:
            assert items[iid]["item_type"] == "G", iid


def test_intake_form_covers_all_114_items_within_role_limits():
    form = json.loads((ROOT / "maturity/intake/intake_form_v1.json").read_text(encoding="utf-8"))
    assert len(form["fields"]) == 122
    captured = {c["item_id"] for c in form["capture_matrix"]}
    assert captured == {i["item_id"] for i in INSTRUMENT["items"]}
    field_ids = {f["field_id"] for f in form["fields"]}
    for c in form["capture_matrix"]:
        for ref in c["captured_by"]:
            assert ref in field_ids or ref.startswith("AUT-"), ref
    per_owner = {}
    for f in form["fields"]:
        per_owner[f["owner"]] = per_owner.get(f["owner"], 0) + 1
    assert max(per_owner.values()) <= 18
    for s in form["sections"]:
        assert s["declared_fields"] == sum(1 for f in form["fields"] if f["section"] == s["section"])


# ---------------------------------------------------------------- scoring

def test_worked_example_composite_is_62_9_and_band_6():
    dims = {"STR": 62, "GRC": 58, "DAT": 66, "PLT": 71, "MAL": 64, "APR": 72,
            "SEC": 55, "ETH": 60, "TAL": 52, "VAL": 61, "OBS": 68, "ECO": 48}
    s = eng.composite(INSTRUMENT, dims)
    # The original plan printed 62.4; corrected to 62.9 on 2026-12-21 (review finding RF-03).
    assert abs(s - 62.9) < 1e-9
    assert eng.band_level(INSTRUMENT, s) == 6


def test_perfect_estate_reaches_level_10():
    r = eng.score_cycle(INSTRUMENT, {"cycle_id": "c", "kappa": 0.8, "responses": _all(4)})
    assert r["final_level"] == 10 and r["composite"] == 100 and r["confidence"] == 1.0
    assert r["caps_applied"] == []


def test_failed_supply_chain_gate_holds_level_like_worked_example():
    r = eng.score_cycle(INSTRUMENT, FIXTURE)
    # All items r=3 (band 7, composite 75) but SEC-06 (L6 gate) at r=2:
    # criteria level stops at 5, cap at 6 -> final 5.
    assert r["band_level"] == 7
    assert r["criteria_level"] == 5
    assert r["cap_level"] == 6
    assert r["final_level"] == 5
    assert "SEC-06" in r["criteria_blocking"]


def test_gate_item_without_evidence_fails_and_caps():
    resp = _all(4)
    resp["GRC-01"]["evidence"] = []
    r = eng.score_cycle(INSTRUMENT, {"responses": resp})
    # GRC-01 is an L2 gate: the cap is 2, and the criteria level stops at 1, so final is 1.
    assert r["cap_level"] == 2 and r["criteria_level"] == 1 and r["final_level"] == 1


def test_not_applicable_items_are_excluded_and_renormalised():
    resp = _all(4)
    resp["ECO-08"] = {"score": None, "reason_code": "NA"}
    dims = eng.dimension_scores(INSTRUMENT, resp)
    assert dims["ECO"] == 100.0
    resp["ECO-08"] = {"score": None, "reason_code": "NC"}
    assert eng.dimension_scores(INSTRUMENT, resp)["ECO"] < 100.0


def test_non_response_scores_zero():
    r = eng.score_cycle(INSTRUMENT, {"responses": {}})
    assert r["composite"] == 0 and r["final_level"] == 1


def test_unknown_item_and_bad_score_are_rejected():
    for bad in ({"XYZ-01": {"score": 3}}, {"STR-01": {"score": 7}}):
        try:
            eng.score_cycle(INSTRUMENT, {"responses": bad})
        except ValueError:
            continue
        raise AssertionError(f"accepted invalid input {bad}")


# ---------------------------------------------------------------- AI-pair covenant

def test_autonomy_ceiling_band_edges_take_stricter_level():
    cases = {0.0: "A4", 1.49: "A4", 1.5: "A3", 2.49: "A3", 2.5: "A2", 3.19: "A2",
             3.2: "A1", 3.7: "A1", 3.71: "A0", 4.0: "A0"}
    for r, expected in cases.items():
        assert eng.autonomy_ceiling(r) == expected, (r, expected)


def test_seed_inventory_is_within_ceiling_and_finance_policy():
    rows = eng.load_tasks(SEED)
    agents = {r["agent_id"] for r in rows}
    assert {f"A{n:02d}" for n in range(1, 54)} <= agents
    for row in rows:
        c = eng.check_task(INSTRUMENT, OVERLAY, row)
        assert not c.above_ceiling and not c.above_finance_policy, c
        if row["action_class"] == "execute":
            assert row["autonomy_level"] == "A1"


def test_seed_inventory_without_named_owners_caps_at_level_2():
    rows = eng.load_tasks(SEED)
    r = eng.score_cycle(INSTRUMENT, {"responses": _all(4), "kappa": 0.8}, rows, OVERLAY)
    assert r["pair_coverage"] == 0.0
    assert r["final_level"] == 2
    assert sum(f["type"] == "ORPHAN_AUTOMATION" for f in r["findings"]) == len(rows)


def test_named_owners_restore_full_pair_coverage():
    rows = eng.load_tasks(SEED)
    for i, row in enumerate(rows):
        row["human_owner"] = f"person-{i:03d}"
    r = eng.score_cycle(INSTRUMENT, {"responses": _all(4), "kappa": 0.8}, rows, OVERLAY)
    assert r["pair_coverage"] == 1.0 and r["final_level"] == 10


def test_partial_coverage_caps_at_level_3():
    rows = eng.load_tasks(SEED)
    for i, row in enumerate(rows):
        row["human_owner"] = f"person-{i:03d}"
    # every task has an owner except one added orphan -> about 98% coverage
    orphan = dict(copy.deepcopy(rows[0]), task_id="T-ORPHAN", human_owner="")
    r = eng.score_cycle(INSTRUMENT, {"responses": _all(4)}, rows + [orphan], OVERLAY)
    assert 0.95 <= r["pair_coverage"] < 1.0
    assert r["final_level"] == 3


def test_execute_task_above_a1_is_a_finance_policy_violation():
    row = next(r for r in eng.load_tasks(SEED) if r["action_class"] == "execute")
    row = dict(row, autonomy_level="A2", human_owner="person-1")
    c = eng.check_task(INSTRUMENT, OVERLAY, row)
    assert c.above_finance_policy


def test_above_ceiling_assignment_caps_at_level_4():
    rows = eng.load_tasks(SEED)
    for i, row in enumerate(rows):
        row["human_owner"] = f"person-{i:03d}"
    t18 = next(r for r in rows if r["task_id"] == "T-A18")  # ceiling A1
    t18["autonomy_level"] = "A2"
    r = eng.score_cycle(INSTRUMENT, {"responses": _all(4)}, rows, OVERLAY)
    assert r["final_level"] == 4
    assert any(f["type"] == "ABOVE_AUTONOMY_CEILING" for f in r["findings"])


def test_owner_directory_assigns_exactly_one_identified_person():
    rows = eng.load_tasks(SEED)
    owners = eng.load_owners(ROOT / "maturity/seed/owner_onboarding_sheet.csv")
    assert {r for o in owners for r in o["pair_owner_role"].split("; ")} == {r["pair_owner_role"] for r in rows}
    assert all(r["human_owner"] == "" for r in eng.resolve_owners(rows, owners))
    for i, o in enumerate(owners):
        o["name"] = "Test Person"  # a name alone is not enough
    assert all(r["human_owner"] == "" for r in eng.resolve_owners(rows, owners))
    for i, o in enumerate(owners):
        o["email"] = f"owner{i}@example.invalid"
    resolved = eng.resolve_owners(rows, owners)
    assert all(r["human_owner"] for r in resolved)
    unknown = eng.resolve_owners([dict(rows[0], human_owner="someone-else")], owners)
    assert unknown[0]["human_owner"] == ""
    try:
        eng.resolve_owners(rows, owners + [owners[0]])
    except ValueError:
        return
    raise AssertionError("two owners for one role were accepted")


def test_reassessment_needs_human_request_and_cfo_decision():
    rows = eng.load_tasks(SEED)
    for i, row in enumerate(rows):
        row["human_owner"] = f"person-{i:03d}"
    next(r for r in rows if r["task_id"] == "T-A18")["autonomy_level"] = "A2"  # ceiling is A1

    def level(**over):
        case = {"case_id": "RC-1", "task_id": "T-A18", "action_class": "prepare", "requested_by": "person-017",
                "decided_by_role": "CFO", "decided_by": "person-001", "decided_at": "2026-12-21", "decision": "rescore",
                "rationale": "Filing is now reversible", "regulatory_tier": "3", "irreversibility": "2",
                "data_sensitivity": "4", "blast_radius": "2", "novelty": "1", **over}
        return eng.score_cycle(INSTRUMENT, {"responses": _all(4)}, eng.apply_reassessments(rows, [case]), OVERLAY)["final_level"]

    assert level() == 10
    assert level(decision="uphold_cap") == 4
    assert level(decision="") == 4  # still pending: the cap stays
    assert level(irreversibility="4", regulatory_tier="4") == 4  # rescored, still above its ceiling
    for bad in ({"requested_by": "A18"}, {"requested_by": ""}, {"decided_by_role": "A18"}, {"decided_by": "person-017"},
                {"rationale": ""}, {"novelty": "9"}, {"task_id": "T-A02", "decided_by_role": "A02"}):
        try:
            level(**bad)
        except ValueError:
            continue
        raise AssertionError(f"accepted {bad}")


def test_precedents_are_decided_cases_of_the_same_kind():
    cases = [{"case_id": "1", "action_class": "prepare", "decision": "rescore", "decided_at": "2026-01-01"},
             {"case_id": "2", "action_class": "prepare", "decision": "uphold_cap", "decided_at": "2026-02-01"},
             {"case_id": "3", "action_class": "prepare", "decision": "", "decided_at": ""},
             {"case_id": "4", "action_class": "execute", "decision": "rescore", "decided_at": "2026-03-01"}]
    assert eng.precedents(cases, "prepare") == ["2", "1"]
