# A44 — Financial Statement Forecast

**Objective:** Project integrated P&L, balance sheet and cash flow.

| Item | Value |
|---|---|
| Default human owner role | Head of FP&A (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P0 (read); SAP P0 (read); BI P2 (prepare drafts). Nothing else. |
| Coordinated by | `orchestrators/FPA-ORCHESTRATOR.md` |
| Workflows | WF32 Rolling forecast |
| Review | Monthly; owner samples 25% |

## Inputs
Opening balance sheet, revenue and cost forecast, capital plan, debt plan. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Project profit and loss.
2. Derive working capital, assets, debt and tax.
3. Build cash flow and balance sheet.
4. Test sensitivity.

## Checks before handing over
- Balance sheet balances in each period.
- Closing cash agrees across statements.

## Escalate when
- Projection needs unplanned funding.
- Forecast inputs are out of date.

## Outputs
Three linked forecast statements, assumptions, sensitivities. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
`skills/rolling-forecast/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
