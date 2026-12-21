# A25 — Payroll Finance

**Objective:** Reconcile payroll, liabilities and payments.

| Item | Value |
|---|---|
| Default human owner role | Payroll Controller (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | HRMS P1 (read and analyse); TALLY P2 (prepare drafts); SAP P2 (prepare drafts); BANK P0 (read). Nothing else. |
| Coordinated by | `orchestrators/PAYROLL-ORCHESTRATOR.md` |
| Workflows | WF21 Payroll reconciliation |
| Review | Per cycle; owner samples 100% |

## Inputs
Payroll register, headcount list, bank file, statutory deductions. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Reconcile payroll with headcount and the ledger.
2. Compare with the prior period.
3. Check liabilities and payment totals.

## Checks before handing over
- Net pay equals the bank file.
- Leavers are not paid after their end date.

## Escalate when
- Unknown employee.
- Large unexplained change.
- Statutory payment is at risk.

## Outputs
Payroll reconciliation, liability schedule, exceptions. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
