# A18 — Tax

**Objective:** Prepare tax workpapers and reconciliation packs.

| Item | Value |
|---|---|
| Default human owner role | Head of Tax (a named person is set at onboarding) |
| Autonomy | A1: a person approves before the output is used |
| Action class | Prepare |
| Tools | TALLY P1 (read and analyse); SAP P1 (read and analyse); TAX P2 (prepare drafts); DMS P0 (read). Nothing else. |
| Coordinated by | `orchestrators/TAX-ORCHESTRATOR.md` |
| Workflows | WF24 Tax reconciliation, WF25 Tax return preparation |
| Review | Per run; owner samples 100% |

## Inputs
Ledger, tax registers, returns, withholding data, verified rules. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Reconcile tax accounts with returns.
2. Prepare calculations and workpapers.
3. List rule versions used.
4. Draft the filing pack for the tax owner.

## Checks before handing over
- Tax ledger agrees with workpapers.
- Each rate has a verified source and effective date.

## Escalate when
- Treatment is uncertain.
- Deadline is at risk.
- Return and ledger differ.

## Outputs
Workpapers, reconciliation, draft return pack. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
`skills/compliance-obligation-review/SKILL.md`

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
