#!/usr/bin/env python3
"""Rational Decision Model toolkit for AFIP / KBVS decisions (SCOPE-AFIP-KBVS-001 §9-§11).

Deterministic, standard-library only. Implements:
  * min-max normalisation with an explicit direction per criterion (§9.2)
  * weighted utility U_i (§9.3)
  * AHP weights with consistency ratio, reject if CR >= 0.10 (§9.4)
  * constrained portfolio selection: budget, headcount, risk, precedence, forbidden,
    coverage (exact enumeration for n <= 20, greedy U/b with precedence repair above) (§9.5, §11)
  * satisficing fallback (§9.6), regret and single-weight swing thresholds (§9.7)
  * budget shadow price by re-solving at B + delta (§9.5 dual interpretation)

Direction matters. A criterion whose raw score is "higher = better" (including a cost
criterion already expressed as cheapness/affordability) is "benefit". Only a raw score
where "higher = worse" (for example an amount of money) is "cost".

Usage: python scripts/decision_model.py decision.json
  decision.json = {"criteria": [{"id","weight","direction"}], "alternatives": [{"id","scores":{...},
                   "budget", "headcount", "risk", "requires": [], "covers": [], "forbidden": false}],
                   "constraints": {"budget", "headcount", "risk", "coverage": []}, "u_target": 0.5}
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

RANDOM_INDEX = {1: 0.0, 2: 0.0, 3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45, 10: 1.49}


def normalise(scores: dict[str, float], direction: str) -> dict[str, float]:
    lo, hi = min(scores.values()), max(scores.values())
    if hi == lo:
        return {k: 1.0 for k in scores}  # degenerate range: criterion carries no information
    if direction == "benefit":
        return {k: (v - lo) / (hi - lo) for k, v in scores.items()}
    if direction == "cost":
        return {k: (hi - v) / (hi - lo) for k, v in scores.items()}
    raise ValueError(f"direction must be benefit or cost, got {direction!r}")


def utilities(criteria: list[dict], alternatives: list[dict]) -> dict[str, float]:
    total_w = sum(c["weight"] for c in criteria)
    if abs(total_w - 1.0) > 1e-6:
        raise ValueError(f"weights must sum to 1, got {total_w}")
    u = {a["id"]: 0.0 for a in alternatives}
    for c in criteria:
        norm = normalise({a["id"]: a["scores"][c["id"]] for a in alternatives}, c["direction"])
        for k, v in norm.items():
            u[k] += c["weight"] * v
    return {k: round(v, 6) for k, v in u.items()}


def ahp_weights(matrix: list[list[float]], iterations: int = 200) -> tuple[list[float], float]:
    """Principal eigenvector by power iteration. Returns (weights, consistency ratio)."""
    m = len(matrix)
    for j in range(m):
        for k in range(m):
            if abs(matrix[j][k] * matrix[k][j] - 1) > 1e-6:
                raise ValueError("AHP matrix must be reciprocal: M[k][j] = 1/M[j][k]")
    w = [1.0 / m] * m
    for _ in range(iterations):
        nxt = [sum(matrix[j][k] * w[k] for k in range(m)) for j in range(m)]
        s = sum(nxt)
        w = [x / s for x in nxt]
    aw = [sum(matrix[j][k] * w[k] for k in range(m)) for j in range(m)]
    lam = sum(aw[j] / w[j] for j in range(m)) / m
    ci = (lam - m) / (m - 1) if m > 1 else 0.0
    ri = RANDOM_INDEX.get(m, 1.49)
    cr = ci / ri if ri else 0.0
    return [round(x, 6) for x in w], round(cr, 6)


def _feasible(sel: set[str], alts: dict[str, dict], cons: dict) -> bool:
    for key in ("budget", "headcount", "risk"):
        cap = cons.get(key)
        if cap is not None and sum(alts[i].get(key, 0) for i in sel) > cap + 1e-9:
            return False
    for i in sel:
        if alts[i].get("forbidden"):
            return False
        if any(req not in sel for req in alts[i].get("requires", [])):
            return False
    for dim in cons.get("coverage", []):
        if not any(dim in alts[i].get("covers", []) for i in sel):
            return False
    return True


def select_portfolio(alternatives: list[dict], u: dict[str, float], cons: dict,
                     single_choice: bool = False) -> dict:
    alts = {a["id"]: a for a in alternatives}
    ids = list(alts)
    best, best_u = None, -1.0
    if single_choice:
        candidates = ([i] for i in ids)
    elif len(ids) <= 20:
        candidates = (list(c) for r in range(len(ids) + 1) for c in itertools.combinations(ids, r))
    else:
        return _greedy(alternatives, u, cons)
    for combo in candidates:
        sel = set(combo)
        if _feasible(sel, alts, cons):
            total = sum(u[i] for i in sel)
            if total > best_u + 1e-12:
                best, best_u = sorted(sel), total
    return {"selected": best, "utility": round(best_u, 6) if best is not None else None,
            "feasible": best is not None, "method": "exact"}


def _greedy(alternatives: list[dict], u: dict[str, float], cons: dict) -> dict:
    alts = {a["id"]: a for a in alternatives}
    order = sorted(alts, key=lambda i: u[i] / max(alts[i].get("budget", 1e-9), 1e-9), reverse=True)
    sel: set[str] = set()
    for i in order:
        trial = sel | {i} | set(alts[i].get("requires", []))  # precedence repair
        if _feasible(trial, alts, {k: v for k, v in cons.items() if k != "coverage"}):
            sel = trial
    ok = _feasible(sel, alts, cons)
    return {"selected": sorted(sel), "utility": round(sum(u[i] for i in sel), 6), "feasible": ok,
            "method": "greedy"}


def satisficing(u: dict[str, float], feasible_ids: list[str], u_target: float) -> str | None:
    for i in sorted(u, key=u.get, reverse=True):
        if i in feasible_ids and u[i] >= u_target:
            return i
    return None


def regret(u: dict[str, float], chosen: str) -> float:
    return round(max(u.values()) - u[chosen], 6)


def swing_threshold(criteria: list[dict], alternatives: list[dict], a: str, b: str, crit_id: str) -> float | None:
    """Weight of crit_id (others rescaled proportionally) at which U_a - U_b changes sign. None if never."""
    def diff(w_target: float) -> float:
        base = [c for c in criteria if c["id"] != crit_id]
        rest = sum(c["weight"] for c in base)
        crit = [dict(c, weight=w_target if c["id"] == crit_id else c["weight"] * (1 - w_target) / rest)
                for c in criteria]
        uu = utilities(crit, alternatives)
        return uu[a] - uu[b]
    lo, hi = 0.0, 1.0
    if diff(lo) * diff(hi) > 0:
        return None
    for _ in range(60):
        mid = (lo + hi) / 2
        if diff(lo) * diff(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return round((lo + hi) / 2, 4)


def shadow_price(alternatives: list[dict], u: dict[str, float], cons: dict, delta: float,
                 single_choice: bool = False) -> float:
    base = select_portfolio(alternatives, u, cons, single_choice)["utility"] or 0.0
    more = select_portfolio(alternatives, u, dict(cons, budget=cons["budget"] + delta), single_choice)["utility"] or 0.0
    return round(more - base, 6)


def evaluate(decision: dict) -> dict:
    crit, alts, cons = decision["criteria"], decision["alternatives"], decision.get("constraints", {})
    single = decision.get("single_choice", False)
    u = utilities(crit, alts)
    sel = select_portfolio(alts, u, cons, single)
    feasible_ids = [a["id"] for a in alts if _feasible({a["id"]}, {x["id"]: x for x in alts}, cons)]
    out = {"utilities": u, "selection": sel, "feasible_singletons": feasible_ids}
    if sel["selected"] and len(sel["selected"]) == 1:
        out["regret_vs_unconstrained_best"] = regret(u, sel["selected"][0])
    if "u_target" in decision:
        out["satisficing_choice"] = satisficing(u, feasible_ids, decision["u_target"])
    if "budget" in cons:
        out["shadow_price_per_100k"] = shadow_price(alts, u, cons, 100_000, single)
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    decision = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    print(json.dumps(evaluate(decision), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
