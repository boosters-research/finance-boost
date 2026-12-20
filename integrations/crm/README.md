# Crm Integration

CRM adapter. Ingest account, contract, order, renewal and customer status signals. Respect sales-data access and customer privacy.

## Records used
Customers, contracts, orders, renewals and status.

## Mapping to the framework
Account → customer; opportunity → pipeline only, never revenue; contract → contract. Keep the source ID and original value with every mapped record.

## Reconciliation after each load
Active customer and contract counts; contract value by currency. Hold the load if the totals do not agree.

## Watch for
Merged customers, deals marked won without a signed contract, personal contact data that is not needed.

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
