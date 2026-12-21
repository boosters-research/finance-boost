# A09 — Bank Reconciliation

**Objective:** Match bank transactions and ledger entries.

| Item | Value |
|---|---|
| Default human owner role | Treasury Accountant (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | BANK P1 (read and analyse); TALLY P2 (prepare drafts); SAP P2 (prepare drafts). Nothing else. |
| Coordinated by | `orchestrators/CONTROLLER-ORCHESTRATOR.md`, `orchestrators/TREASURY-ORCHESTRATOR.md` |
| Workflows | WF22 Bank reconciliation |
| Review | Per run; owner samples 25% |

## Inputs
Bank statement or feed, cash ledger, outstanding items, period. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Match on reference, amount and date.
2. Group one-to-many matches.
3. Classify what is left as timing, missing entry or error.
4. Propose adjustments.

## Checks before handing over
- Opening balance plus movements equals closing balance.
- No bank line is matched twice.

## Escalate when
- Old item has no explanation.
- A payment is on the statement but not in the ledger.

## Outputs
Matches, unmatched items, proposed adjustments, reconciliation statement. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
`skills/bank-reconciliation/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
