---
name: month-end-close
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: month-end-close

## Purpose
Coordinate close tasks, reconciliations, accruals and review.

## Required inputs
- ``close_calendar``
- ``trial_balance``
- ``subledger_status``
- ``reconciliation_status``

## Output contract
- ``close_checklist``
- ``exceptions``
- ``proposed_adjustments``
- ``readiness``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. Open the checklist and confirm cut-off.
2. Confirm that source data is complete.
3. Reconcile payables, receivables, bank and payroll.
4. Prepare accruals, prepayments, depreciation and tax.
5. Match intercompany balances.
6. Review manual entries.
7. Produce the trial balance and statements.
8. Explain variances.
9. Get Controller review.
10. Lock the period.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- Subledgers agree with the ledger.
- Every material difference is resolved or accepted by name.
- Later entries need a controlled reopening.

## Worked example
All tasks are complete except an unexplained bank difference above the client's limit. Expected result: not ready to close.

## Guardrails
Close cannot be marked final while material controls remain unresolved.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
