#!/usr/bin/env python3
"""Run 100 test cases against three fictional companies (MSME, mid-market, enterprise).

Expected results come from the framework's written rules (see the source column), not from its
current behaviour, so a failure is a gap between what the framework says and what it enforces.
Writes results.csv and REPORT.md here. Reads the framework; changes nothing in it.

Usage: py simulation/run_simulation.py
"""
from __future__ import annotations

import contextlib
import copy
import csv
import io
import json
import shutil
import sys
import tempfile
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT / "scripts")]

import decision_model as dm  # noqa: E402
import ea_trl_scoring as eng  # noqa: E402
import ingestion_quality_check as iqc  # noqa: E402
import policy_settings as ps  # noqa: E402
import reference_controls as rc  # noqa: E402
import validate_record  # noqa: E402

CO = {k: v for k, v in json.loads((HERE / "companies.json").read_text(encoding="utf-8")).items() if k[0] != "_"}
VARIANT = {t: json.loads((ROOT / f"config/variants/{t}.json").read_text(encoding="utf-8")) for t in CO}
SEPARATE = json.loads((ROOT / "config/variants/role_separation.json").read_text(encoding="utf-8"))["pairs"]
DEPTS = json.loads((ROOT / "config/variants/sub_departments.json").read_text(encoding="utf-8"))["sub_departments"]
INS, OVERLAY = eng.load_instrument(), eng.load_overlay()
TASKS = {r["task_id"]: r for r in eng.load_tasks(ROOT / "maturity/seed/finance_agent_task_inventory.csv")}
ROLES = sorted({r["pair_owner_role"] for r in TASKS.values()})
SIZES = {"M": "msme", "D": "mid_market", "E": "enterprise"}
CASES: list[tuple] = []


def case(size, area, title, source, expected, fn):
    CASES.append((SIZES[size], area, title, source, expected, fn))


# ---------------------------------------------------------------- helpers that call the framework

def ingest(text: str) -> str:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "in.csv"
        p.write_text(text, encoding="utf-8")
        old, sys.argv = sys.argv, ["x", str(p)]
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                return "rejected" if iqc.main() else "accepted"
        finally:
            sys.argv = old


def contract(name: str, base: dict, drop=(), **over) -> str:
    value = {k: v for k, v in {**base, **over}.items() if k not in drop}
    return "rejected" if validate_record.validate(name, value) else "accepted"


def people(size: str) -> dict[str, str]:
    """owner role -> simulated employee ID, by sub-department or, in the enterprise, by role."""
    if VARIANT[size]["one_owner_per"] == "role":
        return {role: f"SIM-{i:02d}" for i, role in enumerate(ROLES)}
    staff = CO[size].get("staff") or {d: [d] for d in DEPTS}
    return {role: f"SIM-{i:02d}" for i, ds in enumerate(staff.values()) for d in ds for role in DEPTS[d]}


def company_tasks(size: str, named=True) -> list[dict]:
    rows = [dict(r) for r in TASKS.values() if r["agent_id"] in VARIANT[size]["agents"]]
    directory = [{"pair_owner_role": role, "name": f"Person {e}", "employee_id": e} for role, e in people(size).items()]
    return eng.resolve_owners(rows, directory) if named else rows


def score(size: str, rows=None, level=4, **override) -> dict:
    resp = {i["item_id"]: {"score": level, "evidence": ["sha256:sim"]} for i in INS["items"]}
    for k, v in override.items():
        resp[k.replace("_", "-")].update(v)
    return eng.score_cycle(INS, {"cycle_id": "SIM", "kappa": 0.8, "responses": resp},
                           company_tasks(size) if rows is None else rows, OVERLAY)


def with_task(size: str, task_id: str, **change) -> list[dict]:
    rows = company_tasks(size)
    next(r for r in rows if r["task_id"] == task_id).update(change)
    return rows


def covenant_ok(task_id: str, owner: str) -> str:
    return "valid" if eng.check_task(INS, OVERLAY, dict(TASKS[task_id], human_owner=owner)).valid_covenant else "invalid"


def setting(**kv) -> str:
    """Try a policy change on a throwaway copy of the policy files."""
    with tempfile.TemporaryDirectory() as d:
        for f in (ps.SETTINGS, ps.LOG, ps.OVERLAY, "policies/ai_pair.yaml", "policies/improvement_loop.yaml"):
            (Path(d) / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / f, Path(d) / f)
        who = kv.pop("by", "Simulated admin")
        try:
            done = ps.change({k.replace("__", "."): v for k, v in kv.items()}, who, "simulation", Path(d))
        except ValueError:
            return "rejected"
        return "applied" if done and not ps.check(Path(d)) else "no change"


def refused(fn) -> str:
    try:
        fn()
    except ValueError:
        return "rejected"
    return "accepted"


# ---------------------------------------------------------------- A. ingestion (8)
HEAD = "tenant_id,entity_id,source_system,source_record_id,amount\n"
SRC = "pipelines/INGESTION_PIPELINE.md"
for a in [("M", "Complete ledger export", "accepted", HEAD + "sim-msme,ST-IN,TALLY,V1,100\n"),
          ("D", "Export from two entities", "accepted", HEAD + "sim-mid,SL-IN,SAP,1,5\nsim-mid,SL-WH,SAP,2,6\n"),
          ("E", "Row without an entity", "rejected", HEAD + "sim-ent,,SAP,1,5\n"),
          ("M", "Row without a tenant", "rejected", HEAD + ",ST-IN,TALLY,V1,5\n"),
          ("D", "Entity holds only spaces", "rejected", HEAD + "sim-mid,   ,SAP,1,5\n"),
          ("E", "Source system column missing", "rejected", "tenant_id,entity_id,source_record_id\nsim-ent,SG-IN,1\n"),
          ("M", "File starts with a byte-order mark", "accepted", "\ufeff" + HEAD + "sim-msme,ST-IN,TALLY,V1,1\n"),
          ("D", "One bad row among good rows", "rejected", HEAD + "sim-mid,SL-IN,SAP,1,5\nsim-mid,SL-IN,SAP,,5\n")]:
    case(a[0], "Ingestion", a[1], SRC, a[2], lambda t=a[3]: ingest(t))

# ---------------------------------------------------------------- B. data quality rules (12)


def rec(size="M", **kv):
    c = CO[SIZES[size]]
    return {"tenant_id": c["tenant"], "entity_id": c["entity"], "source_system": "SIM", "source_record_id": "1", **kv}


INV = dict(supplier="S1", invoice_number="INV-9", amount=11800, currency="INR", date="2026-11-30")
for a in [("M", "Balanced sales journal with GST", "clean", [rec(lines=[(11800, 0), (0, 10000), (0, 1800)])], "journal"),
          ("D", "Journal out by one rupee", "Q003", [rec("D", lines=[(5000, 0), (0, 4999)])], "journal"),
          ("E", "Many-line journal that balances", "clean", [rec("E", lines=[(100, 0)] * 50 + [(0, 5000)])], "journal"),
          ("M", "Same invoice entered twice", "Q004", [rec(**INV), rec(**INV, source_record_id="2")], "invoice"),
          ("D", "Same invoice number, two suppliers", "clean", [rec("D", **INV), rec("D", **{**INV, "supplier": "S2"})], "invoice"),
          ("E", "Same invoice in two entities", "clean", [rec("E", **INV), rec("E", **INV) | {"entity_id": "SG-UK"}], "invoice"),
          ("M", "Bank line imported twice", "Q005", [rec(), rec()], "bank"),
          ("D", "Two equal bank receipts, different references", "clean", [rec("D", amount=500, currency="INR"), rec("D", amount=500, currency="INR", source_record_id="2")], "bank"),
          ("E", "Foreign amount without a currency", "Q002", [rec("E", amount=900)], ""),
          ("M", "Record without an entity", "Q001", [rec() | {"entity_id": ""}], ""),
          ("D", "Record without its source", "Q006", [rec("D") | {"source_system": ""}], ""),
          ("E", "Record that breaks three rules", "Q001 Q002 Q006", [{"amount": 5}], "")]:
    case(a[0], "Data quality", a[1], "pipelines/QUALITY_RULES.yaml", a[2], lambda r=a[3], k=a[4]: rc.quality(r, k))

# ---------------------------------------------------------------- C. contracts (20)
TASK = dict(task_id="t", tenant_id="sim", entity_id="e", skill_id="bank-reconciliation", created_at="2026-12-01T00:00:00Z", inputs={}, permission_class="P1")
PAY = dict(payment_id="p", tenant_id="sim", entity_id="e", beneficiary_id="b", amount="100.00", currency="INR", purpose="Invoice", status="DRAFT")
OBL = dict(obligation_id="o", tenant_id="sim", entity_id="e", jurisdiction="IN", category="STATUTORY", owner="SIM-01", due_date="2026-12-20", status="OPEN", rule_version="1")
EVT = dict(event_id="e", event_type="invoice.received", tenant_id="sim", entity_id="e", occurred_at="2026-12-01T00:00:00Z", source="SIM")
LED = dict(entry_id="1", tenant_id="sim", task_id="T-A07", covenant_id="c", actor_type="agent", actor_id="A07", action="drafted", timestamp="2026-12-01T00:00:00Z", trace_id="x")
FND = dict(finding_id="f", cycle_id="c", type="GATE_CAP", severity="High", description="d", owner="SIM-01", due_date="2027-01-31", status="OPEN")
CHG = dict(change_id="c", source_finding_ids=["f"], hypothesis="h", change_type="skill", status="PROPOSED", decision_record_ref="r")
RSP = dict(response_id="r", cycle_id="c", item_id="GRC-01", assessor_id="SIM-09", answered_at="2026-12-01T00:00:00Z", score=3)
for a in [("M", "Valid agent task", "accepted", "task", TASK, {}), ("D", "Task without a tenant", "rejected", "task", TASK, {"drop": ["tenant_id"]}),
          ("E", "Task with an unknown permission class", "rejected", "task", TASK, {"permission_class": "P9"}),
          ("M", "Valid draft payment", "accepted", "payment", PAY, {}), ("D", "Payment of zero", "rejected", "payment", PAY, {"amount": "0.00"}),
          ("E", "Negative payment", "rejected", "payment", PAY, {"amount": "-5.00"}), ("M", "Currency written as 'Rupees'", "rejected", "payment", PAY, {"currency": "Rupees"}),
          ("D", "Payment without a tenant", "rejected", "payment", PAY, {"drop": ["tenant_id"]}),
          ("E", "Approved payment with no approval version or payload hash", "rejected", "payment", PAY, {"status": "APPROVED"}),
          ("M", "Valid statutory obligation", "accepted", "obligation", OBL, {}), ("D", "Obligation without an owner", "rejected", "obligation", OBL, {"drop": ["owner"]}),
          ("E", "Obligation without tenant or entity", "rejected", "obligation", OBL, {"drop": ["tenant_id", "entity_id"]}),
          ("M", "Valid finance event", "accepted", "event", EVT, {}), ("E", "Event without a source", "rejected", "event", EVT, {"drop": ["source"]}),
          ("D", "Valid ledger entry by an agent", "accepted", "pair_task_ledger_entry", LED, {}), ("E", "Ledger entry with an unknown actor type", "rejected", "pair_task_ledger_entry", LED, {"actor_type": "robot"}),
          ("D", "Finding without a due date", "rejected", "maturity_finding", FND, {"drop": ["due_date"]}),
          ("E", "Improvement judged by the model that generated it", "rejected", "improvement_change", CHG, {"separation": {"generator_model_id": "m1", "judge_model_ids": ["m1"]}}),
          ("M", "Audit answer scored 5 out of 4", "rejected", "audit_response", RSP, {"score": 5}),
          ("D", "Evidence with a malformed hash", "rejected", "audit_response", RSP, {"evidence": [{"artifact_uri": "u", "hash_sha256": "abc", "source_system": "SIM"}]})]:
    src = {"Payment without a tenant": "AGENTS.md rule 1; SECURITY.md", "Obligation without tenant or entity": "AGENTS.md rule 1; SECURITY.md",
           "Approved payment with no approval version or payload hash": "GOVERNANCE.md, Approval integrity",
           "Improvement judged by the model that generated it": "policies/improvement_loop.yaml"}.get(a[1], f"contracts/{a[3]}.schema.json")
    case(a[0], "Contracts", a[1], src, a[2], lambda n=a[3], b=a[4], o=a[5]: contract(n, b, **o))

# ---------------------------------------------------------------- D. owners and size variants (14)
AP = "policies/ai_pair.yaml"
for s in "MDE":
    case(s, "Owners and variants", "Every enabled task gets one owner", AP, 1.0, lambda z=SIZES[s]: score(z)["pair_coverage"])
for s in "MDE":
    case(s, "Owners and variants", "Nobody combines roles that must stay separate", "policies/segregation_of_duties.yaml", [],
         lambda z=SIZES[s]: [p for p in SEPARATE if people(z).get(p[0]) and people(z).get(p[0]) == people(z).get(p[1])])
for s, last in zip("MDE", (5, 6, 7)):
    case(s, "Owners and variants", "Discovery gates match the company size", "processes/DISCOVERY_GATES.md", list(range(last + 1)),
         lambda z=SIZES[s]: VARIANT[z]["gates"])
case("M", "Owners and variants", "Role name given instead of a person", AP, "invalid", lambda: covenant_ok("T-A06", "Entity Controller"))
case("D", "Owners and variants", "Two people given for one task", AP, "invalid", lambda: covenant_ok("T-A07", "SIM-01; SIM-02"))
case("E", "Owners and variants", "Owner has a name but no contact or ID", AP, "", lambda: eng.owner_ref({"name": "Person"}))
case("E", "Owners and variants", "Two directory entries for one role", AP, "rejected",
     lambda: refused(lambda: eng.resolve_owners([], [{"pair_owner_role": "Group CFO"}] * 2)))
case("M", "Owners and variants", "Owner who is not in the directory", AP, "",
     lambda: eng.resolve_owners([dict(TASKS["T-A06"], human_owner="SIM-99")], [])[0]["human_owner"])

# ---------------------------------------------------------------- E. maturity scoring (12)
EA = "Improvement Suggestion/02, Part D"
case("M", "Maturity scoring", "Strong answers but no named owners", EA, 2, lambda: score("msme", company_tasks("msme", False))["final_level"])
case("D", "Maturity scoring", "Strong answers and all owners named", EA, 10, lambda: score("mid_market")["final_level"])
case("E", "Maturity scoring", "One task of 55 loses its owner", EA, 3, lambda: score("enterprise", with_task("enterprise", "T-A20", human_owner=""))["final_level"])
case("M", "Maturity scoring", "One task of 23 loses its owner", EA, 3, lambda: score("msme", with_task("msme", "T-A07", human_owner=""))["final_level"])
case("D", "Maturity scoring", "Tax task runs above its risk ceiling", EA, 4, lambda: score("mid_market", with_task("mid_market", "T-A18", autonomy_level="A2"))["final_level"])
case("E", "Maturity scoring", "Payment task set to notify-only raises a critical finding", AP, True,
     lambda: any(f["severity"] == "Critical" and f["task_id"] == "T-A05-X" for f in score("enterprise", with_task("enterprise", "T-A05-X", autonomy_level="A2"))["findings"]))
case("M", "Maturity scoring", "No AI inventory evidence caps the level at 2", EA, 2, lambda: score("msme", GRC_01={"evidence": []})["cap_level"])
case("D", "Maturity scoring", "No approval for irreversible actions caps the level at 4", EA, 4, lambda: score("mid_market", APR_04={"score": 2})["cap_level"])
case("E", "Maturity scoring", "Unsigned software supply chain caps the level at 6", EA, 6, lambda: score("enterprise", SEC_06={"score": 2})["cap_level"])
case("M", "Maturity scoring", "Every answer scored 2 of 4", EA, (50.0, 1), lambda: (lambda r: (r["composite"], r["final_level"]))(score("msme", level=2)))
case("D", "Maturity scoring", "Not-applicable item does not lower the score", "Improvement Suggestion/04, section 18", 100.0,
     lambda: score("mid_market", ECO_08={"score": None, "reason_code": "NA"})["dimension_scores"]["ECO"])
case("E", "Maturity scoring", "A computed score is never certified by the engine", "agents/a45-ai-maturity-assessment.md", "PROVISIONAL", lambda: score("enterprise")["status"])

# ---------------------------------------------------------------- F. policy settings (8)
PS = "config/policy_settings.json"
for a in [("M", "Tighten drafts to act-with-approval", "applied", {"finance_max__prepare": "A1"}),
          ("D", "Shorten the benefit review to 60 days", "applied", {"benefit_review_days": 60}),
          ("E", "Set a 30-minute escalation limit", "applied", {"escalation_sla_minutes": 30}),
          ("M", "Let payments run without approval", "rejected", {"finance_max__execute": "A2"}),
          ("D", "Turn on full autonomy for monitoring", "rejected", {"finance_max__observe": "A5"}),
          ("E", "Change a locked rule", "rejected", {"self_approval": "allowed"}),
          ("M", "Review period of zero days", "rejected", {"benefit_review_days": 0}),
          ("D", "Change with no name given", "rejected", {"benefit_review_days": 60, "by": " "})]:
    case(a[0], "Policy settings", a[1], PS, a[2], lambda kv=a[3]: setting(**dict(kv)))

# ---------------------------------------------------------------- G. payments, approvals and duties (14)
P3 = rc.permission_needs("P3")
RELEASE = dict(level="L3", l3_enabled=True, permission="P3", evidence=P3, category="supplier_payment", payload_hash="h1",
               approvals={"budget_owner": "h1", "finance_approver": "h1"}, idempotency_key="k1",
               checks=["maker_checker", "bank_mandate_check", "beneficiary_verification"],
               roles={"payment_initiator": "SIM-01", "final_payment_approver": "SIM-02", "vendor_master_maintainer": "SIM-03", "payment_releaser": "SIM-04"})
DRAFT = dict(level="L2", permission="P2", evidence=rc.permission_needs("P2"))


def pay(**kv):
    return {**copy.deepcopy(RELEASE), **kv}


GOV, SOD, SOP = "GOVERNANCE.md", "policies/segregation_of_duties.yaml", "processes/SOP_PAYMENT_CONTROL.md"
for a in [("D", "Fully approved supplier payment", SOP, "allow", pay(), ()),
          ("M", "Payment while execution is switched off", "policies/autonomy.yaml", "L3 not allowed", pay(l3_enabled=False), ()),
          ("E", "Agent makes a material decision alone", "policies/autonomy.yaml", "L4 not allowed", pay(level="L4"), ()),
          ("M", "One approval is missing", "policies/approval_matrix.example.yaml", "approval missing", pay(approvals={"budget_owner": "h1"}), ()),
          ("E", "Bank account changed after approval", GOV, "approval is for another version", pay(payload_hash="h2"), ()),
          ("D", "Beneficiary not verified", SOP, "execution check missing", pay(checks=["maker_checker", "bank_mandate_check"]), ()),
          ("M", "Same person starts and approves a payment", SOD, "segregation of duties", pay(roles={"payment_initiator": "SIM-01", "final_payment_approver": "SIM-01"}), ()),
          ("D", "Vendor record keeper releases the payment", SOD, "segregation of duties", pay(roles={"vendor_master_maintainer": "SIM-03", "payment_releaser": "SIM-03"}), ()),
          ("E", "Payment retried after it already went out", SOP, "already executed", pay(), ("k1",)),
          ("D", "Payment request without an idempotency key", "policies/tool_permissions.yaml", "permission requirement missing", pay(evidence=P3 - {"idempotency_key"}), ()),
          ("M", "Agent drafts a journal", "policies/autonomy.yaml", "allow", DRAFT, ()),
          ("E", "Draft with no evidence attached", "policies/tool_permissions.yaml", "permission requirement missing", {**DRAFT, "evidence": rc.permission_needs("P1")}, ()),
          ("D", "Journal preparer approves own journal", SOD, "segregation of duties", {**DRAFT, "roles": {"journal_preparer": "SIM-05", "journal_final_approver": "SIM-05"}}, ()),
          ("E", "Tax preparer signs the return", SOD, "segregation of duties", {**DRAFT, "roles": {"tax_return_preparer": "SIM-06", "statutory_signatory": "SIM-06"}}, ())]:
    case(a[0], "Payments and duties", a[1], a[2], a[3], lambda r=a[4], done=a[5]: rc.authorise(r, done))

# ---------------------------------------------------------------- H. variance and KPIs (6)
VAR = "processes/SOP_VARIANCE_AND_TRIGGER.md"
case("M", "Variance and KPIs", "Revenue 12% below budget", VAR, -12.0, lambda: rc.variance(4_400_000, 5_000_000))
case("D", "Variance and KPIs", "Loss wider than a budgeted loss keeps its sign", VAR, -50.0, lambda: rc.variance(-1500, -1000))
case("E", "Variance and KPIs", "Zero budget falls back to an absolute check", VAR, None, lambda: rc.variance(100, 0))
case("M", "Variance and KPIs", "Cash runway in months", "reports/KPI_DICTIONARY.csv", 6.0, lambda: CO["msme"]["cash"] / CO["msme"]["monthly_burn"])
case("D", "Variance and KPIs", "Cash below the approved reserve is flagged", VAR, True, lambda: CO["mid_market"]["cash"] < CO["mid_market"]["reserve"])
case("E", "Variance and KPIs", "Days sales outstanding for the quarter", "reports/KPI_DICTIONARY.csv", 60.0,
     lambda: round(CO["enterprise"]["ar"] / CO["enterprise"]["credit_sales_quarter"] * 90, 1))

# ---------------------------------------------------------------- I. improvement decisions (6)
KBVS = json.loads((ROOT / "maturity/examples/kbvs_architecture_decision.json").read_text(encoding="utf-8"))
DEC, CRIT = "Improvement Suggestion/05", [{"id": "v", "weight": 1.0, "direction": "benefit"}]
OPTS = [{"id": "fix_gates", "scores": {"v": 8}, "budget": 3}, {"id": "dreaming", "scores": {"v": 9}, "budget": 3, "requires": ["fix_gates"]},
        {"id": "banned", "scores": {"v": 10}, "budget": 1, "forbidden": True}, {"id": "nothing", "scores": {"v": 0}, "budget": 0}]


def choose(budget):
    return dm.select_portfolio(OPTS, dm.utilities(CRIT, OPTS), {"budget": budget})["selected"]


case("E", "Improvement decisions", "Worked example picks the best option within budget", DEC, ["A1_buy"], lambda: dm.evaluate(KBVS)["selection"]["selected"])
case("M", "Improvement decisions", "Small budget funds the prerequisite first", DEC, ["fix_gates"], lambda: choose(3))
case("D", "Improvement decisions", "Larger budget funds both steps", DEC, ["dreaming", "fix_gates"], lambda: choose(6))
case("E", "Improvement decisions", "A prohibited option is never chosen", DEC, False, lambda: "banned" in choose(100))
case("M", "Improvement decisions", "Weights that do not add up to 1", DEC, "rejected", lambda: refused(lambda: dm.utilities([{**CRIT[0], "weight": .8}], OPTS)))
case("D", "Improvement decisions", "Contradictory weight comparisons are caught", DEC, True,
     lambda: dm.ahp_weights([[1, 9, 1 / 9], [1 / 9, 1, 9], [9, 1 / 9, 1]])[1] >= 0.10)


def main() -> int:
    assert len(CASES) == 100, f"expected 100 cases, found {len(CASES)}"
    rows = []
    for n, (size, area, title, source, expected, fn) in enumerate(CASES, 1):
        try:
            actual = fn()
        except Exception as exc:  # noqa: BLE001 - an error is a failed case, not a stopped run
            actual = f"ERROR {type(exc).__name__}: {exc}"
        rows.append([f"SIM-{n:03d}", size, area, title, source, expected, actual, "PASS" if actual == expected else "FAIL"])
    with (HERE / "results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["case_id", "company", "area", "test", "rule_source", "expected", "actual", "result"])
        w.writerows(rows)
    failed = [r for r in rows if r[7] == "FAIL"]

    def table(col):
        total, bad = Counter(r[col] for r in rows), Counter(r[col] for r in failed)
        return "\n".join(f"| {k} | {n} | {n - bad[k]} | {bad[k]} |" for k, n in total.items())
    reference = sum(r[2] in ("Data quality", "Payments and duties") for r in rows) + 6
    (HERE / "REPORT.md").write_text(f"""# Company simulation: 100 test cases

Run on {date.today():%d %B %Y}. **{100 - len(failed)} passed, {len(failed)} failed.** All companies, people and figures are fictional.

Expected results come from the framework's written rules, so a failure is a rule the framework states but does not enforce.

{"## Failures" if failed else "The first run had 6 failures; all are now fixed (see `CHANGELOG.md`)."}
""" + ("""
| Case | Company | Test | Rule | Expected | Actual |
|---|---|---|---|---|---|
""" if failed else "") + "\n".join(f"| {r[0]} | {r[1]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} |" for r in failed) + f"""

## By company

| Company | Cases | Passed | Failed |
|---|---|---|---|
{table(1)}

## By area

| Area | Cases | Passed | Failed |
|---|---|---|---|
{table(2)}

## What this does and does not prove

- Most cases run the framework's own scripts, contracts and variants.
- {reference} cases (data quality, payments and duties, and variance and KPIs) run reference code in this folder. The framework states these rules but has no engine for them, so these cases show that the written rules are complete enough to decide each situation. They do not show that a live system enforces them.
- No connector, bank, accounting system or AI model is involved.

Every case is in `results.csv`. Run again with `py simulation/run_simulation.py`.
""", encoding="utf-8", newline="\n")  # same bytes on every OS
    for r in failed:
        print(r[0], r[1], r[3], "| expected", r[5], "| got", r[6])
    print(f"{100 - len(failed)} passed, {len(failed)} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
