#!/usr/bin/env python3
"""Change the editable policy settings (advanced users: role policy_administrator).

config/policy_settings.json lists what may change and its approved limits. Each change is
validated, written to the policy files that use it, and appended to config/policy_change_log.csv.

ponytail: --by is recorded, not authenticated. Enforce the role in the deployment's identity system.

Usage
  py scripts/policy_settings.py show
  py scripts/policy_settings.py set finance_max.prepare A1 --by "Name" --reason "why"
  py scripts/policy_settings.py apply policy-settings-export.json --by "Name" --reason "why"
  py scripts/policy_settings.py check
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import register

ROOT = Path(__file__).resolve().parents[1]
SETTINGS = "config/policy_settings.json"
LOG = "config/policy_change_log.csv"
OVERLAY = "maturity/policy/ai_pair_finance_overlay.json"


def load(root: Path = ROOT) -> dict:
    return json.loads((root / SETTINGS).read_text(encoding="utf-8"))


def parse(setting: dict, raw) -> str | int:
    """Return the validated value, or raise ValueError."""
    if "options" in setting:
        if raw not in setting["options"]:
            raise ValueError(f"{setting['key']}: {raw!r} is not one of {setting['options']}")
        return raw
    if raw in (None, "", "customer_configured") and setting.get("allow_unset"):
        return "customer_configured"
    if isinstance(raw, bool) or not re.fullmatch(r"\d+", str(raw)):
        raise ValueError(f"{setting['key']}: {raw!r} is not a whole number")
    if not setting["min"] <= int(raw) <= setting["max"]:
        raise ValueError(f"{setting['key']}: {raw} is outside {setting['min']}-{setting['max']}")
    return int(raw)


def _yaml_pattern(setting: dict) -> re.Pattern:
    return re.compile(rf"^(\s+{re.escape(setting['yaml_key'])}: )(\S+)$", re.M)


def check(root: Path = ROOT) -> list[str]:
    """Problems where a policy file disagrees with the settings file."""
    problems = []
    overlay = json.loads((root / OVERLAY).read_text(encoding="utf-8"))
    for s in load(root)["settings"]:
        try:
            parse(s, s["value"])
        except ValueError as exc:
            problems.append(str(exc))
        found = _yaml_pattern(s).findall((root / s["file"]).read_text(encoding="utf-8"))
        if [v for _, v in found] != [str(s["value"])]:
            problems.append(f"{s['key']}: {s['file']} has {[v for _, v in found]}, settings has {s['value']}")
        if s["key"].startswith("finance_max."):
            if overlay["finance_max_autonomy_by_action_class"][s["yaml_key"]] != s["value"]:
                problems.append(f"{s['key']}: overlay disagrees")
    return problems


def change(values: dict, by: str, reason: str, root: Path = ROOT) -> list[dict]:
    """Validate every value first, then write. Nothing is written if one value is invalid."""
    if not by.strip() or not reason.strip():
        raise ValueError("--by and --reason are required")
    if check(root):
        raise ValueError("policy files disagree with the settings file; run check and fix first")
    data = load(root)
    known = {s["key"]: s for s in data["settings"]}
    unknown = set(values) - set(known)
    if unknown:
        raise ValueError(f"not an editable setting: {sorted(unknown)}")
    new = {k: parse(known[k], v) for k, v in values.items()}
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    changes = [{"at": now, "by": by.strip(), "key": k, "old": known[k]["value"], "new": v, "reason": reason.strip()}
               for k, v in new.items() if v != known[k]["value"]]
    if not changes:
        return []
    texts = {OVERLAY: (root / OVERLAY).read_text(encoding="utf-8")}
    overlay = json.loads(texts[OVERLAY])
    for c in changes:
        s = known[c["key"]]
        s["value"] = c["new"]
        text = texts.get(s["file"]) or (root / s["file"]).read_text(encoding="utf-8")
        texts[s["file"]] = _yaml_pattern(s).sub(lambda m, v=c["new"]: f"{m.group(1)}{v}", text)
        if c["key"].startswith("finance_max."):
            overlay["finance_max_autonomy_by_action_class"][s["yaml_key"]] = c["new"]
    texts[OVERLAY] = json.dumps(overlay, indent=2, ensure_ascii=False) + "\n"
    texts[SETTINGS] = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    header, logged = register.read(root / LOG)
    rows = logged + [{k: str(v) for k, v in c.items()} for c in changes]
    errs = register.problems("policy-change-log", header, rows)
    if errs:
        raise ValueError("; ".join(errs))
    register.write(root / LOG, header, rows)
    for rel, text in texts.items():
        (root / rel).write_text(text, encoding="utf-8")
    return changes


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("show")
    sub.add_parser("check")
    for name, extra in (("set", ("key", "value")), ("apply", ("file",))):
        p = sub.add_parser(name)
        for a in extra:
            p.add_argument(a)
        p.add_argument("--by", required=True)
        p.add_argument("--reason", required=True)
    args = ap.parse_args(argv)
    if args.cmd == "show":
        for s in load()["settings"]:
            limit = " | ".join(s["options"]) if "options" in s else f"{s['min']}-{s['max']}"
            print(f"{s['key']} = {s['value']}   (allowed: {limit})")
        return 0
    if args.cmd == "check":
        problems = check()
        print("\n".join(problems) or "Policy settings and policy files agree.")
        return 1 if problems else 0
    try:
        values = {args.key: args.value} if args.cmd == "set" else \
            json.loads(Path(args.file).read_text(encoding="utf-8"))["values"]
        changes = change(values, args.by, args.reason)
    except (ValueError, KeyError, OSError) as exc:
        print(f"Rejected, nothing changed: {exc}")
        return 1
    for c in changes:
        print(f"{c['key']}: {c['old']} -> {c['new']}")
    print(f"{len(changes)} change(s) applied. Rebuild the canvas: py scripts/build_register_canvas.py")
    import ea_trl_scoring as eng
    over = [r["task_id"] for r in eng.load_tasks(ROOT / "maturity/seed/finance_agent_task_inventory.csv")
            if eng.check_task(eng.load_instrument(), eng.load_overlay(), r).above_finance_policy]
    if over:
        print(f"{len(over)} task(s) now exceed the finance maximum and need a lower autonomy level: {', '.join(over)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
