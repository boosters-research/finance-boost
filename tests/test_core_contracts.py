"""G5 and G6: every contract example is valid, core finance rules hold, configs validate."""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_config  # noqa: E402
from validate_record import schema_errors, validate  # noqa: E402

EXAMPLES = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (ROOT / "contracts/examples").glob("*.json")}


def _ex(name, **change):
    return {**copy.deepcopy(EXAMPLES[name]), **change}


def test_every_contract_is_a_valid_schema_and_core_ones_have_examples():
    try:
        import jsonschema
    except ImportError:
        jsonschema = None
    for p in (ROOT / "contracts").glob("*.schema.json"):
        schema = json.loads(p.read_text(encoding="utf-8"))
        if jsonschema:
            jsonschema.Draft202012Validator.check_schema(schema)
    assert {"journal", "invoice", "bank_transaction", "customer", "vendor", "payment", "obligation", "task", "event"} <= set(EXAMPLES)


def test_examples_pass_with_and_without_the_library():
    for name, record in EXAMPLES.items():
        assert validate(name, record) == [], name
        schema = json.loads((ROOT / f"contracts/{name}.schema.json").read_text(encoding="utf-8"))
        assert schema_errors(schema, record) == [], name


def test_core_records_need_tenant_entity_and_source():
    for name in ("journal", "invoice", "bank_transaction", "customer", "vendor"):
        for field in ("tenant_id", "entity_id", "source_system", "source_record_id"):
            record = _ex(name)
            del record[field]
            assert validate(name, record), (name, field)


def test_journal_must_balance_per_currency_and_be_approved_to_post():
    lines = copy.deepcopy(EXAMPLES["journal"]["lines"])
    lines[1]["credit"] = "9999.99"
    assert validate("journal", _ex("journal", lines=lines))
    lines[1].update(credit="10000.00", currency="USD")
    assert validate("journal", _ex("journal", lines=lines))
    assert validate("journal", _ex("journal", lines=lines[:1]))
    bad = _ex("journal")
    del bad["approval_ref"]
    assert validate("journal", bad)
    assert validate("journal", {**bad, "status": "DRAFT"}) == []
    assert validate("journal", _ex("journal", period="2026-13"))


def test_amounts_are_exact_decimals():
    assert validate("invoice", _ex("invoice", total_amount="11800.01"))
    assert validate("invoice", _ex("invoice", net_amount=10000))
    assert validate("invoice", _ex("invoice", due_date="2026-11-01"))
    assert validate("bank_transaction", _ex("bank_transaction", amount="0.00"))


def test_approval_and_verification_gates():
    purchase = _ex("invoice")
    del purchase["approval_ref"]
    assert validate("invoice", purchase)
    assert validate("invoice", {**purchase, "status": "MATCHED"}) == []
    assert validate("vendor", _ex("vendor", bank_verification_status="PENDING_CALLBACK"))
    assert validate("vendor", _ex("vendor", bank_verification_status="PENDING_CALLBACK", status="PAYMENT_HOLD")) == []
    unmatched = _ex("bank_transaction")
    del unmatched["matched_refs"]
    assert validate("bank_transaction", unmatched)
    assert validate("bank_transaction", {**unmatched, "status": "UNMATCHED"}) == []
    assert validate("customer", _ex("customer", country="India"))


def test_example_configs_are_valid_and_errors_are_caught(tmp_path=None):
    import tempfile
    for name in ("org", "roles", "runtime"):
        assert validate_config.check(ROOT / f"config/{name}.example.yaml") == [], name
    try:
        import yaml  # noqa: F401
    except ImportError:
        return
    text = (ROOT / "config/org.example.yaml").read_text(encoding="utf-8")
    for old, new in (("start_month: 4", "start_month: 13"), ("end_day: 31", "end_day: 30\n      bad: 1") , ("functional_currency: INR", "functional_currency: Rupee"),
                     ("country: IN\n", "country: SG\n"), ("autonomy_policy: policies/autonomy.yaml", "autonomy_policy: policies/missing.yaml")):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "org.yaml"
            p.write_text(text.replace(old, new, 1), encoding="utf-8")
            if old.startswith("end_day"):
                p.write_text(text.replace("end_month: 3", "end_month: 2").replace("end_day: 31", "end_day: 30"), encoding="utf-8")
            assert validate_config.check(p), old
