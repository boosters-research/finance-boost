# Tally Integration

Tally/TallyPrime adapter. Prefer supported XML/HTTP or approved integration interface. Map company, ledger, voucher, cost centre, inventory and tax fields into canonical contracts. Preserve voucher identifiers and source timestamps.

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
