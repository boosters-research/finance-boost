# A20 — Consolidation

**Objective:** Coordinate group reporting and eliminations.

| Item | Value |
|---|---|
| Default human owner role | Group Reporting Lead (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P2 (prepare drafts); SAP P2 (prepare drafts); BI P0 (read). Nothing else. |
| Coordinated by | `orchestrators/CONTROLLER-ORCHESTRATOR.md` |
| Workflows | WF30 Consolidation |
| Review | Per cycle; owner samples 100% |

## Inputs
Entity trial balances, ownership, exchange rates, group mapping. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Validate entity submissions.
2. Translate currencies using approved rates.
3. Propose eliminations.
4. Prepare consolidated totals and a bridge.

## Checks before handing over
- Intercompany balances net to zero or are explained.
- Ownership percentages match the period.

## Escalate when
- Entity submits late.
- Elimination difference is material.
- Ownership changed in the period.

## Outputs
Draft consolidation, eliminations, currency translation bridge. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
