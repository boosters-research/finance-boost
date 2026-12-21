# Customer Implementation Workspace

Copy this directory per customer and populate only approved, access-controlled data.

Folders:
- `01_discovery/` — Gate 0 and gate evidence.
- `02_org_entities/` — country, group and entity profiles.
- `03_data_sources/` — source register and mappings.
- `04_policies/` — approved customer policies and DoA.
- `05_integrations/` — connector configuration references (no secrets).
- `06_testing/` — reconciliation, UAT and security results.
- `07_go_live/` — approvals, readiness and rollback plan.
- `08_operations/` — periodic reviews, incidents and changes.
  - `08_operations/registers/` — the client's filled registers. Create them with `fb register init customers/<client>` (or `python scripts/register.py init …`), then write only with `fb register append` and `fb register correct`. Run `fb register check <name> <file>` before each period close.
- `09_ai_maturity/` — EA-TRL cycle submissions, AI-pair covenant inventory, findings and improvement decisions (WF41/WF42).
