#!/usr/bin/env python3
"""Lightweight YAML configuration sanity checker (PyYAML optional)."""
from pathlib import Path
import sys

if len(sys.argv) != 2:
    print("Usage: python scripts/validate_config.py config/org.example.yaml")
    sys.exit(2)
path = Path(sys.argv[1])
if not path.is_file():
    print(f"Not found: {path}")
    sys.exit(1)
text = path.read_text(encoding="utf-8")
for required in ("tenant:", "group:", "entities:", "governance:"):
    if required not in text:
        print(f"Missing expected section: {required}")
        sys.exit(1)
try:
    import yaml
    yaml.safe_load(text)
except ImportError:
    print("PyYAML not installed; structural text checks passed. Install PyYAML for full YAML parsing.")
except Exception as exc:
    print(f"YAML parse error: {exc}")
    sys.exit(1)
print("Configuration validation passed.")
