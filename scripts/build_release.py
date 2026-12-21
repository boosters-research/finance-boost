#!/usr/bin/env python3
"""Build a Finance Boost release into dist/. The release process is docs/RELEASE_PROCESS.md.

Usage:
  python scripts/build_release.py check      gates: version agrees everywhere, tree clean, all tests and checks pass
  python scripts/build_release.py archives   dist/finance-boost-<version>.zip and .tar.gz (tracked files only)
  python scripts/build_release.py exe        dist/fb-<version>-<os>[.exe], a standalone executable (needs PyInstaller)
  python scripts/build_release.py sums       dist/SHA256SUMS for every file in dist/
  python scripts/build_release.py notes      print this version's CHANGELOG section (the release notes)
"""
from __future__ import annotations

import hashlib
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def run(*cmd: str) -> str:
    return subprocess.run(cmd, cwd=ROOT, check=True, capture_output=True, text=True).stdout


def notes() -> str:
    m = re.search(rf"^## {re.escape(VERSION)} .*?(?=^## |\Z)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M | re.S)
    if not m:
        raise SystemExit(f"CHANGELOG.md has no section for {VERSION}")
    return m.group(0).strip()


def check() -> list[str]:
    errs = []
    if not re.fullmatch(r"\d+\.\d+\.\d+", VERSION):
        errs.append(f"VERSION {VERSION!r} is not MAJOR.MINOR.PATCH")
    fb = (ROOT / "scripts/fb.py").read_text(encoding="utf-8")
    if f'VERSION = "{VERSION}"' not in fb:
        errs.append("scripts/fb.py VERSION differs from VERSION")
    notes()
    if run("git", "status", "--porcelain").strip():
        errs.append("working tree has uncommitted changes")
    for cmd in (["tests/run_tests.py"], ["scripts/register.py", "check"], ["scripts/validate_repository.py"],
                ["simulation/run_simulation.py"]):
        r = subprocess.run([sys.executable, *cmd], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            errs.append(f"{' '.join(cmd)} failed:\n{(r.stdout + r.stderr)[-2000:]}")
    if run("git", "status", "--porcelain").strip():
        errs.append("the checks changed tracked files (re-run the builders and commit): " + run("git", "status", "--porcelain"))
    return errs


def archives() -> list[Path]:
    DIST.mkdir(exist_ok=True)
    out = []
    for fmt in ("zip", "tar.gz"):
        path = DIST / f"finance-boost-{VERSION}.{fmt}"
        run("git", "archive", f"--format={fmt}", f"--prefix=finance-boost-{VERSION}/", "-o", str(path), "HEAD")
        out.append(path)
    return out


def exe() -> Path:
    DIST.mkdir(exist_ok=True)
    name = f"fb-{VERSION}-{platform.system().lower()}-{platform.machine().lower()}"
    subprocess.run([sys.executable, "-m", "PyInstaller", "--onefile", "--clean", "--noconfirm", "--name", name,
                    "--distpath", str(DIST), "--workpath", str(ROOT / "build"), "--specpath", str(ROOT / "build"),
                    str(ROOT / "scripts/fb.py")], cwd=ROOT, check=True)
    shutil.rmtree(ROOT / "build", ignore_errors=True)
    return next(DIST.glob(name + "*"))


def sums() -> Path:
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in sorted(DIST.iterdir())
             if p.is_file() and p.name != "SHA256SUMS"]
    (DIST / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return DIST / "SHA256SUMS"


def main(argv: list[str]) -> int:
    cmd = argv[0] if argv else ""
    if cmd == "check":
        errs = check()
        print("\n".join(errs) or f"Release {VERSION}: all gates pass.")
        return 1 if errs else 0
    if cmd == "notes":
        print(notes())
        return 0
    if cmd in ("archives", "exe", "sums"):
        res = {"archives": archives, "exe": exe, "sums": sums}[cmd]()
        print("\n".join(str(p) for p in (res if isinstance(res, list) else [res])))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
