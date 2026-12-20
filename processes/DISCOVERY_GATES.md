# Customer Discovery Gates

## Gate 0 — Pre-gate baseline
Organisation profile, entity chart, audited AFS, current YTD provisional baseline, bank sample, GL/CoA, AP/AR, compliance calendar, system inventory, owners and evidence index.

## Validation gates
- Gate 1 Governance, corporate structure and strategic finance. Includes naming the task owners; the gate cannot PASS while an enabled task has no owner.
- Gate 2 Product, revenue, customer and commercial.
- Gate 3 Procurement, supply chain, operations and working capital.
- Gate 4 Finance, accounting, treasury, tax and compliance.
- Gate 5 HR, payroll and workforce controls.
- Gate 6 IT, data, security and integrations.
- Gate 7 Enterprise, regulated, listed or three-lines assurance.

Tier: MSME uses Gates 1–5; mid-market uses Gates 1–6; enterprise/regulated/complex MNC uses Gates 1–7. Gate 0 is always the pre-gate baseline.

## Outcomes
PASS, PASS_WITH_ACTIONS, HOLD, FAIL, NOT_APPLICABLE, WAIVED_WITH_APPROVAL.

## Maturity
N/A or 0–4: absent, ad hoc, defined, managed, optimised. Record evidence confidence separately from maturity. Reassess on material growth, new country/entity, acquisition, debt, listing or regulated activity.

## AI readiness (EA-TRL)
The discovery gates assess the customer's finance operation. Readiness of the AI agent estate itself is assessed separately with the EA-TRL cycle (`processes/SOP_EA_TRL_ASSESSMENT.md`, WF41). Run it at Gate 6 (IT, data, security and integrations) and before enabling any L2 draft-preparation agent in production. Gate 6 should not PASS while pair coverage is below 100% for the agents being enabled.
