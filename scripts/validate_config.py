#!/usr/bin/env python3
"""Validate configuration files: YAML syntax, structure against config/schema/, and cross-checks.

Usage: python scripts/validate_config.py config/org.example.yaml [config/roles.example.yaml ...]
Needs PyYAML and jsonschema (scripts/requirements-dev.txt). Without them only a text check runs.
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KINDS = {"tenant": "org", "roles": "roles", "runtime": "runtime"}


def cross_checks(kind: str, data: dict) -> list[str]:
    errs = []
    if kind == "org":
        ids = [e["entity_id"] for e in data["entities"]]
        errs += [f"entity_id {i} is used twice" for i in set(ids) if ids.count(i) > 1]
        for e in data["entities"]:
            fy = e["financial_year"]
            for side in ("start", "end"):
                try:
                    date(2024, fy[f"{side}_month"], fy[f"{side}_day"])  # leap year, so 29 February is allowed
                except ValueError:
                    errs.append(f"{e['entity_id']}: {side} of financial year is not a real date")
        for key in ("doa_policy", "autonomy_policy"):
            if not (ROOT / data["governance"][key]).is_file():
                errs.append(f"governance.{key}: {data['governance'][key]} does not exist")
        countries = set(data["tenant"]["operating_countries"])
        errs += [f"{e['entity_id']}: country {e['country']} is not in operating_countries" for e in data["entities"] if e["country"] not in countries]
    if kind == "roles":
        names = [r["role"] for r in data["roles"]]
        errs += [f"role {n} is listed twice" for n in set(names) if names.count(n) > 1]
    if kind == "runtime" and not (ROOT / data["providers"]["routing_policy"]).is_file():
        errs.append(f"providers.routing_policy: {data['providers']['routing_policy']} does not exist")
    return errs


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    try:
        import jsonschema
        import yaml
    except ImportError:
        print("PyYAML or jsonschema is not installed; only a text check ran. Install scripts/requirements-dev.txt.")
        return [f"missing section {k}:" for k in ("tenant", "group", "entities", "governance") if f"{k}:" not in text] if "tenant:" in text else []
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        return [f"YAML error: {exc}"]
    kind = next((v for k, v in KINDS.items() if isinstance(data, dict) and k in data), None)
    if kind is None:
        return ["unknown configuration file: expected a tenant, roles or runtime section"]
    schema = json.loads((ROOT / f"config/schema/{kind}.schema.json").read_text(encoding="utf-8"))
    errs = [f"{'.'.join(map(str, e.absolute_path)) or '(top)'}: {e.message}"
            for e in jsonschema.Draft202012Validator(schema).iter_errors(data)]
    return errs or cross_checks(kind, data)


def main(paths: list[str]) -> int:
    if not paths:
        print(__doc__)
        return 2
    failed = 0
    for p in map(Path, paths):
        if not p.is_file():
            print(f"{p}: not found")
            failed += 1
            continue
        errs = check(p)
        print(f"{p}: " + ("valid" if not errs else "\n  " + "\n  ".join(errs)))
        failed += bool(errs)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
