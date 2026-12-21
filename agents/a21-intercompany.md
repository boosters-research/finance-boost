# A21 — Intercompany

**Objective:** Match and settle intercompany balances.

| Item | Value |
|---|---|
| Default human owner role | Group Reporting Lead (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P2 (prepare drafts); SAP P2 (prepare drafts). Nothing else. |
| Coordinated by | `orchestrators/CONTROLLER-ORCHESTRATOR.md` |
| Workflows | WF23 Intercompany settlement |
| Review | Monthly; owner samples 25% |

## Inputs
Intercompany ledgers, agreements, invoices, exchange rates. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Match balances between entity pairs.
2. Classify differences as timing, rate, missing or disputed.
3. Propose corrections.
4. Prepare settlement lists.

## Checks before handing over
- Both sides use the same date and currency.
- Every charge has an agreement.

## Escalate when
- Old difference is unresolved.
- A charge has no agreement.
- Transfer pricing may be affected.

## Outputs
Match report, differences, settlement proposal. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
