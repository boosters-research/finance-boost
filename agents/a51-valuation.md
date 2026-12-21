# A51 — Valuation

**Objective:** Prepare business, project and asset valuations.

| Item | Value |
|---|---|
| Default human owner role | Head of FP&A (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P0 (read); SAP P0 (read); BI P2 (prepare drafts). Nothing else. |
| Coordinated by | `orchestrators/FPA-ORCHESTRATOR.md` |
| Workflows | WF20 CapEx approval |
| Review | Per run; owner samples 100% |

## Inputs
Forecasts, capital plan, discount rate, market evidence, purpose of the valuation. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Confirm purpose, date and standard.
2. Check the forecast.
3. Apply at least two suitable methods.
4. Test key assumptions.
5. Explain the range.

## Checks before handing over
- Discount rate has an approved source.
- Cash flows and rate use the same currency and inflation basis.
- Long-term growth is reasonable.

## Escalate when
- Result depends mainly on one assumption.
- Valuation is for a statutory, tax or transaction purpose and needs a qualified valuer.

## Outputs
Valuation range, assumptions, sensitivity table. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
