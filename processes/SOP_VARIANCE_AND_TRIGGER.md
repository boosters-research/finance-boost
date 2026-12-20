# SOP: Variance and Trigger Incident

1. Ingest latest validated actuals and baseline.
2. Calculate variance using `(actual - baseline) / abs(baseline) * 100`; use absolute materiality where baseline is zero or near-zero.
3. For rates such as bad debt and retention, distinguish percentage-point movement from relative percentage change.
4. Apply persistence, materiality, direction and entity-specific thresholds.
5. Create incident with source metrics, trigger version and severity.
6. Assign owner; perform root-cause analysis and validate data.
7. Reforecast and run relevant scenarios.
8. Update risk register and mitigation options.
9. Obtain approval under DoA before action.
10. Execute only through approved tools; verify postconditions.
11. Close with evidence, outcome and lessons learned.

Illustrative alert thresholds only: adverse revenue/EBITDA variance >10%; bad debt +1 percentage point or relative +25%; retention decline >5 percentage points; collections 10% below forecast; DSO +10 days; cash below approved reserve. Customer policy supersedes examples.
