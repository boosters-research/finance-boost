#!/usr/bin/env python3
"""Check a JSON record against a framework contract, including rules JSON Schema cannot express.

Usage: py scripts/validate_record.py payment record.json
Uses the jsonschema package (scripts/requirements-dev.txt) when installed, including date formats.
Without it, a built-in checker covers the keywords these contracts use, but not formats.
"""
from __future__ import annotations

import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

CONTRACTS = Path(__file__).resolve().parents[1] / "contracts"
KINDS = {"object": dict, "array": list, "string": str, "number": (int, float), "integer": int, "null": type(None), "boolean": bool}


def schema_errors(schema: dict, value, path: str = "$") -> list[str]:
    """Checks the JSON Schema keywords these contracts use. Formats are not checked."""
    errs, t = [], schema.get("type")
    if "if" in schema and not schema_errors(schema["if"], value):
        errs += schema_errors(schema.get("then", {}), value, path)
    if t and not any(isinstance(value, KINDS[k]) and (k == "boolean" or not isinstance(value, bool))
                     for k in ([t] if isinstance(t, str) else t)):
        return [f"{path}: wrong type"]
    if "const" in schema and value != schema["const"]:
        errs.append(f"{path}: must be {schema['const']}")
    if "enum" in schema and value not in schema["enum"]:
        errs.append(f"{path}: not allowed")
    if isinstance(value, dict):
        errs += [f"{path}.{k}: missing" for k in schema.get("required", []) if k not in value]
        for k, s in schema.get("properties", {}).items():
            if k in value:
                errs += schema_errors(s, value[k], f"{path}.{k}")
    elif isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errs.append(f"{path}: too few")
        for i, v in enumerate(value):
            errs += schema_errors(schema.get("items", {}), v, f"{path}[{i}]")
    elif isinstance(value, str):
        if not schema.get("minLength", 0) <= len(value) <= schema.get("maxLength", 10**9):
            errs.append(f"{path}: length")
        if not re.search(schema.get("pattern", ""), value):
            errs.append(f"{path}: pattern")
    elif isinstance(value, (int, float)) and not isinstance(value, bool):
        if not schema.get("minimum", value) <= value <= schema.get("maximum", value) or value <= schema.get("exclusiveMinimum", value - 1):
            errs.append(f"{path}: range")
    return errs


def _decimal(value: str) -> Decimal:
    return Decimal(value or "0")


def rules(contract: str, record: dict) -> list[str]:
    """Checks that compare fields, which JSON Schema cannot express."""
    errs = []
    if contract == "improvement_change" and "separation" in record:
        s = record["separation"]
        if s["generator_model_id"].strip().lower() in {j.strip().lower() for j in s["judge_model_ids"]}:
            errs.append("$.separation: the generator model cannot judge its own change")
    if contract == "journal":
        totals: dict[str, Decimal] = {}
        for line in record["lines"]:
            dr, cr = _decimal(line["debit"]), _decimal(line["credit"])
            if dr < 0 or cr < 0 or (dr and cr) or not (dr or cr):
                errs.append(f"$.lines[{line['line_no']}]: needs one positive debit or credit")
            totals[line["currency"]] = totals.get(line["currency"], Decimal(0)) + dr - cr
        errs += [f"$.lines: debits and credits differ by {v} {c}" for c, v in totals.items() if v]
    if contract == "invoice":
        if _decimal(record["net_amount"]) + _decimal(record["tax_amount"]) != _decimal(record["total_amount"]):
            errs.append("$.total_amount: must equal net_amount plus tax_amount")
        if record["due_date"] < record["invoice_date"]:
            errs.append("$.due_date: is before the invoice date")
    if contract == "payment" and _decimal(record["amount"]) <= 0:
        errs.append("$.amount: must be more than zero")
    if contract == "bank_transaction" and _decimal(record["amount"]) == 0:
        errs.append("$.amount: cannot be zero")
    return errs


def validate(contract: str, record: dict) -> list[str]:
    schema = json.loads((CONTRACTS / f"{contract}.schema.json").read_text(encoding="utf-8"))
    try:
        import jsonschema
        checker = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
        errs = [f"$.{'.'.join(map(str, e.absolute_path))}: {e.message}".replace("$.:", "$:") for e in checker.iter_errors(record)]
    except ImportError:
        errs = schema_errors(schema, record)
    return errs or rules(contract, record)


if __name__ == "__main__":
    names = sorted(p.name[:-12] for p in CONTRACTS.glob("*.schema.json"))
    if len(sys.argv) != 3 or sys.argv[1] not in names:
        sys.exit(f"{__doc__}\nContracts: {', '.join(names)}")
    problems = validate(sys.argv[1], json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")))
    print("\n".join(problems) or "Valid.")
    sys.exit(bool(problems))
