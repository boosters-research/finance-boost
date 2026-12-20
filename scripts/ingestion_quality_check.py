#!/usr/bin/env python3
"""Example CSV ingestion quality check; does not connect to external systems."""
import argparse, csv, sys
from pathlib import Path

REQUIRED = {"tenant_id", "entity_id", "source_system", "source_record_id"}
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_file")
    args = parser.parse_args()
    path = Path(args.csv_file)
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            print("Missing columns:", ", ".join(sorted(missing)))
            return 1
        count = 0
        bad = []
        for line, row in enumerate(reader, start=2):
            count += 1
            for field in REQUIRED:
                if not (row.get(field) or "").strip():
                    bad.append((line, field))
    print(f"Rows: {count}; quality errors: {len(bad)}")
    for line, field in bad[:100]:
        print(f"line {line}: empty {field}")
    return 1 if bad else 0
if __name__ == "__main__":
    sys.exit(main())
