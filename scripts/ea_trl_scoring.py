#!/usr/bin/env python3
"""Deterministic EA-TRL readiness scoring engine (EA-TRL-001 Part D, ASM-50/51/52/54/55/58).

No LLM is involved: every number is reproducible from the inputs (MODEL-POLICY.md,
ADR-011). The engine never certifies; it computes a PROVISIONAL result that an
authorised certifier (Part D7) must sign.

Inputs
  responses JSON : {"cycle_id": str, "kappa": float|null,
                    "responses": {"STR-01": {"score": 0-4 | null, "reason_code": "NA"|"NC"|"RE"|"PD"|"NR"|null,
                                             "evidence": ["sha256:..."]}, ...}}
  task inventory : CSV in the G-01 / ai-pair-covenant-register format (optional)

Usage
  python scripts/ea_trl_scoring.py responses.json [--tasks inventory.csv] [--owners directory.csv]
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTRUMENT_PATH = ROOT / "maturity/instrument/ea_trl_v1.json"
OVERLAY_PATH = ROOT / "maturity/policy/ai_pair_finance_overlay.json"
AUTONOMY_ORDER = ["A0", "A1", "A2", "A3", "A4", "A5"]
RISK_FACTORS = ["regulatory_tier", "irreversibility", "data_sensitivity", "blast_radius", "novelty"]
COVENANT_REQUIRED = ["task_id", "human_owner", "agent_id", "autonomy_level", "reversibility", "review_cadence"]


def load_instrument(path: Path = INSTRUMENT_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_overlay(path: Path = OVERLAY_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


# --------------------------------------------------------------------------- item / dimension / composite

def item_score(resp: dict | None) -> tuple[float | None, str | None]:
    """Return (s_i in [0,1] or None when excluded, flag)."""
    if resp is None:
        return 0.0, "NON_RESPONSE"
    code = resp.get("reason_code")
    if code == "NA":
        return None, "NOT_APPLICABLE"
    if code in ("NC", "RE", "PD", "NR"):
        return 0.0, {"NC": "NOT_COLLECTED", "RE": "RESTRICTED", "PD": "PENDING", "NR": "NON_RESPONSE"}[code]
    r = resp.get("score")
    if r is None:
        return 0.0, "NON_RESPONSE"
    if not (isinstance(r, int) and 0 <= r <= 4):
        raise ValueError(f"score must be an integer 0..4, got {r!r}")
    return r / 4, None


def item_passes(item: dict, resp: dict | None) -> bool | None:
    """G/M items pass only at r >= 3. None = not applicable."""
    s, flag = item_score(resp)
    if s is None:
        return None
    if item["item_type"] == "G" and not (resp or {}).get("evidence"):
        return False  # V-12 / non-response default: G item without evidence is UNCERTIFIABLE
    return s * 4 >= 3


def dimension_scores(instrument: dict, responses: dict) -> dict[str, float]:
    out = {}
    for dim in instrument["dimensions"]:
        num = den = 0.0
        for item in instrument["items"]:
            if item["dimension"] != dim["code"]:
                continue
            s, _ = item_score(responses.get(item["item_id"]))
            if s is None:
                continue  # NA: weight renormalised
            num += item["weight"] * s
            den += item["weight"]
        out[dim["code"]] = round(100 * num / den, 4) if den else 0.0
    return out


def composite(instrument: dict, dims: dict[str, float]) -> float:
    return round(sum(d["weight"] * dims[d["code"]] for d in instrument["dimensions"]), 4)


def band_level(instrument: dict, s: float) -> int:
    bounds = {int(k): v for k, v in instrument["band_lower_bounds"].items()}
    return max(level for level, lo in bounds.items() if s >= lo)


def criteria_level(instrument: dict, responses: dict, dims: dict[str, float]) -> tuple[int, list[str]]:
    floor = instrument["criteria_rule"]["dimension_floor_per_level"]
    level = 0
    blocking: list[str] = []
    for n in range(1, 11):
        failing = [i["item_id"] for i in instrument["items"]
                   if i["item_type"] in ("G", "M") and i["min_level"] <= n
                   and item_passes(i, responses.get(i["item_id"])) is False]
        low_dims = [d for d, v in dims.items() if v < floor * (n - 1)]
        if failing or low_dims:
            blocking = failing + [f"{d}<{floor * (n - 1)}" for d in low_dims]
            break
        level = n
    return max(level, 1), blocking


def cap_level(instrument: dict, responses: dict) -> tuple[int, list[dict]]:
    applied = []
    for rule in instrument["cap_rules"]:
        items = {i["item_id"]: i for i in instrument["items"]}
        failed = [iid for iid in rule["item_ids"] if item_passes(items[iid], responses.get(iid)) is False]
        if failed:
            applied.append({"rule_id": rule["rule_id"], "items": failed, "cap_level": rule["cap_level"],
                            "rationale": rule["rationale"]})
    return min([a["cap_level"] for a in applied], default=10), applied


# --------------------------------------------------------------------------- AI-pair covenant checks

@dataclass
class TaskCheck:
    task_id: str
    valid_covenant: bool
    missing: list[str]
    risk_score: float | None
    ceiling: str | None
    finance_max: str | None
    effective_max: str | None
    assigned: str | None
    above_ceiling: bool
    above_finance_policy: bool
    notes: list[str] = field(default_factory=list)


def risk_score(instrument: dict, row: dict) -> float:
    w = instrument["autonomy"]["risk_weights"]
    total = 0.0
    for f in RISK_FACTORS:
        v = float(row[f])
        if not 0 <= v <= 4:
            raise ValueError(f"{f} must be 0..4, got {v}")
        total += w[f] * v
    return round(total, 4)


def autonomy_ceiling(r: float) -> str:
    """EA-TRL D6. A score on a band edge takes the stricter (lower) autonomy."""
    if r < 1.5:
        return "A4"
    if r < 2.5:
        return "A3"
    if r < 3.2:
        return "A2"
    if r <= 3.7:
        return "A1"
    return "A0"


def stricter(a: str, b: str) -> str:
    return a if AUTONOMY_ORDER.index(a) <= AUTONOMY_ORDER.index(b) else b


def check_task(instrument: dict, overlay: dict, row: dict) -> TaskCheck:
    missing = [k for k in COVENANT_REQUIRED if not (row.get(k) or "").strip()]
    notes: list[str] = []
    owner = (row.get("human_owner") or "").strip()
    if owner and (owner == (row.get("pair_owner_role") or "").strip() or any(c in owner for c in ";,/&|")):
        missing.append("human_owner")
        notes.append("human_owner must identify exactly one person, not a role or a list")
    try:
        r = risk_score(instrument, row)
        ceiling = autonomy_ceiling(r)
    except (KeyError, ValueError) as exc:
        r, ceiling = None, None
        notes.append(f"risk factors incomplete: {exc}")
        missing.append("risk_factors")
    action_class = (row.get("action_class") or "").strip()
    finance_max = overlay["finance_max_autonomy_by_action_class"].get(action_class)
    if finance_max is None:
        notes.append(f"unknown action_class {action_class!r}; finance policy defaults to A0")
        finance_max = "A0"
    effective = stricter(ceiling, finance_max) if ceiling else finance_max
    assigned = (row.get("autonomy_level") or "").strip() or None
    if assigned and assigned not in AUTONOMY_ORDER:
        notes.append(f"invalid autonomy level {assigned!r}")
        assigned = None
    above_ceiling = bool(assigned and ceiling and AUTONOMY_ORDER.index(assigned) > AUTONOMY_ORDER.index(ceiling))
    above_fin = bool(assigned and AUTONOMY_ORDER.index(assigned) > AUTONOMY_ORDER.index(finance_max))
    if assigned == "A5" and overlay.get("a5_prohibited", True):
        above_fin = True
        notes.append("A5 is prohibited for finance tasks (framework autonomy L4 is prohibited)")
    return TaskCheck(row.get("task_id", "?"), not missing, missing, r, ceiling, finance_max, effective,
                     assigned, above_ceiling, above_fin, notes)


def load_tasks(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        return [row for row in csv.DictReader(f) if not (row.get("task_id") or "").startswith("#")]


def load_owners(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def owner_ref(owner: dict) -> str:
    """Identity used in human_owner. Blank unless there is a name and one contact or employee ID."""
    if not (owner.get("name") or "").strip():
        return ""
    return next((v for k in ("employee_id", "email", "mobile") if (v := (owner.get(k) or "").strip())), "")


def resolve_owners(tasks: list[dict], owners: list[dict]) -> list[dict]:
    """Fill blank human_owner from the directory by role; clear owners the directory does not know."""
    by_role: dict[str, str] = {}
    for o in owners:
        for role in (r.strip() for r in (o.get("pair_owner_role") or "").split(";")):  # one person may hold several
            if role in by_role:
                raise ValueError(f"owner directory lists {role!r} twice; each task needs exactly one owner")
            by_role[role] = owner_ref(o)
    known = set(by_role.values()) - {""}
    out = []
    for row in tasks:
        given = (row.get("human_owner") or "").strip()
        ref = given if given in known else "" if given else by_role.get((row.get("pair_owner_role") or "").strip(), "")
        out.append(dict(row, human_owner=ref))
    return out


def apply_reassessments(tasks: list[dict], cases: list[dict]) -> list[dict]:
    """Apply logged CFO decisions on tasks above their autonomy ceiling.

    No decision, or uphold_cap, leaves the cap in place. A rescore replaces the risk factors, so the
    cap lifts only if the new ceiling covers the assigned autonomy. Invalid decisions are refused.
    """
    by_id, latest = {t["task_id"]: t for t in tasks}, {}
    for c in cases:
        if not (c.get("decision") or "").strip():
            continue
        cid, task = c.get("case_id"), by_id.get(c.get("task_id"))
        requester, decider = ((c.get(k) or "").strip() for k in ("requested_by", "decided_by"))
        if task is None:
            raise ValueError(f"{cid}: unknown task")
        if not requester or re.fullmatch(r"A\d{2}", requester):
            raise ValueError(f"{cid}: a human must request the reassessment")
        if c.get("decided_by_role") not in ("CFO", "A02"):
            raise ValueError(f"{cid}: only the CFO or the CFO's agent (A02) can decide")
        if c["decided_by_role"] == "A02" and task["agent_id"] == "A02":
            raise ValueError(f"{cid}: A02 cannot decide a case about its own task")
        if not decider or decider == requester:
            raise ValueError(f"{cid}: the decider must be named and differ from the requester")
        if not (c.get("rationale") or "").strip() or not (c.get("decided_at") or "").strip():
            raise ValueError(f"{cid}: a decision needs a rationale and a date")
        if c["decision"] not in ("uphold_cap", "rescore"):
            raise ValueError(f"{cid}: decision must be uphold_cap or rescore")
        if c["decision"] == "rescore":
            risk_score(load_instrument(), c)
        latest[c["task_id"]] = c
    return [dict(t, **{f: latest[t["task_id"]][f] for f in RISK_FACTORS})
            if latest.get(t["task_id"], {}).get("decision") == "rescore" else t for t in tasks]


def precedents(cases: list[dict], action_class: str) -> list[str]:
    """Decided cases on the same kind of action, newest first, for reference in a new case."""
    hits = [c for c in cases if (c.get("decision") or "").strip() and c.get("action_class") == action_class]
    return [c["case_id"] for c in sorted(hits, key=lambda c: c["decided_at"], reverse=True)]


def pair_coverage(instrument: dict, checks: list[TaskCheck]) -> tuple[float | None, int | None, str]:
    if not checks:
        return None, None, "No automated tasks declared"
    pc = sum(c.valid_covenant for c in checks) / len(checks)
    for rule in instrument["pair_coverage_rules"]:
        if pc >= rule["min_pc"]:
            return round(pc, 4), rule["cap_level"], rule["consequence"]
    raise AssertionError("unreachable")


# --------------------------------------------------------------------------- full computation

def score_cycle(instrument: dict, payload: dict, tasks: list[dict] | None = None,
                overlay: dict | None = None) -> dict:
    responses = payload.get("responses", {})
    unknown = set(responses) - {i["item_id"] for i in instrument["items"]}
    if unknown:
        raise ValueError(f"responses reference unknown audit items: {sorted(unknown)}")
    dims = dimension_scores(instrument, responses)
    s = composite(instrument, dims)
    prov = band_level(instrument, s)
    crit, blocking = criteria_level(instrument, responses, dims)
    cap, caps_applied = cap_level(instrument, responses)

    findings: list[dict] = []
    task_checks: list[TaskCheck] = []
    pc = pc_cap = None
    pc_note = "No task inventory supplied"
    if tasks is not None:
        overlay = overlay or load_overlay()
        task_checks = [check_task(instrument, overlay, row) for row in tasks]
        pc, pc_cap, pc_note = pair_coverage(instrument, task_checks)
        for c in task_checks:
            if not c.valid_covenant:
                findings.append({"type": "ORPHAN_AUTOMATION", "asm_entity": "ASM-58", "task_id": c.task_id,
                                 "severity": "High", "detail": "missing " + ", ".join(c.missing)})
            if c.above_ceiling:
                findings.append({"type": "ABOVE_AUTONOMY_CEILING", "asm_entity": "ASM-55", "task_id": c.task_id,
                                 "severity": "High", "detail": f"assigned {c.assigned} > ceiling {c.ceiling} (R={c.risk_score})"})
            if c.above_finance_policy:
                findings.append({"type": "ABOVE_FINANCE_POLICY", "asm_entity": "ASM-55", "task_id": c.task_id,
                                 "severity": "Critical", "detail": f"assigned {c.assigned} > finance max {c.finance_max}"})
        if pc_cap is not None:
            caps_applied.append({"rule_id": "PC", "items": ["APR-01"], "cap_level": pc_cap,
                                 "rationale": f"Pair coverage {pc:.0%}: {pc_note}"})
        if any(c.above_ceiling for c in task_checks):
            ceiling_cap = instrument["autonomy"]["above_ceiling_cap_level"]
            caps_applied.append({"rule_id": "D6", "items": ["APR-02", "APR-04"], "cap_level": ceiling_cap,
                                 "rationale": "At least one automation is above its autonomy ceiling"})
        cap = min([cap] + [a["cap_level"] for a in caps_applied])

    final = min(prov, crit, cap)
    evidenced = sum(1 for i in instrument["items"] if (responses.get(i["item_id"]) or {}).get("evidence"))
    k = evidenced / len(instrument["items"])
    kappa = payload.get("kappa")
    kappa_norm = min(1.0, max(0.0, (kappa - 0.4) / 0.4)) if kappa is not None else 0.0
    confidence = round(0.6 * k + 0.4 * kappa_norm, 4)
    for a in caps_applied:
        findings.append({"type": "GATE_CAP", "asm_entity": "ASM-36", "rule_id": a["rule_id"], "severity": "High",
                         "detail": f"{', '.join(a['items'])} caps at EA-TRL {a['cap_level']}: {a['rationale']}"})
    weakest = min(dims, key=dims.get)
    names = instrument["level_names"]
    binding = [n for n, v in (("band", prov), ("criteria", crit), ("cap", cap)) if v == final]
    report = (f"Composite {s:.1f} (EA-TRL {prov} band) -> final EA-TRL {final} ({names[str(final)]}), "
              f"bound by {' + '.join(binding)}; weakest dimension {weakest} {dims[weakest]:.0f}.")
    return {
        "asm_entity": "ASM-51",
        "cycle_id": payload.get("cycle_id"),
        "instrument": f"{instrument['instrument_id']} v{instrument['version']}",
        "status": "PROVISIONAL",
        "dimension_scores": dims,
        "composite": s,
        "band_level": prov,
        "criteria_level": crit,
        "criteria_blocking": blocking,
        "cap_level": cap,
        "caps_applied": caps_applied,
        "final_level": final,
        "final_level_name": names[str(final)],
        "coverage_K": round(k, 4),
        "kappa": kappa,
        "confidence": confidence,
        "pair_coverage": pc,
        "task_checks": [c.__dict__ for c in task_checks],
        "findings": findings,
        "report_line": report,
        "certification_required": next(c for c in instrument["certification"] if final in c["levels"]),
    }


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("responses", type=Path)
    ap.add_argument("--tasks", type=Path, help="AI-pair task inventory CSV (G-01 format)")
    ap.add_argument("--owners", type=Path, help="Pair-owner directory CSV; fills and verifies human_owner")
    ap.add_argument("--reassessments", type=Path, help="Reassessment log CSV (needs --tasks)")
    ap.add_argument("--overlay", type=Path, default=OVERLAY_PATH)
    ap.add_argument("--summary", action="store_true", help="print only the report line and key numbers")
    args = ap.parse_args(argv)
    instrument = load_instrument()
    payload = json.loads(args.responses.read_text(encoding="utf-8"))
    tasks = load_tasks(args.tasks) if args.tasks else None
    if tasks and args.owners:
        tasks = resolve_owners(tasks, load_owners(args.owners))
    cases = []
    if args.reassessments:
        if not tasks:
            ap.error("--reassessments needs --tasks")
        with args.reassessments.open(newline="", encoding="utf-8-sig") as f:
            cases = list(csv.DictReader(f))
        tasks = apply_reassessments(tasks, cases)
    result = score_cycle(instrument, payload, tasks, load_overlay(args.overlay))
    classes = {t["task_id"]: t.get("action_class") for t in tasks or []}
    for finding in result["findings"]:
        if finding["type"] == "ABOVE_AUTONOMY_CEILING":
            finding["precedents"] = precedents(cases, classes[finding["task_id"]])
    if args.summary:
        print(result["report_line"])
        print(f"confidence={result['confidence']} pair_coverage={result['pair_coverage']} "
              f"findings={len(result['findings'])} status={result['status']}")
    else:
        print(json.dumps(result, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
