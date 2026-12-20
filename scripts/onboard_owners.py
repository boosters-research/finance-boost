#!/usr/bin/env python3
"""Collect and check a client's task owners during onboarding (Gate 1).

  py scripts/onboard_owners.py sheet msme customer-data/owners.csv   create the form
  py scripts/onboard_owners.py check msme customer-data/owners.csv   check the filled form

Sizes: msme, mid_market, enterprise. Split or merge rows by editing pair_owner_role ("A; B").
Keep filled forms in customer-data/, which is never committed.
"""
import csv
import json
import sys
from pathlib import Path

import ea_trl_scoring as eng

VARIANTS = eng.ROOT / "config/variants"
SIZES = ("msme", "mid_market", "enterprise")
COLUMNS = ["sub_department", "pair_owner_role", "name", "employee_id", "email", "mobile",
           "primary_ai_pair", "other_ai_pairs", "sod_exception_ref"]


def _json(name: str) -> dict:
    return json.loads((VARIANTS / f"{name}.json").read_text(encoding="utf-8"))


def tasks(size: str) -> list[dict]:
    agents = _json(size)["agents"]
    return [t for t in eng.load_tasks(eng.ROOT / "maturity/seed/finance_agent_task_inventory.csv") if t["agent_id"] in agents]


def sheet(size: str, per: str = "") -> list[dict]:
    rows, todo = [], tasks(size)
    for dept, roles in _json("sub_departments")["sub_departments"].items():
        used = [r for r in roles if any(t["pair_owner_role"] == r for t in todo)]
        groups = [[r] for r in used] if (per or _json(size)["one_owner_per"]) == "role" else [used] if used else []
        for g in groups:
            agents = list(dict.fromkeys(t["agent_id"] for t in todo if t["pair_owner_role"] in g))
            rows.append(dict.fromkeys(COLUMNS, "") | {"sub_department": dept, "pair_owner_role": "; ".join(g),
                                                      "primary_ai_pair": agents[0], "other_ai_pairs": " ".join(agents[1:])})
    return rows


def write(rows: list[dict], path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def check(size: str, owners: list[dict]) -> list[str]:
    """Problems that stop Gate 1 from passing."""
    try:
        missing = [t for t in eng.resolve_owners([dict(t, human_owner="") for t in tasks(size)], owners) if not t["human_owner"]]
    except ValueError as exc:
        return [str(exc)]
    problems = [f"no owner for {r}" for r in dict.fromkeys(t["pair_owner_role"] for t in missing)]
    by_role = {r.strip(): o for o in owners for r in (o.get("pair_owner_role") or "").split(";")}

    def ids(o: dict) -> set:
        return {(k, v) for k in ("employee_id", "email", "mobile") if (v := (o.get(k) or "").strip().lower())}
    for a, b in _json("role_separation")["pairs"]:
        if a in by_role and b in by_role:
            x, y = by_role[a], by_role[b]
            if (x is y and ids(x) or ids(x) & ids(y)) and not any((o.get("sod_exception_ref") or "").strip() for o in (x, y)):
                problems.append(f"same person is {a} and {b}: separate them or record an exception")
    return problems


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("sheet", "check") or sys.argv[2] not in SIZES:
        sys.exit(__doc__)
    cmd, size, path = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    if cmd == "sheet":
        if path.exists():
            sys.exit(f"{path} already exists; not overwritten")
        path.parent.mkdir(parents=True, exist_ok=True)
        write(sheet(size), path)
        print(f"wrote {path}: {len(sheet(size))} owners to name for {len(tasks(size))} tasks")
    else:
        found = check(size, eng.load_owners(path))
        print("\n".join(found) or f"All {len(tasks(size))} tasks have one owner.")
        sys.exit(bool(found))
