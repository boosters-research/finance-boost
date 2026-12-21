# User Guide

How to set up the framework for a client and use it day to day. For the design behind it, see `docs/FRAMEWORK_GUIDE.md`.

## What you can do today
The framework contains rules, agent instructions, data contracts, forms, checks and tests. You can use it to onboard a client, assign owners, set policies, score AI maturity, check records and plan improvements.

It does not yet include a running finance application, live connections to Tally, SAP or banks, or a service that runs the agents. Those are built for each deployment.

## Choose the company size
| | MSME | Mid-market | Enterprise |
|---|---|---|---|
| Onboarding gates | 0 to 5 | 0 to 6 | 0 to 7 |
| Agents | 22 | 46 | 53 |
| Task owners to name | Up to 11, one per sub-department | Up to 12, one per sub-department | 30, one per role |
| Main scope | Books, bank, cash and tax | Adds budgeting, treasury, payroll and credit | Adds group consolidation and the improvement loop |

A regulated, listed or complex multinational group uses the enterprise variant whatever its size. The variants in `config/variants/` are first drafts.

## Onboard a client
1. Copy `customers/IMPLEMENTATION_WORKSPACE_TEMPLATE/` to a private location for the client.
2. Copy `config/org.example.yaml` and enter the group, entities, financial year and currencies.
3. Complete Gate 0 using `INITIATOR.md`. Record each document in the evidence register.
4. Create the task owner form. Replace `msme` if needed:

   ```powershell
   py scripts/onboard_owners.py sheet msme customer-data/owners.csv
   ```

5. Enter a name and at least one of employee ID, email or mobile in each row. In a small company, the same person can appear in several rows.
6. Check the form:

   ```powershell
   py scripts/onboard_owners.py check msme customer-data/owners.csv
   ```

   If the same person holds duties that must stay separate, assign someone else. If that is not possible, document an exception with an independent reviewer and an expiry date, then enter its reference.
7. Review the risk factors in `maturity/seed/task_risk_declarations.csv` with each owner.
8. Replace the example approval limits in `policies/approval_matrix.example.yaml` with the client's own.
9. Complete the remaining gates in `processes/DISCOVERY_GATES.md`.
10. Meet every go-live condition in `DEPLOYMENT.md` before enabling any write action.

Keep names and contact details in `customer-data/`. Git ignores that folder.

## What each person does
| Person | Regular work | Start here |
|---|---|---|
| CFO | Review the decision brief; approve by limit; decide reassessments; sign improvement canvases | `templates/reports/CFO_DECISION_BRIEF.md` |
| Controller | Review journals and reconciliations; sign off the close | `processes/OPERATING_RUNBOOKS.md`, section 1 |
| Treasurer | Review daily cash; release approved payments | `processes/SOP_PAYMENT_CONTROL.md` |
| Task owner | Review drafts and samples; correct, approve or stop the agent | The agent's file in `agents/` |
| Policy administrator | Change policy values within approved limits | Settings, Policies in the canvas |
| Auditor | Read evidence, approvals and logs | `templates/registers/evidence-register.csv` |
| AI platform owner | Watch errors, cost and drift; suspend agents | `processes/OPERATING_RUNBOOKS.md`, section 11 |

## Review an agent's work
1. Check the entity, period, currency and data date.
2. Open the sources for the largest figures.
3. Read the exceptions and assumptions before the summary.
4. Confirm that totals reconcile.
5. Approve that exact version, return it with a reason, or escalate.

Never approve work you prepared. If the content changes after approval, approve it again.

## Autonomy levels
| Level | Meaning | Used for |
|---|---|---|
| A0 | Suggest only | Suspended tasks and anything unusual |
| A1 | Act after approval | Payments, filings, tax and compliance packs |
| A2 | Prepare a draft and notify the owner | Journals, reconciliations, budgets |
| A3 | Work within policy | Read-only monitoring, analysis and internal alerts |
| A4, A5 | Wider autonomy | Not allowed |

## Use the canvas
Open `docs/REGISTER_CANVAS.html` in a browser to read documents, preview registers, fix flagged cells and sign off. Edits stay in that browser until you export them. Exporting does not change the framework's files; save the exported file where it belongs.

To change a policy value, export it from Settings, then run:

```powershell
py scripts/policy_settings.py apply policy-settings-export.json --by "Your name" --reason "Why"
```

## Install a release
Download the framework zip, the `fb` executable for your computer and `SHA256SUMS` from the Releases page. Check the download with `certutil -hashfile <file> SHA256` and compare it with `SHA256SUMS`, unpack the zip, and run `fb help` inside the unpacked folder. Details and the release checklist are in `docs/RELEASE_PROCESS.md`.

## Set up the checking tools
Once per computer, from the framework folder:

```powershell
py -m venv .venv
```
```powershell
.venv\Scripts\python -m pip install -r scripts/requirements-dev.txt
```

Then run commands with `.venv\Scripts\python` instead of `py`. Without these tools the checks still run, but they skip date formats and full YAML parsing.

```powershell
.venv\Scripts\python scripts/validate_config.py config/org.example.yaml config/roles.example.yaml config/runtime.example.yaml
```

## Check a record
```powershell
py scripts/validate_record.py payment record.json
```

Use the contract name, such as `journal`, `invoice`, `bank_transaction`, `customer`, `vendor`, `payment` or `obligation`. `contracts/examples/` has a valid example of each. The command lists each problem, or prints `Valid.`

## Keep the registers
Every register is described in `templates/registers/registers.json`: its owner, its key and which fields must not repeat.

```powershell
fb register init customers\acme                                         # once per client
fb register append risk-register customers\acme\08_operations\registers\risk-register.csv row.json
fb register correct risk-register <file> row.json "Your name" "Why"
fb register check
```

`append` refuses a row with a missing or wrong value, and a row that repeats another (spaces and capital letters don't hide a repeat). `correct` replaces a row and keeps the old one in `register-change-log.csv`. Approvals, evidence and the task ledger can't be corrected: add a new row instead. Without the `fb` executable, use `py scripts/register.py` with the same arguments.

## Ask for a reassessment
If a task has more autonomy than its risk allows, maturity is capped at level 4.

1. A person adds a case to `templates/registers/reassessment-log.csv`, with the reason.
2. The CFO, or the CFO's agent, decides. The agent cannot decide a case about its own task.
3. The decision either keeps the cap or sets new risk scores, with a written reason.
4. Score again and pass the log with `--reassessments`. The cap lifts only if the new risk score allows the task's autonomy.

## Common problems
| Problem | Cause | What to do |
|---|---|---|
| Maturity level stays at 2 | Fewer than 95% of tasks have an owner | Complete the owner form and pass it with `--owners` |
| Maturity level stays at 3 | At least one task has no owner | Run the owner check |
| Maturity level stays at 4 | A task is above its risk ceiling, or a key control failed | Read the findings in the score output |
| "same person is …" | One person holds duties that must stay separate | Reassign one, or record an exception |
| Policy change rejected | The value is outside the approved limit | Use an allowed value, or request a policy change through WF40 |
| Payment record rejected after approval | It has no approval version or payload hash | Link the record to the exact version that was approved |
| Canvas check says it is stale | A source file changed | Run `py scripts/build_register_canvas.py` |

## Terms
| Term | Meaning |
|---|---|
| AI pair | An agent and the named person responsible for its work |
| Covenant | The record that sets the person, agent, task and autonomy limit |
| Delegation of Authority (DoA) | Who can approve what, and up to which amount |
| EA-TRL | The AI maturity scale, from 1 to 10 |
| Evidence | A stored document or record that proves a fact |
| Gate | A set of checks that must pass before the next stage |
| Idempotency key | A unique reference that stops the same action from running twice |
| Payload hash | A fingerprint that shows whether approved content has changed |
| Segregation of duties | Splitting work so one person cannot both make and approve a transaction |
| Tenant | One client's separate space in the system |
