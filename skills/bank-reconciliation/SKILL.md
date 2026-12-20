---
    name: bank-reconciliation
    version: 1.0.0
    owner: Finance Product and Process Owner
    risk_tier: high
    ---

    # Skill: bank-reconciliation

    ## Purpose
    Reconcile bank statement/feed lines to cash ledger entries.

    ## Required inputs
    - bank_transactions
- cash_ledger
- entity_scope
- period

    ## Output contract
    - matched_items
- unmatched_bank
- unmatched_ledger
- proposed_adjustments
- control_summary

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
    No journal posting; proposed adjustments require Controller review.

    ## Acceptance criteria
    - All mandatory inputs validated or explicitly marked missing.
    - Every material output is traceable to source records.
    - Calculations are reproducible and pass tests.
    - Exceptions and limitations are explicit.
    - No unauthorised write or approval occurs.
