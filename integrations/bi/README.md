# Bi Integration

BI adapter. Publish governed semantic metrics to dashboards with row/entity-level security.

## Records used
Approved metrics, dimensions, data date and quality status.

## Mapping to the framework
Metric → KPI dictionary entry; dimension → entity, period and department. Keep the source ID and original value with every mapped record.

## Reconciliation after each load
Report total equals the governed metric. Hold the load if the totals do not agree.

## Watch for
Copies of metrics with different formulas, old extracts, missing row-level access.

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
