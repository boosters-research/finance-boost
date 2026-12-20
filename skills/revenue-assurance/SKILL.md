---
name: revenue-assurance
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: revenue-assurance

## Purpose
Test contract-to-cash completeness and identify leakage.

## Required inputs
- ``contracts``
- ``orders``
- ``delivery_or_usage``
- ``price_book``
- ``invoices``
- ``credit_notes``
- ``ledger``

## Output contract
- ``exception_register``
- ``estimated_leakage``
- ``evidence_links``
- ``remediation``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. List active contracts for the period.
2. Calculate expected charges from delivery or usage.
3. Compare with invoices and credit notes.
4. Compare invoices with the ledger.
5. Classify gaps as unbilled, underbilled, unsupported or timing.
6. Estimate leakage and propose recovery.
7. Confirm the correction after it is posted.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- Minimum commitments and discounts are included.
- Timing differences are not called leakage.
- Possible overbilling is reported too.

## Worked example
A contract has a minimum of 50,000. Usage is 42,000 and the invoice is 42,000. Expected finding: 8,000 underbilled.

## Guardrails
Do not recognise revenue or issue invoices autonomously.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
