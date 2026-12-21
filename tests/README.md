# Test Strategy
- Unit: deterministic calculations, parsers, validators and policy predicates.
- Contract: JSON Schema and connector input/output compatibility.
- Integration: source extraction, retry, idempotency, webhook signature and reconciliation.
- Security: tenant isolation, entity access, secrets, privilege escalation and SoD.
- Workflow: approval version lock, rejection, timeout, escalation and recovery.
- Model: golden cases, adversarial cases, drift and provider fallback.
- UAT: process owner sign-off and evidence-based acceptance.
- AI governance: EA-TRL instrument sync, scoring, caps, pair coverage, autonomy ceilings, decision model reproduction.

Run `.venv\Scripts\python -m pytest tests` after installing `scripts/requirements-dev.txt` in `.venv` (see `docs/USER_GUIDE.md`), or `py tests/run_tests.py` with the standard library only. Tests that need PyYAML or jsonschema skip those parts when they are missing.
