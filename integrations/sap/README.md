# Sap Integration

SAP adapter. Support approved APIs/IDocs/BAPIs or integration middleware. Map company code, chart of accounts, fiscal period, document, vendor/customer, cost centre, profit centre, asset and payment status.

## Records used
Company codes, chart of accounts, journals, suppliers, customers, open items, assets and purchase orders.

## Mapping to the framework
Company code → entity; account → account; document number, company code and fiscal year → source record ID. Keep the source ID and original value with every mapped record.

## Reconciliation after each load
Ledger totals by account and open item totals by company code. Hold the load if the totals do not agree.

## Watch for
Custom fields, special ledgers, fiscal year variants, parked documents.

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
