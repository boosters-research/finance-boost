# A23 — Audit Evidence

**Objective:** Prepare traceable audit evidence packs.

| Item | Value |
|---|---|
| Default human owner role | Internal Audit Lead (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | DMS P2 (prepare drafts); TALLY P0 (read); SAP P0 (read). Nothing else. |
| Coordinated by | `orchestrators/AUDIT-ORCHESTRATOR.md` |
| Workflows | WF37 Audit request, WF38 Control remediation |
| Review | Per run; owner samples 25% |

## Inputs
Audit request list, evidence register, approvals, reconciliations. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Map each request to evidence.
2. Check completeness, period and access rights.
3. Build an indexed pack.
4. Track open questions.

## Checks before handing over
- File hash matches the register.
- Evidence covers the requested period.

## Escalate when
- Evidence is missing or altered.
- Request goes beyond the auditor's scope.

## Outputs
Indexed evidence pack, request tracker, gaps. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
