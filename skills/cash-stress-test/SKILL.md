---
name: cash-stress-test
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: cash-stress-test

## Purpose
Assess liquidity under defined downside and combined scenarios.

## Required inputs
- ``opening_cash``
- ``cash_forecast``
- ``facilities``
- ``restricted_cash``
- ``scenario_shocks``

## Output contract
- ``scenario_results``
- ``minimum_cash``
- ``breach_date``
- ``funding_gap``
- ``mitigations``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. Agree opening cash with the bank.
2. Remove restricted cash.
3. Load the approved base forecast.
4. Apply each shock to the cash line it affects.
5. Combine shocks and remove double counting.
6. Find the lowest balance, breach date and funding gap.
7. Compare responses.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- The base case agrees with the treasury forecast.
- Facilities used are committed and unexpired.
- Each shock has an approved source.

## Worked example
Cash is 10 million, of which 2 million is restricted. Receipts of 5 million move out of the month and payments are 9 million. Expected: 10 − 2 − 9 = a shortfall of 1 million.

## Guardrails
Do not assume restricted cash is fungible.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
