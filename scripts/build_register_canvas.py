#!/usr/bin/env python3
"""Build docs/REGISTER_CANVAS.html: one self-contained page to preview and proof
every register template, the seeded data files and the framework's info documents.

Sources are read, never modified. Re-run after changing any register, contract or doc.
Usage: python scripts/build_register_canvas.py [--check]
"""
from __future__ import annotations

import csv
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates/canvas/register_canvas.template.html"
OUT = ROOT / "docs/REGISTER_CANVAS.html"

# path -> (title, group, owner, purpose, linked contract or policy)
REGISTERS = {
    "templates/registers/source-system-register.csv": ("Source system register", "Onboarding and data", "Implementation Lead", "Every system of record, how it connects, its criticality and data classification. Credentials are references only, never secrets.", "tools/CONNECTOR_CONTRACT.md"),
    "templates/registers/evidence-register.csv": ("Evidence register", "Onboarding and data", "Records Manager", "Every document received as evidence, with source, verification status, hash and retention class.", "AGENTS.md rule 5"),
    "templates/registers/customer-onboarding.csv": ("Customer onboarding", "Onboarding and data", "AR Manager", "New customers with credit terms, screening and approval reference (WF05).", "processes/WF_CATALOGUE.md"),
    "templates/registers/vendor-onboarding.csv": ("Vendor onboarding", "Onboarding and data", "AP Manager", "New vendors with bank verification, screening and approval reference (WF11, WF12).", "processes/SOP_PAYMENT_CONTROL.md"),
    "templates/registers/approval-register.csv": ("Approval register", "Controls", "Group Controller", "Every approval bound to a transaction version and payload hash (ADR-010).", "GOVERNANCE.md"),
    "templates/registers/close-checklist.csv": ("Close checklist", "Controls", "Group Controller", "Month-end close tasks with dependencies, evidence and reviewer (WF28).", "skills/month-end-close/SKILL.md"),
    "templates/registers/compliance-obligation-register.csv": ("Compliance obligation register", "Controls", "Head of Compliance", "Statutory, regulatory, contractual and internal obligations with applicability basis and rule version.", "contracts/obligation.schema.json"),
    "templates/registers/risk-register.csv": ("Risk register", "Risk and planning", "Chief Risk Officer", "Financial risks with cause, impact, controls, trigger and mitigation (A41).", "agents/a41-financial-risk-register.md"),
    "templates/registers/trigger-register.csv": ("Trigger register", "Risk and planning", "FP&A Manager", "KPI thresholds that open an SOP when breached (A42).", "processes/SOP_VARIANCE_AND_TRIGGER.md"),
    "templates/registers/financial-assumptions.csv": ("Financial assumptions", "Risk and planning", "Head of FP&A", "Versioned drivers behind budgets, forecasts and scenarios, with source and approver.", "templates/finance/THREE_PLANS.md"),
    "reports/KPI_DICTIONARY.csv": ("KPI dictionary", "Risk and planning", "Reporting Lead", "Governed KPI definitions and formulas for the three reporting levels.", "reports/REPORTING_ARCHITECTURE.md"),
    "templates/registers/ai-pair-covenant-register.csv": ("AI-pair covenant register (template)", "AI governance", "COO / process owners", "Every automated task with its named human owner and autonomy level.", "contracts/ai_pair_covenant.schema.json"),
    "maturity/seed/finance_agent_task_inventory.csv": ("AI-pair covenant inventory (proposed, A01–A53)", "AI governance", "COO / process owners", "Proposed covenant for every agent task. Fill human_owner with a named person and confirm the risk factors.", "contracts/ai_pair_covenant.schema.json"),
    "templates/registers/pair-owner-directory.csv": ("Task owner directory (template)", "AI governance", "COO / process owners", "One person for the roles in each row: name, employee ID, email, mobile and primary AI pair.", "policies/ai_pair.yaml"),
    "maturity/seed/owner_onboarding_sheet.csv": ("Task owners (filled in at onboarding)", "AI governance", "COO / process owners", "Collected from each client at onboarding. One person can own every task in a sub-department; split a row if its roles belong to different people. Enter a name plus at least one of employee ID, email or mobile. Keep the filled copy in customer-data/, which is never committed.", "policies/ai_pair.yaml"),
    "maturity/seed/task_risk_declarations.csv": ("Task risk declarations", "AI governance", "COO / process owners", "The declared risk factors, score and planned control for each task. Generated from the task inventory; change the inventory, not this file.", "scripts/build_risk_declarations.py"),
    "templates/registers/reassessment-log.csv": ("Reassessment log", "AI governance", "CFO", "Human requests to reassess a task that runs above its risk ceiling, and the decision by the CFO or the CFO's agent. Decided cases can be cited as precedents.", "policies/ai_pair.yaml"),
    "templates/registers/register-change-log.csv": ("Register change log", "Controls", "Records Manager", "Append-only record of every correction made to a register through scripts/register.py: the old row, the new row, who and why.", "templates/registers/registers.json"),
    "templates/registers/pair-task-ledger.csv": ("Pair task ledger", "AI governance", "AI Platform Owner", "Append-only record of who (human or agent) did each step of a task.", "contracts/pair_task_ledger_entry.schema.json"),
    "templates/registers/oversight-sampling-plan.csv": ("Oversight sampling plan", "AI governance", "COO / process owners", "QA sampling rate and defect rate per covenant.", "policies/ai_pair.yaml"),
    "templates/registers/maturity-finding-register.csv": ("Maturity finding register", "AI governance", "Framework Owner", "Findings from each EA-TRL cycle with owner, due date and corrective action.", "contracts/maturity_finding.schema.json"),
    "templates/registers/improvement-change-register.csv": ("Improvement change register", "AI governance", "Framework Owner", "Framework changes from hypothesis through gate, canary and benefit.", "contracts/improvement_change.schema.json"),
}

# register -> contract whose enums and required fields drive proofing checks
SCHEMA_FOR = {
    "templates/registers/ai-pair-covenant-register.csv": "contracts/ai_pair_covenant.schema.json",
    "maturity/seed/finance_agent_task_inventory.csv": "contracts/ai_pair_covenant.schema.json",
    "templates/registers/pair-task-ledger.csv": "contracts/pair_task_ledger_entry.schema.json",
    "templates/registers/maturity-finding-register.csv": "contracts/maturity_finding.schema.json",
    "templates/registers/improvement-change-register.csv": "contracts/improvement_change.schema.json",
    "templates/registers/compliance-obligation-register.csv": "contracts/obligation.schema.json",
}

# Extra allowed values the contracts do not carry (CSV-only columns).
EXTRA_ENUMS = {"decision": ["uphold_cap", "rescore"], "decided_by_role": ["CFO", "A02"],
               "autonomy_level": ["A0", "A1", "A2", "A3", "A4", "A5"],
               **{k: ["0", "1", "2", "3", "4"] for k in
                  ("regulatory_tier", "irreversibility", "data_sensitivity", "blast_radius", "novelty")}}

INFO_DOCS = ["README.md", "agents/AGENT_CATALOGUE.md", "docs/AGENT_NUMBER_MAP.md", "docs/USER_GUIDE.md", "docs/DOCUMENTATION_REVIEW.md", "processes/OPERATING_RUNBOOKS.md",
             "docs/FRAMEWORK_GUIDE.md", "docs/IMPROVEMENT_IMPLEMENTATION.md", "AGENTS.md",
             "ARCHITECTURE.md", "GOVERNANCE.md", "CFO-ORCHESTRATOR.md", "INITIATOR.md", "DEPLOYMENT.md",
             "SECURITY.md", "DATA-RETENTION.md", "MODEL-POLICY.md", "docs/DECISIONS.md", "docs/REPOSITORY_MAP.md",
             "processes/DISCOVERY_GATES.md", "processes/WF_CATALOGUE.md", "processes/SOP_PAYMENT_CONTROL.md",
             "processes/SOP_VARIANCE_AND_TRIGGER.md", "processes/SOP_EA_TRL_ASSESSMENT.md",
             "processes/SOP_FRAMEWORK_IMPROVEMENT.md", "CHANGELOG.md"]


def inline(t: str) -> str:
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<u>\1</u>", t)  # links shown, not followed


def md_to_html(md: str) -> str:
    """Small Markdown subset: headings, tables, lists, code fences, hr, paragraphs.
    ponytail: hand-rolled subset; swap for a real renderer if docs start using nested lists or images."""
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j])) + "</pre>")
            i = j + 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            out.append("<div class=scroll><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head)
                       + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r)
                                                         + "</tr>" for r in body) + "</tbody></table></div>")
            continue
        m = re.match(r"^(#{1,4}) (.*)", ln)
        if m:
            n = len(m.group(1)) + 1
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
        elif re.match(r"^\s*([-*]|\d+\.) ", ln):
            tag = "ol" if re.match(r"^\s*\d+\.", ln) else "ul"
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.) ", lines[i]):
                items.append("<li>" + inline(re.sub(r"^\s*([-*]|\d+\.) ", "", lines[i])) + "</li>")
                i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue
        elif ln.strip() == "---":
            out.append("<hr>")
        elif ln.strip():
            out.append(f"<p>{inline(ln)}</p>")
        i += 1
    return "\n".join(out)


def read_csv(path: Path) -> tuple[list[str], list[list[str]]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def build() -> str:
    registers = []
    for rel, (title, group, owner, purpose, link) in REGISTERS.items():
        cols, rows = read_csv(ROOT / rel)
        enums, required = {}, {cols[0]}
        any_of = []
        if "primary_ai_pair" in cols:
            required |= {"pair_owner_role", "name", "primary_ai_pair"}
            any_of = ["employee_id", "email", "mobile"]
        schema_rel = SCHEMA_FOR.get(rel)
        if schema_rel:
            schema = json.loads((ROOT / schema_rel).read_text(encoding="utf-8"))
            required |= set(schema.get("required", [])) & set(cols)
            enums = {k: [x for x in v["enum"] if x is not None]
                     for k, v in schema["properties"].items() if "enum" in v and k in cols}
        for k, v in EXTRA_ENUMS.items():
            if k in cols and k not in enums:
                enums[k] = v
        registers.append({"id": rel, "title": title, "group": group, "owner": owner, "purpose": purpose,
                          "link": link, "schema": schema_rel, "columns": cols, "rows": rows,
                          "required": sorted(required), "anyOf": any_of, "enums": enums})
    docs = [{"id": rel, "title": (ROOT / rel).read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip(),
             "html": md_to_html((ROOT / rel).read_text(encoding="utf-8"))} for rel in INFO_DOCS]
    data = {"registers": registers, "docs": docs,
            "policy": json.loads((ROOT / "config/policy_settings.json").read_text(encoding="utf-8"))}
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    stamp = hashlib.sha256(payload.encode()).hexdigest()[:12]
    return TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/null", payload).replace("{{BUILD}}", stamp)


def main(argv: list[str]) -> int:
    content = build()
    if "--check" in argv:
        ok = OUT.is_file() and OUT.read_text(encoding="utf-8") == content
        print("Register canvas is in sync." if ok else "Register canvas is stale; re-run without --check.")
        return 0 if ok else 1
    OUT.write_text(content, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
