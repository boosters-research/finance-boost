---
name: journal-preparation
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: journal-preparation

## Purpose
Prepare a draft journal with supporting calculations and evidence.

## Required inputs
- ``journal_request``
- ``CoA``
- ``period``
- ``supporting_evidence``

## Output contract
- ``draft_journal``
- ``debit_credit_check``
- ``policy_checks``
- ``approval_route``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. Identify the event and the policy that covers it.
2. Choose accounts, cost centre and tax treatment.
3. Calculate amounts from the attached support.
4. Draft lines and a plain reason.
5. Check the period and look for a similar entry already posted.
6. Send to the approver set by the approval limits.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- Debits equal credits in each currency.
- The preparer is not the approver.
- Accruals have a reversal date.

## Worked example
Annual insurance of 120,000 is paid on 1 April. Expected monthly entry: debit insurance expense 10,000, credit prepaid insurance 10,000.

## Guardrails
Never post directly unless separately enabled and approved.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
