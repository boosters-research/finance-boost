# Company simulation: 100 test cases

Run on 21 December 2026. **96 passed, 4 failed.** All companies, people and figures are fictional.

Expected results come from the framework's written rules, so each failure is a rule the framework states but does not enforce.

## Failures

| Case | Company | Test | Rule | Expected | Actual |
|---|---|---|---|---|---|
| SIM-028 | mid_market | Payment without a tenant | AGENTS.md rule 1; SECURITY.md | rejected | accepted |
| SIM-029 | enterprise | Approved payment with no approval version or payload hash | GOVERNANCE.md, Approval integrity | rejected | accepted |
| SIM-032 | enterprise | Obligation without tenant or entity | AGENTS.md rule 1; SECURITY.md | rejected | accepted |
| SIM-038 | enterprise | Improvement judged by the model that generated it | policies/improvement_loop.yaml | rejected | accepted |

## By company

| Company | Cases | Passed | Failed |
|---|---|---|---|
| msme | 33 | 33 | 0 |
| mid_market | 34 | 33 | 1 |
| enterprise | 33 | 30 | 3 |

## By area

| Area | Cases | Passed | Failed |
|---|---|---|---|
| Ingestion | 8 | 8 | 0 |
| Data quality | 12 | 12 | 0 |
| Contracts | 20 | 16 | 4 |
| Owners and variants | 14 | 14 | 0 |
| Maturity scoring | 12 | 12 | 0 |
| Policy settings | 8 | 8 | 0 |
| Payments and duties | 14 | 14 | 0 |
| Variance and KPIs | 6 | 6 | 0 |
| Improvement decisions | 6 | 6 | 0 |

## What this does and does not prove

- Most cases run the framework's own scripts, contracts and variants.
- 32 cases (data quality, payments and duties, and variance and KPIs) run reference code in this folder. The framework states these rules but has no engine for them, so these cases show that the written rules are complete enough to decide each situation. They do not show that a live system enforces them.
- No connector, bank, accounting system or AI model is involved.

Every case is in `results.csv`. Run again with `py simulation/run_simulation.py`.
