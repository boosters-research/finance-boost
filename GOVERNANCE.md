# Governance and Control Framework

## Governance bodies
- Finance AI Governance Committee: CFO sponsor, Controller, FP&A, Treasury, Tax/Compliance, Internal Audit, InfoSec, Privacy, Technology/AI owner.
- Model Risk Review: model owner, independent validator, finance domain owner and risk/compliance representative.
- Change Approval: system owner, process owner, security reviewer and affected entity approver.

## Autonomy levels
| Level | Meaning | Default |
|---|---|---|
| L0 | Observe, ingest, classify and monitor | Allowed within read scope |
| L1 | Analyse and recommend | Allowed with source citations |
| L2 | Prepare draft journals, payment batches, filings or master-data changes | Allowed only as drafts |
| L3 | Execute a pre-approved, policy-bounded action | Explicit enablement, human approval, limits and post-checks |
| L4 | Autonomous material decision or uncontrolled financial execution | Prohibited |

## Task autonomy (A0–A5) and the AI-pair mandate
The EA-TRL scale A0 suggest-only, A1 act-with-approval, A2 act-with-notification, A3 act-within-policy, A4 supervised autonomy, A5 bounded full autonomy is applied per task. A task's effective autonomy is the stricter of its EA-TRL risk ceiling and the finance maximum for its action class: execute ≤ A1 (L3), prepare ≤ A2 (L2), analyse or observe ≤ A3 (L0/L1, internal alerts and tasks only); A4 needs a policy change through WF40; A5 is prohibited. Every automated task needs a covenant with a named human owner (`policies/ai_pair.yaml`).

## Tool permission classes
- P0 Read: query and retrieve.
- P1 Analyse: calculate, reconcile and classify.
- P2 Propose: prepare drafts and recommendations.
- P3 Execute: controlled write operation after policy and approval checks.

## Mandatory control gates
- Entity and tenant scope validation.
- Source provenance and freshness.
- Data quality and reconciliation.
- Materiality and threshold checks.
- Role and authority verification.
- Segregation-of-duties checks.
- Approval version lock.
- Idempotency and execution-status check.
- Post-execution confirmation and reconciliation.

## Approval integrity
Approval is bound to an immutable transaction version and payload hash. Material changes to entity, beneficiary, bank account, amount, currency, purpose, invoice/contract, category or other policy-defined fields invalidate approvals and require re-approval.

## Model governance
Record purpose, owner, model/provider/version, inputs, features, assumptions, training/evaluation period, limitations, approved uses, prohibited uses, validation, backtesting, drift, approval date and next review date.

## Auditability
Retain task, data access, calculation, tool call, approval, exception, policy version, model version, output and post-action events. Store decision summaries and reproducible evidence, not hidden chain-of-thought.
