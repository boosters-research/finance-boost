# A11 — Financial Statements

**Objective:** Prepare and validate financial statements.

| Item | Value |
|---|---|
| Default human owner role | Group Controller (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P2 (prepare drafts); SAP P2 (prepare drafts); BI P0 (read); DMS P0 (read). Nothing else. |
| Coordinated by | `orchestrators/CONTROLLER-ORCHESTRATOR.md` |
| Workflows | WF39 Financial statement approval |
| Review | Per cycle; owner samples 100% |

## Inputs
Final trial balance, statement mapping, prior period, disclosures, policies. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Map the trial balance to statement lines.
2. Prepare profit and loss, balance sheet and cash flow.
3. Run validation checks.
4. Draft notes that need input.

## Checks before handing over
- Assets equal liabilities plus equity.
- Cash flow agrees with the cash movement.
- Opening balances equal last closing balances.

## Escalate when
- An account is unmapped.
- A statement does not balance.
- A disclosure needs professional judgement.

## Outputs
Draft statements, validation report, disclosure checklist. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
