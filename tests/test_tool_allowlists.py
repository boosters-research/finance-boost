"""G1: each agent has a tool allowlist that its action class and the tool registry permit."""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = json.loads((ROOT / "agents/agent_registry.json").read_text(encoding="utf-8"))
MAX = {"observe": 0, "analyse": 1, "prepare": 2, "execute": 3}


def test_every_agent_has_allowed_tools_within_its_class():
    modes = {m[0]: m[1].lower() for m in re.findall(r"^\| ([A-Z]+) \| [^|]+ \| ([^|]+) \|", (ROOT / "tools/TOOL_REGISTRY.md").read_text(encoding="utf-8"), re.M) if m[0] != "Tool"}
    tasks = list(csv.DictReader((ROOT / "maturity/seed/finance_agent_task_inventory.csv").open(encoding="utf-8")))
    for a in REG:
        mine = [t for t in tasks if t["agent_id"] == a["id"]]
        normal = max(MAX[t["action_class"]] for t in mine if t["action_class"] != "execute")
        tools = {k: v for k, v in a["tools"].items() if k != "execute_task_only"}
        assert tools, a["id"]
        for tool, cls in tools.items():
            assert tool in modes, (a["id"], tool)
            level = int(cls[1])
            assert level <= normal, (a["id"], tool, cls)
            if level >= 2:
                assert any(w in modes[tool] for w in ("prepare", "write", "publish")), (a["id"], tool)
        for tool, cls in a["tools"].get("execute_task_only", {}).items():
            assert cls == "P3" and tool in ("BANK", "TAX") and any(t["action_class"] == "execute" for t in mine), a["id"]


def test_agent_files_show_the_same_tools():
    for a in REG:
        text = next((ROOT / "agents").glob(f"{a['id'].lower()}-*.md")).read_text(encoding="utf-8")
        row = re.search(r"^\| Tools \| (.+) \|$", text, re.M).group(1)
        for tool, cls in a["tools"].items():
            if tool != "execute_task_only":
                assert f"{tool} {cls}" in row, (a["id"], tool)
