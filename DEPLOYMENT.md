# Deployment and Implementation Plan

Install from a published release, never from an unreviewed branch: unpack `finance-boost-<version>.zip`, verify it against `SHA256SUMS`, and use the `fb` executable for your system. Upgrades follow section 8 of the release checklist in `docs/RELEASE_PROCESS.md`.

## Deployment decisions
Confirm tenant isolation, cloud account ownership, region/data residency, encryption key ownership, storage lifecycle, network access, identity provider, backup/DR, observability and support model.

## Delivery phases
| Phase | Outcome | Key deliverables |
|---|---|---|
| R0 | Discover and govern | Gate 0, entity map, source register, risk and control baseline |
| R1 | Secure platform foundation | tenant/IAM, secrets, audit, storage, event bus, environments |
| R2 | Ingest and normalise | connectors, raw/staging/canonical layers, data quality |
| R3 | Core finance | GL, AP, AR, bank reconciliation, close, evidence |
| R4 | FP&A and treasury | budget, rolling forecast, 13-week cash, scenarios |
| R5 | Risk and compliance | obligations, filing workflow, risk register, controls |
| R6 | Agentic operations | orchestrators, skills, policy engine, approvals, evaluations |
| R7 | Scale and optimise | multi-country packs, consolidation, advanced models and optimisation |

## Greenfield
Define target operating model, chart of accounts, dimensions, DoA, policies, system-of-record choices and clean opening balances before enabling workflows.

## Brownfield
Inventory systems and spreadsheets; profile data; map current-to-canonical schemas; preserve source IDs; reconcile opening balances; run parallel close and shadow forecasts; cut over by module only after signed reconciliation.

## Go-live criteria
- Named process/data owners.
- Approved policies and DoA.
- Reconciled opening balances and master data.
- Tested access scopes and SoD.
- Validated connector failure/replay behaviour.
- Human approval paths tested.
- Backup restore and incident drills completed.
- User acceptance signed by process owners.
- Client registers created with `fb register init` and passing `fb register check`.
- The framework installed from a published release whose checksums were verified (`docs/RELEASE_PROCESS.md`).
