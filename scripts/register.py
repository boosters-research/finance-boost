#!/usr/bin/env python3
"""Keep the framework's CSV registers: check them, add rows, correct rows, refuse duplicates.

Every register is described in templates/registers/registers.json. Agents write only through
this script, so a row is checked before it lands and a duplicate never does.

Usage:
  python scripts/register.py init <workspace_dir>                       copy every template into <workspace_dir>/08_operations/registers
  python scripts/register.py check [<name> <file>]                      check one file, or every template and seed
  python scripts/register.py append <name> <file> <row.json>            add one row; refused if invalid or a duplicate
  python scripts/register.py correct <name> <file> <row.json> <by> <reason>   replace the row with the same key; the old row goes to the change log
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "templates/registers/registers.json").read_text(encoding="utf-8"))["registers"]
CHANGE_LOG = "register-change-log"


def spec(name: str) -> dict:
    if name not in MANIFEST:
        sys.exit(f"Unknown register {name!r}. Known: {', '.join(sorted(MANIFEST))}")
    s = dict(MANIFEST[name])
    enums = dict(s.get("enums", {}))
    if "contract" in s:
        props = json.loads((ROOT / f"contracts/{s['contract']}.schema.json").read_text(encoding="utf-8"))["properties"]
        enums = {k: v["enum"] for k, v in props.items() if "enum" in v} | enums
    s["enums"] = enums
    return s


def norm(v: str) -> str:
    return re.sub(r"\s+", " ", (v or "").strip()).casefold()


def row_hash(row: dict, header: list[str]) -> str:
    return hashlib.sha256(json.dumps([row.get(h, "") for h in header], ensure_ascii=False).encode()).hexdigest()


def read(path: Path) -> tuple[list[str], list[dict]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames or []), list(r)


def bad_value(kind: str, v: str) -> bool:
    try:
        {"date": date.fromisoformat, "datetime": lambda x: datetime.fromisoformat(x.replace("Z", "+00:00")),
         "number": lambda x: float(x.replace(",", "").rstrip("%")), "int": int}[kind](v)
        return False
    except ValueError:
        return True


def problems(name: str, header: list[str], rows: list[dict]) -> list[str]:
    """Everything wrong with a register's content. Line numbers count the header as line 1."""
    s = spec(name)
    template = next(csv.reader((ROOT / s["file"]).open(encoding="utf-8-sig")))
    if header != template:
        return [f"header differs from {s['file']}"]
    errs, seen, prev = [], {}, ""
    for i, row in enumerate(rows, start=2):
        for col in s.get("required", []):
            if not (row.get(col) or "").strip():
                errs.append(f"line {i}: {col} is empty")
        for col, kind in s.get("types", {}).items():
            if (row.get(col) or "").strip() and bad_value(kind, row[col].strip()):
                errs.append(f"line {i}: {col} is not a {kind}")
        for col, allowed in s["enums"].items():
            v = (row.get(col) or "").strip()
            if col in row and v and v not in [a for a in allowed if a is not None]:
                errs.append(f"line {i}: {col}={v!r} not one of {', '.join(a for a in allowed if a)}")
        for cols in [s["key"], *s.get("unique", [])]:
            vals = tuple(norm(row.get(c, "")) for c in cols)
            if not any(vals):
                continue
            k = (tuple(cols), vals)
            if k in seen:
                errs.append(f"line {i}: duplicate of line {seen[k]} on {' + '.join(cols)}")
            else:
                seen[k] = i
        if s.get("chain"):
            if row.get(s["chain"], "") != prev:
                errs.append(f"line {i}: {s['chain']} breaks the hash chain")
            prev = row_hash(row, header)
    return errs


def write(path: Path, header: list[str], rows: list[dict]) -> None:
    """Write to a temporary file and rename it over the register, so a crash never leaves half a file."""
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


def append(name: str, path: Path, row: dict) -> list[str]:
    s = spec(name)
    header, rows = read(path)
    unknown = set(row) - set(header)
    if unknown:
        return [f"unknown columns: {', '.join(sorted(unknown))}"]
    row = {h: str(row.get(h, "") if row.get(h) is not None else "") for h in header}
    if s.get("chain"):
        row[s["chain"]] = row_hash(rows[-1], header) if rows else ""
    errs = problems(name, header, rows + [row])
    if errs:
        return errs
    write(path, header, rows + [row])
    return []


def correct(name: str, path: Path, row: dict, by: str, reason: str) -> list[str]:
    s = spec(name)
    if s.get("append_only"):
        return [f"{name} is append-only; add a new row instead of correcting one"]
    header, rows = read(path)
    key = tuple(norm(str(row.get(c, ""))) for c in s["key"])
    hits = [i for i, r in enumerate(rows) if tuple(norm(r.get(c, "")) for c in s["key"]) == key]
    if not hits:
        return [f"no row with {' + '.join(s['key'])} = {', '.join(key)}"]
    old = rows[hits[0]]
    new = {h: str(row.get(h, old.get(h, "")) or "") for h in header}
    errs = problems(name, header, rows[:hits[0]] + [new] + rows[hits[0] + 1:])
    if errs:
        return errs
    log = path.parent / Path(MANIFEST[CHANGE_LOG]["file"]).name
    if not log.exists():
        shutil.copyfile(ROOT / MANIFEST[CHANGE_LOG]["file"], log)
    _, logged = read(log)
    entry = {"change_id": f"RC-{len(logged) + 1:06d}", "register": name, "row_key": "|".join(old[c] for c in s["key"]),
             "old_row": json.dumps(old, ensure_ascii=False), "new_row": json.dumps(new, ensure_ascii=False),
             "changed_by": by, "changed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "reason": reason}
    errs = append(CHANGE_LOG, log, entry)
    if errs:
        return errs
    rows[hits[0]] = new
    write(path, header, rows)
    return []


def check_all() -> list[str]:
    errs = []
    on_disk = {p.relative_to(ROOT).as_posix() for p in (ROOT / "templates/registers").glob("*.csv")}
    listed = {s["file"] for s in MANIFEST.values()}
    errs += [f"{f}: template not in registers.json" for f in sorted(on_disk - listed)]
    for name, s in MANIFEST.items():
        for f in [s["file"], *s.get("also", [])]:
            if not (ROOT / f).is_file():
                errs.append(f"{f}: missing")
                continue
            errs += [f"{f}: {e}" for e in problems(name, *read(ROOT / f))]
    return errs


def init(workspace: Path) -> Path:
    out = workspace / "08_operations/registers"
    out.mkdir(parents=True, exist_ok=True)
    for s in MANIFEST.values():
        dest = out / Path(s["file"]).name
        if not dest.exists():
            shutil.copyfile(ROOT / s["file"], dest)
    return out


def main(argv: list[str]) -> int:
    cmd, args = (argv[0], argv[1:]) if argv else ("", [])
    if cmd == "init" and len(args) == 1:
        print(f"Registers ready in {init(Path(args[0]))}")
        return 0
    if cmd == "check" and len(args) in (0, 2):
        errs = check_all() if not args else problems(args[0], *read(Path(args[1])))
    elif cmd == "append" and len(args) == 3:
        errs = append(args[0], Path(args[1]), json.loads(Path(args[2]).read_text(encoding="utf-8")))
    elif cmd == "correct" and len(args) == 5:
        errs = correct(args[0], Path(args[1]), json.loads(Path(args[2]).read_text(encoding="utf-8")), args[3], args[4])
    else:
        print(__doc__)
        return 2
    print("\n".join(errs) or "OK")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
