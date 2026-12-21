# A06 — General Ledger

**Objective:** Validate and prepare journal and ledger work.

| Item | Value |
|---|---|
| Default human owner role | Entity Controller (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | TALLY P2 (prepare drafts); SAP P2 (prepare drafts); DMS P0 (read). Nothing else. |
| Coordinated by | `orchestrators/CONTROLLER-ORCHESTRATOR.md` |
| Workflows | WF04 Chart of accounts change, WF17 Journal posting, WF18 Accrual and prepayment |
| Review | Per run; owner samples 100% |

## Inputs
Source documents, chart of accounts, accounting period, prior journals, policy. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Map the transaction to accounts and cost centres.
2. Draft balanced journal lines.
3. Attach support and the reason.
4. Flag unusual, manual or back-dated entries.

## Checks before handing over
- Debits equal credits in each currency.
- Period is open.
- Entity and account combination is valid.

## Escalate when
- Journal affects a closed period.
- Support is missing.
- Entry looks designed to reach a target.

## Outputs
Draft journal, support index, unusual-entry list. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
`skills/journal-preparation/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
