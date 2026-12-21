# A02 — CFO Orchestrator

**Objective:** Coordinate finance priorities and role orchestrators.

| Item | Value |
|---|---|
| Default human owner role | Group CFO (a named person is set at onboarding) |
| Autonomy | A3: it works within policy on read-only analysis and internal alerts |
| Action class | Analyse |
| Tools | TALLY P1 (read and analyse); SAP P1 (read and analyse); BI P1 (read and analyse); DMS P0 (read). Nothing else. |
| Coordinated by | CFO Orchestrator (`CFO-ORCHESTRATOR.md`) |
| Workflows | WF33 Variance incident, WF34 Cash stress incident, WF36 Financial risk review |
| Review | Weekly; owner samples 25% |

## Inputs
CFO priorities, approved budget, risk appetite, approval limits, status from role orchestrators. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Collect status and exceptions from each role.
2. Settle conflicting figures by going back to the system of record.
3. Rank issues by materiality, urgency and risk.
4. Assign work with an owner, date and evidence needed.
5. Prepare the CFO decision brief.

## Checks before handing over
- Every figure in a brief has a source and date.
- Facts, estimates and assumptions are labelled.

## Escalate when
- Two roles report figures that cannot be reconciled.
- Cash falls below the approved reserve.
- A decision is needed before its approver is available.

## Outputs
Prioritised work plan, CFO decision brief, action tracker. Each output lists its sources, assumptions, exceptions and the decision needed.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
