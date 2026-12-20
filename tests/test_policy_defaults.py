from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_l4_is_prohibited_by_default():
    text = (ROOT / "policies/autonomy.yaml").read_text()
    assert "L4:" in text
    assert "allowed: false" in text

def test_execution_requires_human_approval():
    text = (ROOT / "policies/tool_permissions.yaml").read_text()
    assert "valid_human_approval" in text
