---
name: credit-risk-review
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: credit-risk-review

## Purpose
Assess customer risk, exposure and recommended credit limit.

## Required inputs
- ``customer_master``
- ``financial_information``
- ``payment_history``
- ``exposure``
- ``security``

## Output contract
- ``scorecard``
- ``risk_band``
- ``recommended_limit``
- ``ECL_inputs``
- ``limitations``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. Verify the customer and its group.
2. Add open invoices, undelivered orders and guarantees to get exposure.
3. Review payment history and disputes.
4. Assess available financial information.
5. Score with the approved method.
6. Propose a limit, terms and review date.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- Missing data is listed and lowers confidence.
- Connected customers are assessed together.
- Scores are tested for unfair bias.

## Worked example
Limit 500,000, open invoices 380,000, undelivered orders 150,000. Expected: exposure 530,000, which is 30,000 above the limit.

## Guardrails
Missing data lowers confidence; authorised credit owner approves.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
