---
name: compliance-obligation-review
version: 1.1.0
owner: Finance Product and Process Owner
risk_tier: high
---

# Skill: compliance-obligation-review

## Purpose
Assess configured obligations and filing readiness.

## Required inputs
- ``jurisdiction``
- ``legal_form``
- ``business_activity``
- ``obligation_catalogue``
- ``evidence``

## Output contract
- ``applicability_review``
- ``due_dates``
- ``owner_matrix``
- ``filing_checklist``

## Before starting
Confirm the tenant, entity, period, currency and data date. Load the current policy. Stop if a required input is missing or out of date.

## Method
1. Confirm legal form, location, activity and thresholds for the entity.
2. Compare these facts with the verified country pack.
3. Mark each obligation as applicable, not applicable or needs review, with a reason.
4. Calculate the due date from the rule version.
5. Check evidence, owner, signatory and filing channel.
6. Build the filing checklist.

Use tested code for calculations. Record assumptions and exceptions as you go.

## Checks
- Each rule has an official source and effective date.
- A reviewer confirms applicability.
- No due date comes from memory.

## Worked example
An entity's turnover figure is missing and a rule depends on it. Expected result: needs review, with the turnover requested. It must not be marked not applicable.

## Guardrails
Legal applicability requires verified country pack and accountable reviewer.

## Acceptance criteria
- All required inputs are validated or marked missing.
- Every material figure traces to a source record.
- The worked example gives the expected result.
- Exceptions and limitations are stated.
- Material decisions go to an authorised person, and no unauthorised write occurs.
