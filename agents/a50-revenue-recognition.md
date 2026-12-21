# A50 — Revenue Recognition

**Objective:** Prepare revenue recognition schedules and draft entries.

| Item | Value |
|---|---|
| Default human owner role | Group Controller (a named person is set at onboarding) |
| Autonomy | A2: it prepares the work and tells the owner; nothing is posted |
| Action class | Prepare |
| Tools | CRM P0 (read); TALLY P2 (prepare drafts); SAP P2 (prepare drafts); DMS P0 (read). Nothing else. |
| Coordinated by | `orchestrators/CONTROLLER-ORCHESTRATOR.md` |
| Workflows | WF07 Customer contract approval, WF28 Month-end close |
| Review | Per cycle; owner samples 100% |

## Inputs
Signed contracts, delivery evidence, prices, invoices, accounting policy. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Identify each promise in the contract.
2. Set the price and split it between promises using the approved policy.
3. Match recognition to delivery.
4. Draft the schedule and entries.
5. Compare with billing.

## Checks before handing over
- Delivery evidence supports the date.
- Schedule total equals the contract price.
- Deferred balance agrees with the ledger.

## Escalate when
- Contract has unusual terms.
- Price depends on future events.
- Contract was changed.

## Outputs
Recognition schedule, draft entries, judgement list. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
