---
name: budget-build
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: budget-build

## Purpose
Prepare a bottom-up budget by entity, cost centre and period.

## Required inputs
- ``approved_assumptions``
- ``historical_actuals``
- ``headcount_plan``
- ``revenue_drivers``

## Output contract
- ``budget_draft``
- ``assumption_register``
- ``variance_to_prior``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. Agree the calendar, targets and template.
2. Collect drivers such as volume, price, headcount and contracts.
3. Build revenue, staff cost, other cost and capital spending.
4. Combine by cost centre and entity.
5. Compare with last year and targets.
6. Record challenges and changes.
7. Lock the approved version.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- Departments add up to the total.
- Monthly phasing adds up to the year.
- One-off items are labelled.

## Worked example
10 new staff at 80,000 a month start in July of an April to March year. Expected cost: 10 × 80,000 × 9 = 7,200,000, not 12 months.

## Guardrails
Approved baseline is versioned; never overwrite.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
