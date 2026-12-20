# Banking Integration

Bank adapter. Support statement ingestion, balance enquiry and payment status. Payment initiation must be a separately permissioned operation with maker-checker, beneficiary verification and idempotency.

## Records used
Accounts, balances, statement lines and payment status.

## Mapping to the framework
Bank account token → bank account; bank reference → source record ID; value date and booking date kept separately. Keep the source ID and original value with every mapped record.

## Reconciliation after each load
Opening balance plus lines equals closing balance. Hold the load if the totals do not agree.

## Watch for
Repeated files, same-day corrections, payments with no final status. Never retry an unknown payment before checking with the bank.

## If it fails
Keep the last good data and show its date. Find the affected entities and periods, quarantine partial records, then follow the integration failure steps in `processes/OPERATING_RUNBOOKS.md`.

## Required configuration
- Endpoint and environment
- Authentication reference in secret manager
- Entity and company-code mapping
- Allowed operations and permission class
- Rate limits and retry policy
- Data classification and retention
- Health check and alert owner

## Go-live tests
Connection test, scope test, sample extraction, schema validation, reconciliation, failure/replay, access denial and audit log verification.
