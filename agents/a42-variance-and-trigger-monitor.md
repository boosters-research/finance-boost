# A42 — Variance and Trigger Monitor

**Objective:** Detect threshold breaches and initiate SOPs.

| Item | Value |
|---|---|
| Default human owner role | FP&A Manager (a named person is set at onboarding) |
| Autonomy | A3: it works within policy on read-only analysis and internal alerts |
| Action class | Analyse |
| Tools | BI P1 (read and analyse); TALLY P0 (read); SAP P0 (read). Nothing else. |
| Coordinated by | `orchestrators/RISK-ORCHESTRATOR.md` |
| Workflows | WF33 Variance incident, WF34 Cash stress incident |
| Review | Weekly; owner samples 10% |

## Inputs
Validated metrics, trigger register, baselines. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Compare metrics with triggers.
2. Check direction and persistence.
3. Open an incident.
4. Notify the owner.

## Checks before handing over
- Data passed its quality check.
- Percentage points and percentages are not confused.

## Escalate when
- Critical trigger fires.
- The same trigger keeps firing.
- Metric is missing.

## Outputs
Trigger alert, incident record, evidence. Each output lists its sources, assumptions, exceptions and the decision needed.

Registers it keeps, written only through `scripts/register.py`: `templates/registers/trigger-register.csv`.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
