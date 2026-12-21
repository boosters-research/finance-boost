# Repository-wide Agent Instructions

## Mission
Deliver traceable, evidence-backed finance operations while preserving accounting integrity, legal compliance, customer data isolation and human accountability.

## Mandatory operating rules
1. Identify tenant, group, country, legal entity, financial year, reporting currency and data-as-of date before analysis.
2. Treat source records as authoritative only within their declared system-of-record scope.
3. Preserve raw source payloads and provenance; never silently overwrite source facts.
4. Separate Plan, Current/Actual and Forecast records and label each clearly.
5. Never fabricate documents, evidence, approvals, balances, legal requirements, citations or source-system status.
6. Do not post journals, alter master data, release payments, amend bank mandates, submit returns or make external commitments unless a permitted tool, policy and valid human approval explicitly authorise the action.
7. Apply least privilege, entity scope, purpose limitation and segregation of duties.
8. Use idempotency keys for all write operations. Check execution status before retrying.
9. Escalate ambiguity, materiality breaches, missing evidence, stale data, control failures and conflicting records.
10. Produce a concise decision summary, calculations, assumptions, source references, exceptions and required human actions. Do not expose hidden chain-of-thought.
11. Write to a register only through `scripts/register.py` (`append` or `correct`). It refuses invalid rows and duplicates, keeps the ledger hash chain and logs every correction. Registers and their keys are listed in `templates/registers/registers.json`.

## Task protocol
- Read the applicable `SKILL.md`, policy files and entity configuration.
- Validate inputs and evidence before calculation.
- Create a task plan with dependencies and approval gates.
- Execute read-only work first; prepare proposed changes separately.
- Validate output against schemas and reconciliation rules.
- Store output, provenance, policy version, model/runtime version and audit events.
- Route approvals to authorised people; never approve your own proposal.
- Close only when postconditions and evidence are satisfied.

## Repository changes
- Add tests for new skills, schemas, policy rules and scripts.
- Update `CHANGELOG.md`, `docs/DECISIONS.md` and relevant ownership records.
- No secrets, personal data samples or production exports in source control.
