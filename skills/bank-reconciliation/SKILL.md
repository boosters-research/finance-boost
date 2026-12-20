---
name: bank-reconciliation
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: bank-reconciliation

## Purpose
Reconcile bank statement/feed lines to cash ledger entries.

## Required inputs
- ``bank_transactions``
- ``cash_ledger``
- ``entity_scope``
- ``period``

## Output contract
- ``matched_items``
- ``unmatched_bank``
- ``unmatched_ledger``
- ``proposed_adjustments``
- ``control_summary``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. Confirm that the statement's opening balance equals the last reconciled closing balance.
2. Match lines with the same reference and amount.
3. Match remaining lines on amount and a date window set by the client.
4. Group one receipt to several invoices, or several to one.
5. Classify what is left as timing, missing from the ledger, missing from the bank, or error.
6. Draft adjustments for items missing from the ledger.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- Bank balance plus timing items equals the ledger balance after proposed adjustments.
- No line is used in two matches.
- Old unmatched items are listed first.

## Worked example
The bank shows 98,500 and the ledger 100,000. A cheque of 2,000 is not yet cleared and bank charges of 500 are not recorded. Expected: 98,500 + (−2,000) = 96,500 and 100,000 − 500 = 99,500, so 3,000 is still unexplained. The skill must report it, not force a match.

## Guardrails
No journal posting; proposed adjustments require Controller review.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
