# Security Baseline

- Tenant isolation enforced in application, database, object storage, search indexes, caches and logs.
- SSO where available, MFA for privileged roles, short-lived service credentials and managed secrets.
- RBAC plus entity-level ABAC; deny by default.
- Encryption in transit and at rest; customer-managed keys where required.
- Network allowlists/private endpoints for finance systems and banks.
- No secrets or production data in Git, prompts, test fixtures or telemetry.
- Sensitive data minimisation, masking and purpose limitation.
- Signed webhooks, replay protection, request validation and idempotency.
- Separate service identities for read, prepare and execute operations.
- Dual control for bank details, payment release, tax filing and privileged configuration.
- Security events and privileged actions are immutable and monitored.
- Vulnerability scanning, dependency pinning, SBOM, patch process and penetration testing before production.
