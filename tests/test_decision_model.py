"""Tests for the Rational Decision Model toolkit (SCOPE-AFIP-KBVS-001 §9-§12)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import decision_model as dm  # noqa: E402

KBVS = json.loads((ROOT / "maturity/examples/kbvs_architecture_decision.json").read_text(encoding="utf-8"))


def _as_documented():
    return [dict(c, direction="cost") if c["id"] == "cost" else c for c in KBVS["criteria"]]


def test_reproduces_original_kbvs_utilities():
    u = dm.utilities(_as_documented(), KBVS["alternatives"])
    assert round(u["A1_buy"], 3) == 0.670
    assert round(u["A2_build_3d"], 3) == 0.700
    assert round(u["A3_hybrid_oss"], 3) == 0.481
    assert round(u["A4_extend_wiki"], 3) == 0.350


def test_documented_convention_makes_a2_infeasible_winner_and_budget_binding():
    u = dm.utilities(_as_documented(), KBVS["alternatives"])
    sel = dm.select_portfolio(KBVS["alternatives"], u, KBVS["constraints"], single_choice=True)
    assert sel["selected"] == ["A1_buy"]
    assert round(dm.regret(u, "A1_buy"), 3) == 0.030
    assert round(dm.shadow_price(KBVS["alternatives"], u, KBVS["constraints"], 100_000, True), 3) == 0.030


def test_corrected_direction_still_selects_a1_on_merit():
    out = dm.evaluate(KBVS)
    assert out["selection"]["selected"] == ["A1_buy"]
    u = out["utilities"]
    assert max(u, key=u.get) == "A1_buy"  # best even without the budget constraint
    assert "A2_build_3d" not in out["feasible_singletons"]
    assert out["shadow_price_per_100k"] == 0.0


def test_degenerate_criterion_carries_no_information():
    assert dm.normalise({"a": 5, "b": 5}, "benefit") == {"a": 1.0, "b": 1.0}
    assert dm.normalise({"a": 1, "b": 3}, "cost") == {"a": 1.0, "b": 0.0}


def test_weights_must_sum_to_one():
    try:
        dm.utilities([{"id": "x", "weight": 0.5, "direction": "benefit"}], [{"id": "a", "scores": {"x": 1}}])
    except ValueError:
        return
    raise AssertionError("weights not summing to 1 were accepted")


def test_ahp_consistency_ratio():
    w, cr = dm.ahp_weights([[1, 3, 5], [1 / 3, 1, 3], [1 / 5, 1 / 3, 1]])
    assert abs(sum(w) - 1) < 1e-6 and w[0] > w[1] > w[2] and cr < 0.10
    _, bad = dm.ahp_weights([[1, 9, 1 / 9], [1 / 9, 1, 9], [9, 1 / 9, 1]])
    assert bad >= 0.10


def test_portfolio_respects_precedence_forbidden_and_coverage():
    alts = [
        {"id": "fix_gates", "scores": {"v": 8}, "budget": 3, "covers": ["APR"]},
        {"id": "add_dreaming", "scores": {"v": 10}, "budget": 3, "requires": ["fix_gates"], "covers": ["MAL"]},
        {"id": "banned", "scores": {"v": 10}, "budget": 1, "forbidden": True},
        {"id": "do_nothing", "scores": {"v": 0}, "budget": 0},
    ]
    crit = [{"id": "v", "weight": 1.0, "direction": "benefit"}]
    u = dm.utilities(crit, alts)
    sel = dm.select_portfolio(alts, u, {"budget": 5, "coverage": ["APR"]})
    assert sel["selected"] == ["fix_gates"]  # dreaming needs gates first, and budget 5 allows only one
    sel = dm.select_portfolio(alts, u, {"budget": 6, "coverage": ["APR"]})
    assert "add_dreaming" in sel["selected"] and "fix_gates" in sel["selected"] and "banned" not in sel["selected"]


def test_swing_threshold_matches_documented_a2_vs_a1():
    t = dm.swing_threshold(_as_documented(), KBVS["alternatives"], "A2_build_3d", "A1_buy", "diff")
    assert abs(t - 0.11) < 0.01
