#!/usr/bin/env python3
"""Build the machine-readable EA-TRL instrument and intake form from the Improvement Plan.

Source documents (read-only, never modified):
  Improvement Suggestion/02_EA-TRL_Maturity_Audit_and_Scoring.md  (EA-TRL-001)
  Improvement Suggestion/04_Intake_Form.md                         (EA-TRL-002)

Outputs (deterministic, provenance-stamped with the SHA-256 of each source):
  maturity/instrument/ea_trl_v1.json   ASM-45 instrument + ASM-46 items + ASM-52 cap rules
  maturity/intake/intake_form_v1.json  122 intake fields + 114/114 capture matrix

Usage: python scripts/build_maturity_instrument.py [--check]
  --check  exit 1 if the committed JSON differs from what the sources produce.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "Improvement Suggestion"
AUDIT_DOC = SRC_DIR / "02_EA-TRL_Maturity_Audit_and_Scoring.md"
INTAKE_DOC = SRC_DIR / "04_Intake_Form.md"
OUT_INSTRUMENT = ROOT / "maturity/instrument/ea_trl_v1.json"
OUT_INTAKE = ROOT / "maturity/intake/intake_form_v1.json"

DIMENSIONS = [
    # code, name, weight  (Part B of EA-TRL-001)
    ("STR", "Strategy & Leadership", 0.07),
    ("GRC", "Governance, Risk & Compliance", 0.11),
    ("DAT", "Data Readiness & Lineage", 0.10),
    ("PLT", "Platform & Architecture", 0.10),
    ("MAL", "Agent & Model Engineering", 0.10),
    ("APR", "AI-Pair Operating Model", 0.14),
    ("SEC", "Security & Identity", 0.10),
    ("ETH", "Safety, Ethics & Trust", 0.07),
    ("TAL", "Talent, Skills & Culture", 0.06),
    ("VAL", "Delivery & Value Realization", 0.06),
    ("OBS", "Observability & Assurance", 0.06),
    ("ECO", "Ecosystem, Interop & Supply Chain", 0.03),
]

LEVEL_NAMES = {
    1: "Latent", 2: "Exploring", 3: "Piloting", 4: "Standardizing", 5: "Operating",
    6: "Assured", 7: "Scaling", 8: "Adaptive", 9: "Transformational", 10: "Frontier",
}

# Part D3: lower bound of the composite score for each band.
BAND_LOWER_BOUNDS = {1: 0, 2: 12, 3: 24, 4: 36, 5: 48, 6: 60, 7: 71, 8: 81, 9: 90, 10: 96}

# Part D4: hard caps. A failed gate can never be averaged away.
CAP_RULES = [
    ("CAP-01", ["GRC-01"], 2, "No AI inventory: you cannot govern what you cannot see"),
    ("CAP-02", ["APR-01", "APR-02"], 3, "Orphan automation or no autonomy level violates the AI-pair mandate"),
    ("CAP-03", ["APR-04"], 4, "No human-in-the-loop on irreversible actions: unacceptable blast radius"),
    ("CAP-04", ["MAL-02"], 4, "No evaluation harness: quality is unmeasured"),
    ("CAP-05", ["SEC-01"], 5, "No agent identity: no attributable actor"),
    ("CAP-06", ["GRC-08"], 5, "No incident process: cannot contain failure"),
    ("CAP-07", ["OBS-01"], 5, "No tracing: no audit trail"),
    ("CAP-08", ["SEC-06"], 6, "No supply-chain attestation: untrusted components"),
    ("CAP-09", ["OBS-07"], 7, "No sealed benchmark or independent assessor: cannot trust self-reported results"),
    ("CAP-10", ["MAL-10"], 7, "Self-improvement without isolation: model collapse or reward hacking risk"),
]

ITEM_ROW = re.compile(r"^\|\s*([A-Z]{3}-\d{2})\s*\|\s*L(\d+)\s*·\s*([GMS])\s*\|(.*)\|\s*$")
FIELD_ROW = re.compile(r"^\|\s*([A-M]-\d{2})\s*\|(.*)\|\s*$")
CAPTURE_ROW = re.compile(r"^\|\s*([A-Z]{3}-\d{2})\s*\|\s*([^|]+?)\s*\|\s*([EQ])\s*\|\s*$")
SECTION_HDR = re.compile(r"^## \d+\. Section ([A-M]) — (.+?) \((\d+) fields, Owner: ([A-Z]+)\)")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cells(rest: str) -> list[str]:
    return [c.strip() for c in rest.split("|")]


def build_instrument() -> dict:
    text = AUDIT_DOC.read_text(encoding="utf-8")
    items = []
    for line in text.splitlines():
        m = ITEM_ROW.match(line)
        if not m:
            continue
        item_id, lvl, typ, rest = m.groups()
        check, evidence, criterion = cells(rest)
        items.append({
            "item_id": item_id,
            "dimension": item_id[:3],
            "min_level": int(lvl),
            "item_type": typ,
            "text": check.replace("*", ""),
            "evidence_spec": evidence,
            "pass_criterion": criterion,
            "weight": 2 if typ in ("G", "M") else 1,
        })
    counts = {code: sum(1 for i in items if i["dimension"] == code) for code, _, _ in DIMENSIONS}
    return {
        "instrument_id": "EA-TRL",
        "asm_entity": "ASM-45",
        "version": "1.0.0",
        "status": "baselined",
        "source": {
            "document_id": "EA-TRL-001",
            "path": AUDIT_DOC.relative_to(ROOT).as_posix(),
            "sha256": sha256(AUDIT_DOC),
        },
        "dimensions": [
            {"code": c, "name": n, "weight": w, "item_count": counts[c]} for c, n, w in DIMENSIONS
        ],
        "level_names": {str(k): v for k, v in LEVEL_NAMES.items()},
        "band_lower_bounds": {str(k): v for k, v in BAND_LOWER_BOUNDS.items()},
        "rubric": {
            "0": "Absent", "1": "Initial", "2": "Defined", "3": "Managed", "4": "Optimized",
            "pass_threshold_for_G_and_M": 3,
        },
        "criteria_rule": {
            "description": "Max n where all M/G items with min_level <= n pass AND every dimension score >= 8*(n-1)",
            "dimension_floor_per_level": 8,
        },
        "cap_rules": [
            {"rule_id": r, "asm_entity": "ASM-52", "item_ids": ids, "condition": "any_item_fails",
             "cap_level": cap, "rationale": why}
            for r, ids, cap, why in CAP_RULES
        ],
        "pair_coverage_rules": [
            {"min_pc": 1.0, "cap_level": None, "consequence": "Eligible for L4+"},
            {"min_pc": 0.95, "cap_level": 3, "consequence": "Cap at L3, remediation plan required"},
            {"min_pc": 0.0, "cap_level": 2, "consequence": "Cap at L2, escalation to steering committee"},
        ],
        "autonomy": {
            "scale": {
                "A0": "suggest-only", "A1": "act-with-approval", "A2": "act-with-notification",
                "A3": "act-within-policy", "A4": "supervised autonomy with sampling",
                "A5": "bounded full autonomy (requires EA-TRL 8+)",
            },
            "risk_weights": {"regulatory_tier": 0.30, "irreversibility": 0.25, "data_sensitivity": 0.20,
                             "blast_radius": 0.15, "novelty": 0.10},
            "ceiling_bands": [
                {"r_below": 1.5, "max_autonomy": "A4"},
                {"r_below": 2.5, "max_autonomy": "A3"},
                {"r_below": 3.2, "max_autonomy": "A2"},
                {"r_at_most": 3.7, "max_autonomy": "A1"},
                {"r_above": 3.7, "max_autonomy": "A0"},
            ],
            "boundary_rule": "A risk score exactly on a band edge takes the stricter (lower) autonomy.",
            "above_ceiling_cap_level": 4,
        },
        "certification": [
            {"levels": [1, 2], "certifier": "Self-assessment", "extra": "None"},
            {"levels": [3, 4], "certifier": "Internal audit", "extra": "Evidence sampled >= 20%"},
            {"levels": [5, 6], "certifier": "Independent assessor", "extra": "kappa >= 0.7, K >= 0.9"},
            {"levels": [7, 8], "certifier": "Accredited external body", "extra": "Sealed benchmarks, on-site"},
            {"levels": [9, 10], "certifier": "Peer review + regulator engagement", "extra": "Published case evidence"},
        ],
        "reassessment_cadence": {"1-4": "quarterly", "5-6": "semi-annual", "7-10": "annual + triggered"},
        "items": items,
    }


def build_intake() -> dict:
    text = INTAKE_DOC.read_text(encoding="utf-8")
    sections, fields, capture = [], [], []
    current = None
    in_capture = False
    for line in text.splitlines():
        if line.startswith("## 19. Capture Matrix"):
            in_capture = True
        elif line.startswith("## 20."):
            in_capture = False
        s = SECTION_HDR.match(line)
        if s:
            letter, name, n, owner = s.groups()
            current = letter
            sections.append({"section": letter, "name": name, "declared_fields": int(n), "owner": owner})
            continue
        if in_capture:
            c = CAPTURE_ROW.match(line)
            if c:
                item, by, method = c.groups()
                capture.append({
                    "item_id": item,
                    "captured_by": [x.strip() for x in by.split("·")],
                    "method": method,
                })
            continue
        f = FIELD_ROW.match(line)
        if f and current and f.group(1)[0] == current:
            question, ftype, req, satisfies, owner = cells(f.group(2))
            fields.append({
                "field_id": f.group(1),
                "section": current,
                "question": question,
                "type": ftype,
                "required": req.lower() == "yes",
                "satisfies": [x.strip() for x in satisfies.split("·")],
                "owner": owner,
            })
    return {
        "form_id": "EA-TRL-002",
        "instrument_ref": "ASM-45 EA-TRL v1.0.0",
        "version": "1.0.0",
        "source": {"path": INTAKE_DOC.relative_to(ROOT).as_posix(), "sha256": sha256(INTAKE_DOC)},
        "reason_codes": {"NA": "not applicable (excluded, weight renormalised)", "NC": "not collected (scores 0)",
                         "RE": "restricted / cannot share (scores 0)", "PD": "pending delivery (scores 0)",
                         "NR": "non-response at deadline (scores 0)"},
        "limits": {"free_text_max_chars": 280, "upload_max_mb": 25,
                   "upload_types": ["PDF", "CSV", "XLSX", "JSON", "YAML"], "max_fields_per_role": 18},
        "touchpoints": ["T0 discovery (automated)", "T1 submission (async form)",
                        "T2 attestation (one 30-minute meeting)", "T3 exception (async, max 2 items)"],
        "sections": sections,
        "fields": fields,
        "capture_matrix": capture,
    }


def dump(obj: dict) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def main(argv: list[str]) -> int:
    check = "--check" in argv
    outputs = {OUT_INSTRUMENT: dump(build_instrument()), OUT_INTAKE: dump(build_intake())}
    stale = []
    for path, content in outputs.items():
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(path.relative_to(ROOT).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT).as_posix()}")
    if stale:
        print("Out of date (re-run without --check): " + ", ".join(stale))
        return 1
    if check:
        print("Maturity instrument and intake form are in sync with the Improvement Plan.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
