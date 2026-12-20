#!/usr/bin/env python3
"""Run the pytest-style test functions with the standard library only.

pytest is listed in scripts/requirements-dev.txt and remains the preferred runner
(`python -m pytest tests`). This runner exists so the suite can run on a machine
where dev dependencies are not installed.
"""
import importlib.util
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    passed, failed = 0, []
    for path in sorted(HERE.glob("test_*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for name in sorted(n for n in dir(mod) if n.startswith("test_")):
            fn = getattr(mod, name)
            if not callable(fn):
                continue
            try:
                fn()
                passed += 1
            except Exception:  # noqa: BLE001 - report every failure
                failed.append(f"{path.name}::{name}\n{traceback.format_exc()}")
    for f in failed:
        print("FAIL", f)
    print(f"{passed} passed, {len(failed)} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
