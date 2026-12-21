"""The standalone fb executable bundles every standard-library module the framework imports.

PyInstaller bundles only what fb.py imports, but fb runs the framework's scripts and tests,
so a module used there and missing from fb.py makes the executable crash (found in 1.0.0).
"""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_fb_imports_every_stdlib_module_the_framework_uses():
    used = set()
    for folder in ("scripts", "tests", "simulation"):
        for p in (ROOT / folder).glob("*.py"):
            for node in ast.walk(ast.parse(p.read_text(encoding="utf-8"))):
                if isinstance(node, ast.Import):
                    used |= {a.name.split(".")[0] for a in node.names}
                elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                    used.add(node.module.split(".")[0])
    stdlib = {m for m in used if m in sys.stdlib_module_names} - {"__future__"}
    fb = (ROOT / "scripts/fb.py").read_text(encoding="utf-8")
    bundled = set()
    for line in re.findall(r"^import ([\w, ]+)", fb, re.M):
        bundled |= {m.strip() for m in line.split(",")}
    bundled |= set(re.findall(r"^from (\w+)", fb, re.M))
    assert stdlib <= bundled, f"add to the import line in scripts/fb.py: {sorted(stdlib - bundled)}"
