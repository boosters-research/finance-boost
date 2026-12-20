---
    name: compliance-obligation-review
    version: 1.0.0
    owner: Finance Product and Process Owner
    risk_tier: high
    ---

    # Skill: compliance-obligation-review

    ## Purpose
    Assess configured obligations and filing readiness.

    ## Required inputs
    - jurisdiction
- legal_form
- business_activity
- obligation_catalogue
- evidence

    ## Output contract
    - applicability_review
- due_dates
- owner_matrix
- filing_checklist

    ## Procedure
    1. Confirm tenant, entity, period, currency and as-of timestamp.
    2. Load current approved policy and skill version.
    3. Validate required fields, source provenance and data quality.
    4. Execute deterministic calculations using tested code where applicable.
    5. Record assumptions, exceptions and confidence.
    6. Validate output schema and reconciliation invariants.
    7. Route material decisions to the authorised human.
    8. Persist output, evidence links and audit metadata.

    ## Guardrails
    Legal applicability requires verified country pack and accountable reviewer.

    ## Acceptance criteria
    - All mandatory inputs validated or explicitly marked missing.
    - Every material output is traceable to source records.
    - Calculations are reproducible and pass tests.
    - Exceptions and limitations are explicit.
    - No unauthorised write or approval occurs.
