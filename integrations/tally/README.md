# Tally Integration

Tally/TallyPrime adapter. Prefer supported XML/HTTP or approved integration interface. Map company, ledger, voucher, cost centre, inventory and tax fields into canonical contracts. Preserve voucher identifiers and source timestamps.

## Records used
Companies, groups, ledgers, vouchers, cost centres, stock items and tax ledgers.

## Mapping to the framework
Company → entity; ledger → account; voucher → journal, invoice or payment; cost centre → cost centre. Keep the source ID and original value with every mapped record.

## Reconciliation after each load
Trial balance total and voucher count for each company and period. Hold the load if the totals do not agree.

## Watch for
Edited or deleted vouchers, back-dated entries, a company file that is closed or locked.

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
