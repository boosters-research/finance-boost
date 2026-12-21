# A37 — Bad Debt and ECL

**Objective:** Assess impairment and expected credit loss.

| Item | Value |
|---|---|
| Default human owner role | Group Controller (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P2 (prepare drafts); SAP P2 (prepare drafts). Nothing else. |
| Coordinated by | `orchestrators/AR-ORCHESTRATOR.md` |
| Workflows | WF18 Accrual and prepayment, WF28 Month-end close |
| Review | Per cycle; owner samples 100% |

## Inputs
Receivables ageing, loss history, customer risk, outlook assumptions, policy. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Group similar receivables.
2. Apply approved loss rates.
3. Add individually assessed cases.
4. Explain the change in allowance.

## Checks before handing over
- Method matches policy.
- Allowance movement agrees with the ledger.

## Escalate when
- Judgement is needed on a large customer.
- Loss rates are out of date.

## Outputs
Draft allowance, movement table, judgement list. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
`skills/credit-risk-review/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
