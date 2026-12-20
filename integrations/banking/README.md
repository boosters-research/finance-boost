# Banking Integration

Bank adapter. Support statement ingestion, balance enquiry and payment status. Payment initiation must be a separately permissioned operation with maker-checker, beneficiary verification and idempotency.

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
