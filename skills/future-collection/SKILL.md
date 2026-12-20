---
name: future-collection
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: future-collection

## Purpose
Forecast invoice-level collection probability, amount and date.

## Required inputs
- ``open_invoices``
- ``ageing``
- ``payment_history``
- ``disputes``
- ``promises``

## Output contract
- ``invoice_forecast``
- ``portfolio_forecast``
- ``confidence``
- ``shortfall_alerts``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. Remove cancelled invoices and separate disputed ones.
2. Estimate payment probability from history and age.
3. Estimate the likely date, using promises as evidence only.
4. Calculate expected cash for each invoice.
5. Add up by week.
6. Compare with past results.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- Expected cash is not more than the open balance.
- Part-payments are handled.
- The largest customers are shown separately.

## Worked example
Invoices of 100,000 at 90% and 50,000 at 40%. Expected cash: 90,000 + 20,000 = 110,000.

## Guardrails
Predictions are forecasts, not promises or cash receipts.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
