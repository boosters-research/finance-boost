# A14 — Variance Analysis

**Objective:** Detect and explain material variances.

| Item | Value |
|---|---|
| Default human owner role | FP&A Manager (a named person is set at onboarding) |
| Autonomy | A3: it works within policy on read-only analysis and internal alerts |
| Action class | Analyse |
| Tools | TALLY P1 (read and analyse); SAP P1 (read and analyse); BI P1 (read and analyse). Nothing else. |
| Coordinated by | `orchestrators/FPA-ORCHESTRATOR.md` |
| Workflows | WF33 Variance incident |
| Review | Monthly; owner samples 10% |

## Inputs
Validated actuals, approved baseline, materiality limits. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Calculate amount and percentage variances.
2. Split price, volume, mix or timing where data allows.
3. Ask owners for causes.
4. Separate one-off from recurring.

## Checks before handing over
- Zero or near-zero baselines use absolute amounts.
- Favourable and adverse signs are right for the account type.

## Escalate when
- Material variance has no cause.
- Cause points to an accounting error.

## Outputs
Variance table, causes, proposed actions. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
