"""Policy settings: files agree, limits hold, rejected changes write nothing."""
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import policy_settings as ps  # noqa: E402

FILES = [ps.SETTINGS, ps.LOG, ps.OVERLAY, "policies/ai_pair.yaml", "policies/improvement_loop.yaml"]


def _copy(tmp):
    for f in FILES:
        (tmp / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / f, tmp / f)


def test_settings_match_policy_files():
    assert ps.check() == []


def test_change_updates_every_file_and_is_logged():
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        _copy(tmp)
        before = len((tmp / ps.LOG).read_text(encoding="utf-8").splitlines())
        ps.change({"finance_max.prepare": "A0", "benefit_review_days": "61"}, "Tester", "test", tmp)
        assert ps.check(tmp) == []
        overlay = json.loads((tmp / ps.OVERLAY).read_text(encoding="utf-8"))
        assert overlay["finance_max_autonomy_by_action_class"]["prepare"] == "A0"
        assert "benefit_review_days: 61" in (tmp / "policies/improvement_loop.yaml").read_text(encoding="utf-8")
        assert len((tmp / ps.LOG).read_text(encoding="utf-8").splitlines()) == before + 2


def test_out_of_limit_changes_are_rejected_whole():
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        _copy(tmp)
        before = {f: (tmp / f).read_bytes() for f in FILES}
        for bad in ({"finance_max.execute": "A2"}, {"finance_max.observe": "A5"}, {"A5": "allowed"},
                    {"benefit_review_days": 61, "escalation_sla_minutes": "0"}):
            try:
                ps.change(bad, "Tester", "test", tmp)
            except ValueError:
                continue
            raise AssertionError(f"accepted {bad}")
        assert before == {f: (tmp / f).read_bytes() for f in FILES}
