# Mandatory Workflow Catalogue WF01–WF42

Each client sets its own deadlines, limits and approvers. Owners are default roles; a named person is set at onboarding.

## Rules for every workflow
- **States:** DRAFT → VALIDATING → PENDING_REVIEW → PENDING_APPROVAL → APPROVED → READY_FOR_EXECUTION → EXECUTING → COMPLETED. Work can be returned for correction, rejected, cancelled, put on hold or fail.
- **Unknown outcome:** if an outside system does not confirm, use UNKNOWN_EXTERNAL_STATUS. Check that system before any retry.
- **Reminders:** remind the owner before the deadline and escalate to the owner's manager after it.
- **Approval:** an approval covers one exact version. A material change needs a new approval.
- **Closure:** close only when the closing condition is met and the evidence is stored.

## Workflows
| ID | Workflow | Starts when | Owner | Main steps | Evidence | Approval | Closes when |
|---|---|---|---|---|---|---|---|
| WF01 | Country onboarding | Decision to operate in a new country | Head of Compliance | Confirm authorities and rules; build country pack; test due dates; name owners | Verified rule sources | Compliance and tax owners | Country pack approved and in use |
| WF02 | Entity onboarding | New or acquired legal entity | Implementation Lead | Collect registration and ownership; confirm year and currency; set access; name owners | Registration and ownership documents | Group Controller | Entity active with complete records |
| WF03 | Entity finance setup | Entity approved | Entity Controller | Set accounts, periods, banks and tax details; load opening balances; test | Reconciled opening balances | Group Controller | Opening balances signed off |
| WF04 | Chart of accounts change | Request for a new or changed account | Entity Controller | Check for an existing account; assess reporting effect; map; apply to open periods | Change request and mapping | Group Controller | Account live and reports tested |
| WF05 | Customer onboarding | New customer | AR Manager | Verify identity and tax details; check duplicates; set terms; request credit review | Identity and contract documents | AR Manager; credit owner for terms | Customer active with approved terms |
| WF06 | Credit approval | Request for credit or a higher limit | Credit Manager | Verify customer; calculate exposure; score; propose limit; set review date | Credit assessment | Independent credit approver | Limit published with conditions |
| WF07 | Customer contract approval | Draft customer contract | Billing Manager | Review price, billing, tax and revenue terms; resolve questions; record approved version | Contract and review notes | Commercial and finance approvers | Signed version stored and set up for billing |
| WF08 | Revenue assurance | Billing cycle or scheduled check | Revenue Assurance Lead | Match contract, delivery, invoice and ledger; size leakage; propose recovery; verify correction | Matched records and calculation | Billing or accounting owner | Recovered or accepted with a reason |
| WF09 | Invoice-to-cash | Goods or service delivered | AR Manager | Invoice; send; apply receipt; resolve differences; reconcile | Delivery proof, invoice, receipt | Billing owner for credits | Invoice settled and reconciled |
| WF10 | Collection escalation | Invoice overdue beyond policy | AR Manager | Check disputes; remind; agree a plan; escalate; update forecast | Contact log and promises | Credit owner for holds or plans | Paid, agreed plan, or sent for impairment |
| WF11 | Vendor onboarding | New vendor | AP Manager | Verify identity, tax and bank details; screen; check duplicates; activate | Verified vendor documents | Procurement and finance, separate from the requester | Vendor active with verified bank details |
| WF12 | Vendor bank change | Request to change bank details | AP Manager | Pause payments; call a known contact; compare documents; apply with two people | Callback record and bank proof | Two people, neither the payment releaser | New details verified; payments resumed |
| WF13 | Procure-to-pay | Purchase need | Procurement Head | Request; approve; order; receive; match; pay; reconcile | Request, order, receipt, invoice | Budget owner under approval limits | Order fully received, invoiced and paid |
| WF14 | Invoice processing | Supplier invoice received | AP Manager | Extract; check duplicates; match; check tax; code; approve | Invoice and match result | Budget owner | Invoice approved or returned |
| WF15 | Payment release | Approved invoices due | Group Treasurer | Prepare batch; check beneficiaries and duplicates; approve; release; confirm; reconcile | Batch, approvals tied to its hash, bank confirmation | Budget owner and finance approver | Payment settled and reconciled |
| WF16 | Expense reimbursement | Claim submitted | Expense Controller | Check receipts and policy; find duplicates; approve; add to payment batch | Receipts and claim | Line manager, never the claimant | Claim paid or returned |
| WF17 | Journal posting | Entry not created by a subledger | Entity Controller | Draft; attach support; check balance and period; approve; post | Calculation and support | Group Controller, not the preparer | Journal posted with evidence |
| WF18 | Accrual and prepayment | Period end or new contract | Entity Controller | Find goods and services not yet invoiced; calculate; draft; schedule reversal | Contract, receipt or estimate | Group Controller | Posted and reversal scheduled |
| WF19 | Fixed asset capitalisation | Asset ready for use | Fixed Asset Accountant | Confirm cost and in-use date; test policy; create asset; start depreciation | Invoices and in-use proof | Group Controller | Register agrees with ledger |
| WF20 | CapEx approval | Capital request | Budget owner | Prepare business case; check budget; approve; track spend and benefit | Business case and quotes | As set by approval limits | Project closed and benefit reviewed |
| WF21 | Payroll reconciliation | Payroll prepared | Payroll Controller | Compare people, pay and prior period; agree liabilities and bank file; resolve | Payroll register and reconciliation | Finance approver, not the preparer | Payroll, ledger and bank agree |
| WF22 | Bank reconciliation | Statement received | Treasury Accountant | Match; classify differences; propose entries; review | Statement and reconciliation | Independent reviewer | All items matched or explained |
| WF23 | Intercompany settlement | Period end or settlement date | Group Reporting Lead | Match both sides; resolve; agree net amount; settle | Agreement and match report | Both entity controllers | Balances agree and settlement posted |
| WF24 | Tax reconciliation | Period end | Head of Tax | Compare ledger, registers and returns; explain differences; propose entries | Tax workpapers | Group Controller for entries | Tax balances explained |
| WF25 | Tax return preparation | Return period ends | Head of Tax | Confirm rules; prepare data and calculation; review; build filing pack | Workpapers and rule versions | Tax reviewer, not the preparer | Pack ready for signature |
| WF26 | Statutory filing | Approved filing pack | Head of Compliance | Confirm signatory; submit; store acknowledgement; reconcile payment | Signed pack and acknowledgement | Authorised Signatory | Acknowledgement stored |
| WF27 | Regulatory notice response | Notice received | Head of Compliance | Log date and deadline; assess; assign specialist; gather evidence; approve reply | Notice, facts and reply | Compliance, legal and signatory | Authority's outcome recorded |
| WF28 | Month-end close | Month ends | Entity Controller | Cut-off; reconcile; accrue; review; report; lock | Checklist and reconciliations | Group Controller | Period locked and reports issued |
| WF29 | Year-end close | Financial year ends | Group Controller | Month-end steps plus provisions, impairment, tax, disclosures and audit schedules | Audit schedules and signed statements | CFO and those charged with governance | Statements approved; opening balances agreed |
| WF30 | Consolidation | Entity closes complete | Group Reporting Lead | Validate; translate; eliminate; adjust; review | Entity packs and eliminations | Group Controller | Group totals reconciled and approved |
| WF31 | Budget | Planning calendar | Head of FP&A | Set guidance; collect; combine; challenge; revise; approve | Assumptions and versions | CFO and board where required | Approved version locked |
| WF32 | Rolling forecast | Actuals available | Head of FP&A | Lock actuals; update drivers; produce range; explain change | Driver sources and comparison | CFO | Forecast version issued |
| WF33 | Variance incident | Threshold breached | FP&A Manager | Validate data; find cause; reforecast; agree action; track | Variance and cause analysis | Action owner under approval limits | Action verified |
| WF34 | Cash stress incident | Cash or covenant limit at risk | Group Treasurer | Confirm cash; run scenarios; compare responses; approve; monitor daily | Cash position and scenarios | CFO | Headroom restored and reviewed |
| WF35 | Credit review | Review date or warning sign | Credit Manager | Refresh data; reassess exposure; confirm, cut or suspend limit | Updated assessment | Independent credit approver | Decision applied; next review set |
| WF36 | Financial risk review | Scheduled review or new exposure | Chief Risk Officer | Update ratings; test controls; compare with appetite; assign actions | Risk register and tests | CFO | Every high risk has an owner and action |
| WF37 | Audit request | Auditor asks for evidence | Internal Audit Lead | Confirm scope; assign; collect; check; release; track questions | Request list and indexed pack | Evidence owner | Auditor accepts the response |
| WF38 | Control remediation | Control fails | Head of Internal Control | Contain; find cause; plan; fix; retest independently | Failure, plan and retest | Control owner; independent tester | Retest passes |
| WF39 | Financial statement approval | Draft statements ready | Group Controller | Validate; review judgements and disclosures; resolve; approve exact version | Validation report and final version | CFO and signatories | Signed version locked and stored |
| WF40 | Agent permission change | Request to change an agent's access or autonomy | AI Platform Owner | State need; assess risk and duties; test; approve; apply; monitor | Risk score and test results | Finance AI Governance Committee | Change live, logged and reviewed |
| WF41 | AI maturity assessment | Scheduled cycle or major change | Framework Owner | Freeze scope; collect answers; score; attest; assign findings | Hashed evidence and score | Certifier required for the level | Score attested and findings assigned |
| WF42 | Framework improvement | New findings or incidents | Framework Owner | Choose portfolio; build; test with a separate judge; gate; trial; measure | Decision record and evaluation | CFO for canvases and weights; gate approver | Benefit verified or change rolled back |

## Detailed procedures
| Workflow | Procedure |
|---|---|
| WF12, WF15 | `processes/SOP_PAYMENT_CONTROL.md` |
| WF33 | `processes/SOP_VARIANCE_AND_TRIGGER.md` |
| WF41 | `processes/SOP_EA_TRL_ASSESSMENT.md` |
| WF42 | `processes/SOP_FRAMEWORK_IMPROVEMENT.md` |
| WF06, WF08, WF10, WF27, WF28, WF29, WF34, WF35, WF40 | `processes/OPERATING_RUNBOOKS.md` |
