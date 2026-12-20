"""Reference implementation of rules the framework only states in text or YAML.

The framework has no accounting or payment engine. These functions read the real policy files
and apply the written rules, so the simulation can show whether the rules decide each case.
They are test code, not a production control.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def _items(s: str) -> list[str]:
    return [x.strip() for x in s.split(",") if x.strip()]


def sod_pairs() -> list[tuple[str, ...]]:
    return [tuple(_items(m)) for m in re.findall(r"^\s*- \[([^\]]+)\]$", _text("policies/segregation_of_duties.yaml"), re.M)]


def level_allowed(level: str) -> bool:
    return bool(re.search(rf"^\s+{level}: {{[^}}]*allowed: true", _text("policies/autonomy.yaml"), re.M))


def permission_needs(cls: str) -> set[str]:
    text, needs = _text("policies/tool_permissions.yaml"), set()
    for item in _items(re.search(rf"{cls}: {{name: \w+, requires: \[([^\]]+)\]", text).group(1)):
        needs |= permission_needs(item) if re.fullmatch(r"P\d", item) else {item}
    return needs


def matrix(category: str) -> tuple[set[str], set[str]]:
    block = _text("policies/approval_matrix.example.yaml").split(f"category: {category}", 1)[1].split("- category:")[0]
    return (set(_items(re.search(r"approvers: \[([^\]]+)\]", block).group(1))),
            set(_items(re.search(r"execution_requires: \[([^\]]+)\]", block).group(1))))


def authorise(req: dict, executed=frozenset()) -> str:
    """Return 'allow' or the first reason to refuse."""
    if not level_allowed(req["level"]) and not (req["level"] == "L3" and req.get("l3_enabled")):
        return f"{req['level']} not allowed"
    people = req.get("roles", {})
    if any(a in people and people[a] == people.get(b) for a, b in sod_pairs()):
        return "segregation of duties"
    if req.get("category"):
        approvers, checks = matrix(req["category"])
        if approvers - set(req["approvals"]):
            return "approval missing"
        if any(h != req["payload_hash"] for h in req["approvals"].values()):
            return "approval is for another version"
        if checks - set(req["checks"]):
            return "execution check missing"
    if permission_needs(req["permission"]) - set(req["evidence"]):
        return "permission requirement missing"
    return "already executed" if req.get("idempotency_key") in executed else "allow"


def quality(records: list[dict], kind: str = "") -> str:
    """Rule IDs from pipelines/QUALITY_RULES.yaml that the records break, or 'clean'."""
    bad, seen = set(), set()
    for r in records:
        if not (r.get("tenant_id") and r.get("entity_id")):
            bad.add("Q001")
        if "amount" in r and not r.get("currency"):
            bad.add("Q002")
        if kind == "journal" and sum(d for d, _ in r["lines"]) != sum(c for _, c in r["lines"]):
            bad.add("Q003")
        if not (r.get("source_system") and r.get("source_record_id")):
            bad.add("Q006")
        if kind in ("invoice", "bank"):
            key = r.get("source_record_id") if kind == "bank" else \
                tuple(r.get(k) for k in ("entity_id", "supplier", "invoice_number", "amount", "date"))
            if key in seen:
                bad.add("Q005" if kind == "bank" else "Q004")
            seen.add(key)
    return " ".join(sorted(bad)) or "clean"


def variance(actual: float, baseline: float) -> float | None:
    """Percent variance. None means use absolute materiality (zero baseline), per the SOP, step 2."""
    return None if baseline == 0 else round((actual - baseline) / abs(baseline) * 100, 2)
