# Documentation Review

Reviewed on 21 December 2026. Question: could someone do the work using only these documents?

## Result
The policies, design and AI governance documents were already detailed. The day-to-day working documents were not. They have now been expanded. One conflict needs a decision, and some documents cannot be written until a client or system is chosen.

## What was thin and what changed
| Documents | Before | Now |
|---|---|---|
| 44 agent files | One identical text; only the title and objective differed | Own inputs, steps, checks, escalation points, outputs, owner, autonomy and workflows |
| 12 role orchestrators | One identical text | Own goal, agents, workflows, measures and escalation points |
| 10 finance skills | The same 8 general steps | A specific method, checks and a worked example with the expected answer |
| 42 workflows | A list of names | Trigger, owner, steps, evidence, approval and closing condition for each |
| Operating procedures | 4 procedures | 11 more runbooks, including close, treasury, credit, collections and notices |
| Incident and recovery runbooks | Under 100 words each | Severity levels, first actions, restore order and restore tests |
| 8 integration guides | The same checklist | Records used, mapping, reconciliation and what to watch for |
| User guide | None | Client onboarding, roles, review steps, common problems and terms |

## Where the content comes from
The runbooks, incident levels and recovery targets follow the master specification (MNC-FIN-PRD-001). Agent steps, skill methods and integration notes also use standard finance practice. They are working drafts. The owner of each process should review them before a client relies on them. Tax and legal content names no rates, thresholds or due dates, because those need a verified source.

## Decision needed: two agent lists
The master specification and this framework both list 44 finance agents, but the numbers do not match.

| Number | Master specification | This framework |
|---|---|---|
| A01 | Finance Supervisor | Finance Intake |
| A02 | Data Quality | CFO Orchestrator |
| A04 | Variance Analysis | FP&A Orchestrator |
| A06 | Revenue Forecast | General Ledger |
| A12 | Accounts Payable | Budgeting |
| A22 | Tax | Financial Risk |
| A33 to A44 | Mostly the same | Mostly the same |

These agents in the specification have no agent of their own here: Expense Forecast, Workforce Forecast, Accruals and Prepayments, Revenue Recognition, Valuation, Fraud and Anomaly, and Internal Controls. Other agents cover parts of some of them.

**Recommendation:** keep this framework's numbers, because the contracts, tests and size variants use them. Add a cross-reference to the specification, then decide which missing agents you need. Fraud and Anomaly, and Revenue Recognition, look most useful.

## Not written yet
| Document | Waiting for |
|---|---|
| API and deployment guide | The application and hosting choice |
| India country pack | Verified rules and a qualified tax and compliance reviewer |
| Field-level mapping for Tally and SAP | Access to a client's system or a sample export |
| Client policies, such as credit and revenue recognition | Each client's decisions |
| Training material for each role | The redesigned size variants |
| Onboarding screens (UX pack, part 1) | The missing source file |
