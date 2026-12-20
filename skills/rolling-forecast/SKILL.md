---
name: rolling-forecast
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: rolling-forecast

## Purpose
Generate a rolling forecast with scenario and confidence.

## Required inputs
- ``actuals_to_date``
- ``budget``
- ``drivers``
- ``assumptions``
- ``scenario``

## Output contract
- ``forecast_version``
- ``variance``
- ``sensitivity``
- ``confidence``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. Lock actual months.
2. Keep the same forecast length by adding a new month.
3. Update drivers and known events.
4. Build base, upside and downside.
5. Compare with the last version and the budget.
6. Report past forecast error.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- Actual and forecast months are labelled.
- The range widens when evidence is weak.
- Every change since the last version has a reason.

## Worked example
Forecast 1,000 against actual 800. Expected accuracy, using the KPI dictionary: 1 − |800 − 1,000| ÷ 800 = 75%.

## Guardrails
Forecast must never be labelled actual.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
