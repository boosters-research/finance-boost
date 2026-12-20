# Hrms Integration

HRMS adapter. Ingest employee, organisation, payroll summary and approved workforce plan fields. Minimise employee PII.

## Records used
Employee ID, entity, cost centre, start and end dates, and payroll totals.

## Mapping to the framework
Employee → employee; payroll run → journal and liability. Keep the source ID and original value with every mapped record.

## Reconciliation after each load
Headcount and net pay total for each run. Hold the load if the totals do not agree.

## Watch for
Late leavers, changed cost centres, pay details beyond what the task needs.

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
