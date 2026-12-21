"""Contract rules added in version 2.0.0."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from validate_record import validate  # noqa: E402

PAY = dict(payment_id="p", tenant_id="t", entity_id="e", beneficiary_id="b", amount="1.00", currency="INR", purpose="x", status="DRAFT")
CHG = dict(change_id="c", source_finding_ids=["f"], hypothesis="h", change_type="skill", status="PROPOSED", decision_record_ref="r")


def test_payment_needs_tenant_and_approval_binding():
    bound = {"approval_version": "3", "payload_hash": "h"}
    assert validate("payment", PAY) == []
    assert validate("payment", {**PAY, "tenant_id": ""})
    for status in ("APPROVED", "READY_FOR_EXECUTION", "SUBMITTED", "SETTLED", "RECONCILED"):
        assert validate("payment", {**PAY, "status": status})
        assert validate("payment", {**PAY, **bound, "payload_hash": "", "status": status})
        assert validate("payment", {**PAY, **bound, "status": status}) == []
    assert validate("payment", {**PAY, "status": "REJECTED"}) == []


def test_generator_never_judges_its_own_change():
    def change(judges, status="PROPOSED"):
        return validate("improvement_change", {**CHG, "status": status, "separation": {"generator_model_id": "m1", "judge_model_ids": judges}})
    assert validate("improvement_change", CHG) == []
    assert change(["m2"], "GATED") == []
    assert change(["m1"]) and change(["m2", " M1 "])
    assert validate("improvement_change", {**CHG, "status": "PROMOTED"})  # separation record is missing


def test_payment_amount_is_exact_positive_decimal_text():
    assert validate("payment", {**PAY, "amount": "11800.50"}) == []
    for bad in (11800, 11800.5, "0", "0.00", "-5.00", "1,000.00", "12.3456789", "abc", ""):
        assert validate("payment", {**PAY, "amount": bad}), bad
