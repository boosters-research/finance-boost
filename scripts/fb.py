#!/usr/bin/env python3
"""fb: one command for the Finance Boost tools. The release builds it into a standalone
executable (fb.exe on Windows), so a machine without Python can run the tools.

It runs the scripts of an unpacked framework folder, so the folder's registers, policies
and contracts are always the ones used. The folder is --root, else FINANCE_BOOST_ROOT,
else the current folder or the nearest one above it that holds templates/registers/registers.json.

Usage: fb [--root DIR] <tool> [arguments]      fb --version      fb help
"""
from __future__ import annotations

import os
import runpy
import sys
from pathlib import Path

# The scripts import only the standard library. Importing what they use here makes
# PyInstaller bundle it into the executable.
# tests/test_fb_bundle.py fails if a script or test imports a module missing from this list.
import argparse, ast, contextlib, copy, csv, dataclasses, collections, datetime, decimal, hashlib, html, importlib, io, itertools, json, platform, re, shutil, subprocess, tempfile, traceback, zipfile  # noqa: E401,F401

VERSION = "1.0.1"
TOOLS = {
    "register": ("scripts/register.py", "Check, add and correct register rows; refuse duplicates"),
    "validate-record": ("scripts/validate_record.py", "Check a JSON record against a contract"),
    "validate-config": ("scripts/validate_config.py", "Check a configuration file"),
    "validate-repo": ("scripts/validate_repository.py", "Check the framework's required files"),
    "policy": ("scripts/policy_settings.py", "Show or change the editable policy settings"),
    "onboard-owners": ("scripts/onboard_owners.py", "Make or check the task owner form"),
    "ea-trl-score": ("scripts/ea_trl_scoring.py", "Score an AI maturity assessment"),
    "decision": ("scripts/decision_model.py", "Reproduce a recorded decision"),
    "ingestion-check": ("scripts/ingestion_quality_check.py", "Check a source CSV before ingestion"),
    "build-canvas": ("scripts/build_register_canvas.py", "Rebuild the register canvas"),
    "test": ("tests/run_tests.py", "Run the framework's tests"),
    "simulate": ("simulation/run_simulation.py", "Run the 100-case company simulation"),
}


def find_root(arg: str | None) -> Path | None:
    if arg or os.environ.get("FINANCE_BOOST_ROOT"):
        return Path(arg or os.environ["FINANCE_BOOST_ROOT"]).resolve()
    here = Path.cwd().resolve()
    return next((p for p in (here, *here.parents) if (p / "templates/registers/registers.json").is_file()), None)


def main(argv: list[str]) -> int:
    for stream in (sys.stdout, sys.stderr):  # a console that can't show a character prints ? instead of crashing
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    root = None
    if argv[:1] == ["--root"] and len(argv) > 1:
        root, argv = argv[1], argv[2:]
    if argv[:1] == ["--version"]:
        print(f"fb {VERSION}")
        return 0
    if not argv or argv[0] not in TOOLS:
        print(__doc__ + "\nTools:\n" + "\n".join(f"  {k:16} {v[1]}" for k, v in TOOLS.items()))
        return 0 if argv[:1] in ([], ["help"]) else 2
    base = find_root(root)
    if not base or not (base / TOOLS[argv[0]][0]).is_file():
        print("Framework folder not found. Run fb inside it, or pass --root DIR.", file=sys.stderr)
        return 2
    script = base / TOOLS[argv[0]][0]
    sys.argv = [str(script), *argv[1:]]
    sys.path[:0] = [str(script.parent), str(base / "scripts")]
    try:
        runpy.run_path(str(script), run_name="__main__")
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else (0 if exc.code is None else 1)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
