"""Owner onboarding: forms fit each size, gaps and separated duties are caught."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import ea_trl_scoring as eng  # noqa: E402
import onboard_owners as ob  # noqa: E402


def _filled(size):
    return [dict(r, name=f"Person {i}", email=f"p{i}@example.invalid") for i, r in enumerate(ob.sheet(size))]


def test_one_person_per_row_covers_every_task_at_every_size():
    for size in ob.SIZES:
        assert ob.check(size, ob.sheet(size))
        assert ob.check(size, _filled(size)) == []
    assert len(ob.sheet("msme")) < len(ob.sheet("enterprise")) == 30


def test_seed_sheet_is_the_generated_blank_form():
    assert eng.load_owners(ROOT / "maturity/seed/owner_onboarding_sheet.csv") == ob.sheet("enterprise", per="sub_department")


def test_same_person_in_separated_roles_needs_an_exception():
    rows = _filled("msme")
    by = {r["sub_department"]: r for r in rows}
    by["Treasury"]["email"] = by["Payables and procurement"]["email"].upper()
    assert len(ob.check("msme", rows)) == 1
    by["Treasury"]["sod_exception_ref"] = "EXC-1"
    assert ob.check("msme", rows) == []
    by["Planning"]["email"] = by["Leadership"]["email"]  # allowed combination
    assert ob.check("msme", rows) == []
