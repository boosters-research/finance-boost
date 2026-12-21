"""Every register is described, checks clean, and refuses duplicates."""
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import register as reg  # noqa: E402

SAMPLE = {"date": "2026-01-31", "datetime": "2026-01-31T10:00:00Z", "number": "1", "int": "1"}


def _row(name, header, tag):
    s = reg.spec(name)
    return {h: next((a for a in s["enums"].get(h, []) if a), None) or SAMPLE.get(s.get("types", {}).get(h)) or f"{h}-{tag}"
            for h in header}


def _fresh(name, d):
    path = Path(d) / Path(reg.MANIFEST[name]["file"]).name
    shutil.copyfile(ROOT / reg.MANIFEST[name]["file"], path)
    return path, reg.read(path)[0]


def test_templates_and_seeds_check_clean():
    assert reg.check_all() == []


def test_every_register_refuses_duplicates():
    with tempfile.TemporaryDirectory() as d:
        for name, s in reg.MANIFEST.items():
            path, header = _fresh(name, d)
            first = _row(name, header, "1")
            assert reg.append(name, path, first) == [], name
            assert reg.append(name, path, first), f"{name}: same row accepted twice"
            for cols in s.get("unique", []):
                other = _row(name, header, "2")
                other.update({c: first[c].upper() + "  " for c in cols})  # case and spacing do not hide a duplicate
                assert any("duplicate" in e for e in reg.append(name, path, other)), f"{name}: {cols}"


def test_bad_values_are_refused():
    with tempfile.TemporaryDirectory() as d:
        path, header = _fresh("compliance-obligation-register", d)
        row = _row("compliance-obligation-register", header, "1")
        assert reg.append("compliance-obligation-register", path, {**row, "due_date": "31/01/2026"})
        assert reg.append("compliance-obligation-register", path, {**row, "category": "WHATEVER"})
        assert reg.append("compliance-obligation-register", path, {**row, "owner": " "})
        assert reg.append("compliance-obligation-register", path, {**row, "extra": "x"})


def test_ledger_hash_chain_is_built_and_verified():
    with tempfile.TemporaryDirectory() as d:
        path, header = _fresh("pair-task-ledger", d)
        for n in "123":
            assert reg.append("pair-task-ledger", path, _row("pair-task-ledger", header, n)) == []
        _, rows = reg.read(path)
        rows[1]["actor_id"] = "edited-in-place"
        reg.write(path, header, rows)
        assert any("hash chain" in e for e in reg.problems("pair-task-ledger", *reg.read(path)))


def test_correction_is_logged_and_append_only_registers_refuse_it():
    with tempfile.TemporaryDirectory() as d:
        path, header = _fresh("risk-register", d)
        row = _row("risk-register", header, "1")
        assert reg.append("risk-register", path, row) == []
        assert reg.correct("risk-register", path, {**row, "status": "closed"}, "cro@example.invalid", "mitigated") == []
        assert reg.read(path)[1][0]["status"] == "closed"
        log = reg.read(Path(d) / "register-change-log.csv")[1]
        assert len(log) == 1 and '"status": "status-1"' in log[0]["old_row"]
        assert reg.correct("risk-register", path, {**row, "risk_id": "nope"}, "x", "y")
        lpath, lheader = _fresh("approval-register", d)
        assert reg.correct("approval-register", lpath, _row("approval-register", lheader, "1"), "x", "y")


def test_init_copies_every_template():
    with tempfile.TemporaryDirectory() as d:
        out = reg.init(Path(d))
        assert {p.name for p in out.glob("*.csv")} == {Path(s["file"]).name for s in reg.MANIFEST.values()}


def test_each_agent_spec_names_the_registers_it_keeps():
    for s in reg.MANIFEST.values():
        spec_file = next((ROOT / "agents").glob(f"{s['agent'].lower()}-*.md"))
        assert f"`{s['file']}`" in spec_file.read_text(encoding="utf-8"), (s["agent"], s["file"])
