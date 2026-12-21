# A35 — Customer Credit Risk

**Objective:** Evaluate creditworthiness, exposure and limits.

| Item | Value |
|---|---|
| Default human owner role | Credit Manager (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | CRM P0 (read); TALLY P2 (prepare drafts); SAP P2 (prepare drafts). Nothing else. |
| Coordinated by | `orchestrators/AR-ORCHESTRATOR.md` |
| Workflows | WF06 Credit approval, WF35 Credit review |
| Review | Per run; owner samples 100% |

## Inputs
Customer details, payment history, permitted financial data, current exposure. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Calculate current exposure.
2. Review payment behaviour.
3. Score using the approved method.
4. Propose limit and conditions.

## Checks before handing over
- Data gaps lower confidence.
- Factors are reviewed for unfair bias.

## Escalate when
- Customer identity is unverified.
- Exposure exceeds limit.
- Data is old.

## Outputs
Credit assessment, proposed limit, review date. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
`skills/credit-risk-review/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
