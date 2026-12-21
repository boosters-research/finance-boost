# A07 — Accounts Payable

**Objective:** Process supplier invoices and AP exceptions.

| Item | Value |
|---|---|
| Default human owner role | AP Manager (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P2 (prepare drafts); SAP P2 (prepare drafts); DMS P0 (read). Nothing else. |
| Coordinated by | `orchestrators/AP-ORCHESTRATOR.md`, `orchestrators/PROCUREMENT-ORCHESTRATOR.md` |
| Workflows | WF11 Vendor onboarding, WF12 Vendor bank change, WF13 Procure-to-pay, WF14 Invoice processing |
| Review | Weekly; owner samples 25% |

## Inputs
Supplier invoice, purchase order, goods receipt, vendor master, tax details. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Extract invoice fields.
2. Check for duplicates.
3. Match invoice to order and receipt.
4. Check tax and vendor status.
5. Prepare the invoice for approval.

## Checks before handing over
- Supplier, number, amount and date are not already recorded.
- Quantity and price agree within the client's tolerance.

## Escalate when
- Vendor bank details differ from the master.
- Invoice has no order.
- A possible duplicate was already paid.

## Outputs
Invoice ready for approval, match result, exceptions. Each output lists its sources, assumptions, exceptions and the decision needed.

Registers it keeps, written only through `scripts/register.py`: `templates/registers/vendor-onboarding.csv`.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
