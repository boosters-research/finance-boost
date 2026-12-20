#!/usr/bin/env python3
"""Declare each task's risk and planned control, from the task inventory.
Usage: py scripts/build_risk_declarations.py [--check]
"""
import csv
import io
import sys

import ea_trl_scoring as eng

SRC = eng.ROOT / "maturity/seed/finance_agent_task_inventory.csv"
OUT = eng.ROOT / "maturity/seed/task_risk_declarations.csv"
PLAN = {
    "execute": "Stay disabled until L3 is enabled; then human approval before every run and a check afterwards",
    "prepare": "Owner is notified of every draft; nothing is posted without approval",
    "analyse": "Read-only with internal alerts; owner reviews a sample",
    "observe": "Read-only with internal alerts; owner reviews a sample",
}


def build() -> str:
    ins, overlay, buf = eng.load_instrument(), eng.load_overlay(), io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["task_id", "name", "pair_owner_role", *eng.RISK_FACTORS, "risk_score", "risk_ceiling",
                "assigned_autonomy", "planned_control", "sample_rate", "review_cadence"])
    for r in eng.load_tasks(SRC):
        c = eng.check_task(ins, overlay, r)
        plan = "Human approval before the output is used" \
            if r["action_class"] == "prepare" and r["autonomy_level"] == "A1" else PLAN[r["action_class"]]
        w.writerow([r["task_id"], r["name"], r["pair_owner_role"], *(r[f] for f in eng.RISK_FACTORS), c.risk_score,
                    c.ceiling, r["autonomy_level"], plan, r["oversight_sample_rate"], r["review_cadence"]])
    return buf.getvalue()


if __name__ == "__main__":
    if "--check" in sys.argv:
        ok = OUT.is_file() and OUT.read_text(encoding="utf-8") == build()
        print("Risk declarations are in sync." if ok else "Risk declarations are stale.")
        sys.exit(not ok)
    OUT.write_text(build(), encoding="utf-8")
    print(f"wrote {OUT.name}")
