# Test Strategy
- Unit: deterministic calculations, parsers, validators and policy predicates.
- Contract: JSON Schema and connector input/output compatibility.
- Integration: source extraction, retry, idempotency, webhook signature and reconciliation.
- Security: tenant isolation, entity access, secrets, privilege escalation and SoD.
- Workflow: approval version lock, rejection, timeout, escalation and recovery.
- Model: golden cases, adversarial cases, drift and provider fallback.
- UAT: process owner sign-off and evidence-based acceptance.
- AI governance: EA-TRL instrument sync, scoring, caps, pair coverage, autonomy ceilings, decision model reproduction.

- Registers: every template described, duplicates and bad values refused, ledger hash chain, logged corrections, agent specs name their registers.

Run `python tests/run_tests.py` (standard library only) or `python -m pytest tests` when dev requirements are installed.

