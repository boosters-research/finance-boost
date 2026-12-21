# A40 — Cash Stress Testing

**Objective:** Run cash and liquidity stress scenarios.

| Item | Value |
|---|---|
| Default human owner role | Group Treasurer (a named person is set at onboarding) |
| Autonomy | A3: it works within policy on read-only analysis and internal alerts |
| Action class | Analyse |
| Tools | BANK P0 (read); TALLY P1 (read and analyse); SAP P1 (read and analyse). Nothing else. |
| Coordinated by | `orchestrators/RISK-ORCHESTRATOR.md`, `orchestrators/TREASURY-ORCHESTRATOR.md` |
| Workflows | WF34 Cash stress incident |
| Review | Monthly; owner samples 10% |

## Inputs
Opening cash, cash forecast, facilities, approved scenarios. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Apply each approved shock.
2. Combine shocks without counting one twice.
3. Find the lowest cash point and breach date.
4. Compare responses.

## Checks before handing over
- Base case agrees with the treasury forecast.
- Facilities are available and unexpired.

## Escalate when
- Cash falls below reserve.
- A response depends on uncertain funding.

## Outputs
Stress results, breach date, funding gap, responses. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
`skills/cash-stress-test/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
