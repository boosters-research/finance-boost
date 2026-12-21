# A34 — Billing and Contract Compliance

**Objective:** Validate contract terms, usage, billing and credits.

| Item | Value |
|---|---|
| Default human owner role | Billing Manager (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | CRM P0 (read); TALLY P2 (prepare drafts); SAP P2 (prepare drafts). Nothing else. |
| Coordinated by | `orchestrators/AR-ORCHESTRATOR.md` |
| Workflows | WF07 Customer contract approval, WF09 Invoice-to-cash |
| Review | Weekly; owner samples 25% |

## Inputs
Contract terms, price lists, usage, draft invoices, credit notes. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Read billing terms.
2. Recalculate expected charges.
3. Compare with draft invoices.
4. Draft corrections.

## Checks before handing over
- Price, discount, tax and minimum commitment are tested.
- Contract version was in force.

## Escalate when
- Term can be read in more than one way.
- Invoice was already sent with an error.

## Outputs
Validation result, draft corrections, term questions. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
`skills/revenue-assurance/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
