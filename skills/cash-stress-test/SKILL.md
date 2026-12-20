---
    name: cash-stress-test
    version: 1.0.0
    owner: Finance Product and Process Owner
    risk_tier: high
    ---

    # Skill: cash-stress-test

    ## Purpose
    Assess liquidity under defined downside and combined scenarios.

    ## Required inputs
    - opening_cash
- cash_forecast
- facilities
- restricted_cash
- scenario_shocks

    ## Output contract
    - scenario_results
- minimum_cash
- breach_date
- funding_gap
- mitigations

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
    Do not assume restricted cash is fungible.

    ## Acceptance criteria
    - All mandatory inputs validated or explicitly marked missing.
    - Every material output is traceable to source records.
    - Calculations are reproducible and pass tests.
    - Exceptions and limitations are explicit.
    - No unauthorised write or approval occurs.
