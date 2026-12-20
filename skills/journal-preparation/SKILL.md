---
    name: journal-preparation
    version: 1.0.0
    owner: Finance Product and Process Owner
    risk_tier: high
    ---

    # Skill: journal-preparation

    ## Purpose
    Prepare a draft journal with supporting calculations and evidence.

    ## Required inputs
    - journal_request
- CoA
- period
- supporting_evidence

    ## Output contract
    - draft_journal
- debit_credit_check
- policy_checks
- approval_route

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
    Never post directly unless separately enabled and approved.

    ## Acceptance criteria
    - All mandatory inputs validated or explicitly marked missing.
    - Every material output is traceable to source records.
    - Calculations are reproducible and pass tests.
    - Exceptions and limitations are explicit.
    - No unauthorised write or approval occurs.
