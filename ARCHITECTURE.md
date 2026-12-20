# Reference Architecture

## Logical layers
1. Experience: leadership, manager and executive workspaces; API and conversational interfaces.
2. Orchestration: initiator, CFO orchestrator, role orchestrators, task planner and event router.
3. Agent/skill: A01–A53 agents invoking versioned, bounded skills.
4. Policy and approval: identity, RBAC/ABAC, DoA, SoD, autonomy, model/tool policy and approval service.
5. Integration: MCP-compatible tool adapters, APIs, webhooks, batch import/export and RPA only where approved.
6. Data: immutable raw landing, validated staging, canonical finance model, curated marts, semantic metrics and evidence store.
7. Platform: tenant isolation, secrets, observability, queue/event bus, scheduler, backup, DR and deployment controls.

## Model/platform agnostic principle
Business logic, skills, schemas and policies must not depend on a particular LLM. A provider adapter maps the canonical task contract to the selected runtime. OpenRouter is a model-routing layer; Claude Code, Gemini CLI, OpenClaw, Hermes and similar products are runtime/host options; model APIs are inference providers. ChatGPT consumer UI is not itself a production automation runtime—use an approved API or supported enterprise integration.

## Canonical task lifecycle
CREATED → VALIDATING → PLANNED → READY → RUNNING → OUTPUT_VALIDATION → PENDING_HUMAN_REVIEW → APPROVED / CHANGES_REQUESTED → EXECUTING (if authorised) → POSTCHECK → COMPLETED.
Exceptions: BLOCKED, FAILED, TIMED_OUT, CANCELLED, ESCALATED, REQUIRES_RECONCILIATION.

## Data zones
- RAW: immutable source payloads and extraction metadata.
- STAGING: parsed, typed and quarantined records.
- CANONICAL: mapped entities, accounts, parties, transactions and obligations.
- CURATED: reconciled business-ready datasets.
- SEMANTIC: governed KPIs, dimensions, definitions and access controls.
- EVIDENCE: source documents, approvals, filings, audit packs and provenance.

## Deployment patterns
- Customer cloud: customer owns cloud account, keys, storage and network.
- Provider-managed cloud: isolated tenant with contractual data-processing controls.
- Self-hosted: customer-operated runtime and storage.
- Hybrid: sensitive records remain in customer environment; approved metadata/aggregates may be shared.
