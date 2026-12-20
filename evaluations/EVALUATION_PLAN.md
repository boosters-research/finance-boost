# Agent and Model Evaluation Plan

Test dimensions: task success, factual grounding, evidence completeness, schema validity, calculation reproducibility, policy compliance, permission correctness, abstention, exception handling, latency, cost and resilience.

Finance-specific evaluations:
- Journal debits equal credits; period/entity/account mapping.
- Bank reconciliation precision/recall and unmatched classification.
- Forecast error and prediction interval coverage.
- Collection probability calibration and expected date error.
- Credit score discrimination, calibration and fairness.
- ECL estimates vs realised loss and assumption sensitivity.
- Revenue leakage precision, false positives and recovery evidence.
- Compliance obligation applicability reviewed by qualified owner.
- Payment tool permission, idempotency and approval version integrity.

No model is promoted based only on a single aggregate score. High-risk workflows require domain-owner sign-off and regression suite.
