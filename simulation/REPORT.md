# Company simulation: 100 test cases

Run on 21 December 2026. **100 passed, 0 failed.** All companies, people and figures are fictional.

Expected results come from the framework's written rules, so a failure is a rule the framework states but does not enforce.

The first run had 6 failures; all are now fixed (see `CHANGELOG.md`).


## By company

| Company | Cases | Passed | Failed |
|---|---|---|---|
| msme | 33 | 33 | 0 |
| mid_market | 34 | 34 | 0 |
| enterprise | 33 | 33 | 0 |

## By area

| Area | Cases | Passed | Failed |
|---|---|---|---|
| Ingestion | 8 | 8 | 0 |
| Data quality | 12 | 12 | 0 |
| Contracts | 20 | 20 | 0 |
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
