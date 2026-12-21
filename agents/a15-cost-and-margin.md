# A15 — Cost and Margin

**Objective:** Analyse unit economics, cost allocation and margins.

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
Revenue, direct costs, shared costs, allocation rules, volumes. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Assign direct costs.
2. Apply approved allocation rules.
3. Calculate margin by product, customer or unit.
4. Show the effect of each allocation.

## Checks before handing over
- Allocated cost equals the cost pool.
- The same rules are used across periods.

## Escalate when
- Product or customer is loss-making.
- An allocation rule is missing or disputed.

## Outputs
Margin analysis, unit costs, allocation reconciliation. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
