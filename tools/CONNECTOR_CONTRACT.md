# Connector Contract

Every connector declares: connector_id, vendor, version, supported operations, permission class, entity scope, data classifications, authentication method, rate limits, idempotency support, pagination, webhook signature, retry policy, error taxonomy, audit events, health checks and owner.

Read and write operations must be separate. A connector must not expose execute capability to an agent unless the policy engine authorises the task and the execution service validates human approval.
