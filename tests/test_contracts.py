from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

def test_all_json_contracts_parse():
    for path in (ROOT / "contracts").glob("*.json"):
        json.loads(path.read_text(encoding="utf-8"))

def test_task_schema_has_required_scope():
    schema = json.loads((ROOT / "contracts/task.schema.json").read_text())
    assert "tenant_id" in schema["required"]
    assert "entity_id" in schema["required"]
