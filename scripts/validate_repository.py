#!/usr/bin/env python3
"""Validate required framework files and basic repository hygiene."""
from pathlib import Path
import json, sys

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", "customer-data"}  # local or ignored folders


def files():
    return (p for p in ROOT.rglob("*") if p.is_file() and not SKIP & set(p.relative_to(ROOT).parts))
required = [
    "README.md", "AGENTS.md", "INITIATOR.md", "CFO-ORCHESTRATOR.md",
    "GOVERNANCE.md", "ARCHITECTURE.md", "DEPLOYMENT.md",
    "agents/AGENT_CATALOGUE.md", "processes/DISCOVERY_GATES.md",
    "pipelines/INGESTION_PIPELINE.md", "policies/autonomy.yaml",
    "contracts/task.schema.json", "reports/REPORTING_ARCHITECTURE.md",
    "policies/ai_pair.yaml", "policies/improvement_loop.yaml",
    "maturity/instrument/ea_trl_v1.json", "maturity/intake/intake_form_v1.json",
    "maturity/policy/ai_pair_finance_overlay.json", "docs/FRAMEWORK_GUIDE.md"
]
missing = [p for p in required if not (ROOT / p).is_file()]
if missing:
    print("Missing required files:")
    print("\n".join(missing))
    sys.exit(1)

for path in files():
    if path.suffix == ".json":
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"Invalid JSON {path.relative_to(ROOT)}: {exc}")
            sys.exit(1)

for path in files():
    if path.suffix.lower() in {".env", ".pem", ".key"}:
        print(f"Potential secret-bearing file: {path.relative_to(ROOT)}")
        sys.exit(1)

print(f"Repository validation passed. Files checked: {sum(1 for _ in files())}")
