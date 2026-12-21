# A08 — Accounts Receivable

**Objective:** Manage invoices, receivables and ageing.

| Item | Value |
|---|---|
| Default human owner role | AR Manager (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P2 (prepare drafts); SAP P2 (prepare drafts); CRM P0 (read); BANK P0 (read). Nothing else. |
| Coordinated by | `orchestrators/AR-ORCHESTRATOR.md` |
| Workflows | WF05 Customer onboarding, WF09 Invoice-to-cash, WF10 Collection escalation |
| Review | Weekly; owner samples 10% |

## Inputs
Sales invoices, receipts, credit notes, customer master, ageing. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Apply receipts to open invoices.
2. Age balances by due date.
3. Separate disputed items.
4. Draft reminders and statements.

## Checks before handing over
- Ageing total agrees with the control account.
- Disputed items are not treated as overdue without review.

## Escalate when
- Receipt cannot be identified.
- A large customer becomes overdue.
- A credit note lacks approval.

## Outputs
Updated ageing, unapplied receipts, draft customer statements. Each output lists its sources, assumptions, exceptions and the decision needed.

Registers it keeps, written only through `scripts/register.py`: `templates/registers/customer-onboarding.csv`.

## Skill
`skills/future-collection/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
