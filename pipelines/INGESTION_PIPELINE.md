# Data Ingestion Pipeline

## Batch path
Source register → connector/extraction → immutable RAW landing → malware/file validation → parsing/OCR → STAGING → schema and type validation → canonical mapping → duplicate detection → reconciliation → quality gate → CURATED → semantic metrics → agent access.

## Event path
Webhook/event → signature/authentication → replay protection → schema validation → durable queue → idempotent consumer → canonical event → downstream workflow/task → audit event.

## Data quality dimensions
Completeness, validity, uniqueness, consistency, timeliness, accuracy, referential integrity, reconciliation and provenance.

## Required metadata
source_system, source_record_id, source_timestamp, extracted_at, extraction_job_id, tenant_id, entity_id, schema_version, file_hash, data_classification, transformation_version, quality_status and evidence_ref.

## Quarantine
Invalid, ambiguous, duplicate or out-of-scope records are quarantined. Never silently discard failed records. Provide reason code, owner, resolution action and reprocessing history.
