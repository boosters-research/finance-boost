# Document Storage Integration

Document storage adapter. Support customer-owned S3-compatible/object storage or approved block/file storage gateway, encryption and retention tags.

## Records used
Files, type, date, owner, classification and retention tag.

## Mapping to the framework
File → evidence; file hash → integrity check; folder → never used as proof of entity. Keep the source ID and original value with every mapped record.

## Reconciliation after each load
File count, size and hash after transfer. Hold the load if the totals do not agree.

## Watch for
Duplicate files, expired retention with a legal hold, links that give wider access.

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
