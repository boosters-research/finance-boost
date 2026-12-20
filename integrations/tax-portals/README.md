# Tax Portals Integration

Tax adapter. Prepare return workpapers and evidence. Submission only through an approved authorised signatory path.

## Records used
Return status, ledgers, notices, payments and acknowledgements.

## Mapping to the framework
Return → filing; acknowledgement number → evidence; notice → task. Keep the source ID and original value with every mapped record.

## Reconciliation after each load
Tax ledger balance and tax paid for the period. Hold the load if the totals do not agree.

## Watch for
Portal downtime near a deadline, changed form versions. Login and signing stay with the authorised person.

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
