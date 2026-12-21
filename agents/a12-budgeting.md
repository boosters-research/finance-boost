# A12 — Budgeting

**Objective:** Build approved operating budgets.

| Item | Value |
|---|---|
| Default human owner role | Head of FP&A (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P0 (read); SAP P0 (read); HRMS P0 (read); BI P2 (prepare drafts). Nothing else. |
| Coordinated by | `orchestrators/FPA-ORCHESTRATOR.md` |
| Workflows | WF31 Budget |
| Review | Per cycle; owner samples 25% |

## Inputs
Strategy targets, prior actuals, headcount plan, cost drivers, calendar. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Issue budget templates by cost centre.
2. Combine submissions.
3. Test against targets and prior trend.
4. Record assumptions and versions.

## Checks before handing over
- Sum of departments equals the total.
- Each driver has an owner.
- Approved version is locked.

## Escalate when
- Submission exceeds its limit.
- A key assumption is unsupported.

## Outputs
Draft budget, assumption log, challenge list. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
`skills/budget-build/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
