# Corporate Finance Agentic Framework — Detailed Guide

| Field | Value |
|---|---|
| Document | FRAMEWORK_GUIDE |
| Describes | Framework release 0.1.0 (starter pack) plus the 0.2.0 AI-governance additions |
| Written | 15 December 2026 |
| Scope | Everything in this folder: the framework scaffold, its reference specifications and the Improvement Plan |
| Status | Descriptive. It records what exists. It is not a policy and does not approve anything. |

---

## 1. What the framework is

The Corporate Finance Agentic Framework is a **platform-agnostic, India-first, globally expandable reference implementation** for running corporate finance with governed AI agents. It covers FP&A, accounting and close, treasury, receivables and revenue assurance, payables and procurement, payroll, tax and statutory compliance, audit, financial risk and executive reporting.

It is a **scaffold and reference pack, not a production application**. It defines contracts, policies, roles, agents, skills, processes and templates. Connectors, legal applicability rules, accounting mappings, thresholds, model credentials and customer approvals must be configured and tested per deployment (README, "Important implementation boundary").

### 1.1 Design principles

| Principle | Where it is enforced |
|---|---|
| Evidence first: every material output traces to source records | AGENTS.md rules 2–5, 10; ADR-012; `templates/registers/evidence-register.csv` |
| Human accountability: agents prepare, people approve | GOVERNANCE.md autonomy L0–L4; `policies/autonomy.yaml`; ADR-006 |
| Plan, Current and Forecast are never mixed | AGENTS.md rule 4; ADR-005; `templates/finance/THREE_PLANS.md` |
| Entity scope and least privilege | `policies/data_access.yaml`; ADR-009; SECURITY.md |
| Deterministic arithmetic; LLMs explain, code calculates | MODEL-POLICY.md; ADR-011 |
| Provider and runtime neutrality | ARCHITECTURE.md; ADR-001/002/003 |
| Approvals bound to an immutable payload hash | GOVERNANCE.md "Approval integrity"; ADR-010; `contracts/payment.schema.json` |
| Idempotent writes; check status before retry | AGENTS.md rule 8; ADR-018; `runbooks/INCIDENT_RESPONSE.md` |
| No hidden chain-of-thought in logs | AGENTS.md rule 10; ADR-019 |
| Country packs, never a false global legal rule | ADR-020; DATA-RETENTION.md |

---

## 2. Folder contents at a glance

| Area | Files | Purpose |
|---|---|---|
| Root standards | `README.md`, `AGENTS.md`, `ARCHITECTURE.md`, `GOVERNANCE.md`, `DEPLOYMENT.md`, `SECURITY.md`, `DATA-RETENTION.md`, `MODEL-POLICY.md`, `CHANGELOG.md`, `LICENSE` | Operating rules and non-functional standards |
| Entry prompts | `INITIATOR.md`, `CFO-ORCHESTRATOR.md`, `prompts/` | How a deployment starts and how work is coordinated |
| Orchestration | `orchestrators/` (12 role orchestrators) | Functional coordination under the CFO Orchestrator |
| Agents | `agents/` (A01–A53, registry, catalogue) | Governed capability identities |
| Skills | `skills/` (13 skills) | Bounded, versioned business procedures |
| Tools and integrations | `tools/`, `integrations/` (8 adapters) | Connector contract, tool registry, adapter specs |
| Contracts | `contracts/` (10 JSON Schemas) | Provider-neutral task, event and record schemas |
| Data | `pipelines/` | Ingestion path, canonical model, quality rules |
| Policies | `policies/` (8 files) | Policy-as-code: autonomy, permissions, approvals, SoD, data access, model routing, AI-pair, improvement loop |
| Processes | `processes/` | Discovery gates, SOPs, workflow catalogue WF01–WF42 |
| Reporting | `reports/` | Three-level reporting architecture and KPI dictionary |
| Templates | `templates/` | Registers (CSV), finance plan templates, CFO decision brief |
| Assurance | `evaluations/`, `tests/`, `runbooks/` | Evaluation plan, tests, incident and DR runbooks |
| Configuration | `config/` | Tenant, role and runtime examples |
| Customer delivery | `customers/IMPLEMENTATION_WORKSPACE_TEMPLATE/` | Per-customer workspace (folders 01–09) |
| Tooling | `scripts/` | Repository, config, ingestion, maturity and decision tooling |
| AI maturity (0.2.0) | `maturity/` | EA-TRL instrument, intake form, finance overlay, seed inventory, examples |
| Reference inputs | `*.txt`, `*.docx`, `*.xlsx`, `Improvement Suggestion/` | Source specifications the scaffold was built from (section 13) |

---

## 3. Operating rules (AGENTS.md)

Every agent inherits ten mandatory rules:

1. Identify tenant, group, country, legal entity, financial year, reporting currency and data-as-of date **before** analysis.
2. Treat a source as authoritative only within its declared system-of-record scope.
3. Preserve raw payloads and provenance; never silently overwrite source facts.
4. Separate and label Plan, Current/Actual and Forecast.
5. Never fabricate documents, evidence, approvals, balances, legal requirements, citations or system status.
6. Do not post journals, alter master data, release payments, amend bank mandates, submit returns or make external commitments without a permitted tool, a policy and a valid human approval.
7. Apply least privilege, entity scope, purpose limitation and segregation of duties.
8. Use idempotency keys for all writes; check execution status before retrying.
9. Escalate ambiguity, materiality breaches, missing evidence, stale data, control failures and conflicting records.
10. Produce a concise decision summary, calculations, assumptions, sources, exceptions and required human actions; never expose hidden chain-of-thought.

The **task protocol** is: read the skill, policy and entity configuration → validate inputs → plan with dependencies and approval gates → do read-only work first and prepare changes separately → validate against schemas and reconciliation rules → store output, provenance, policy and model versions and audit events → route approvals to authorised people (never approve your own proposal) → close only when postconditions and evidence are satisfied.

**Repository changes** require tests for new skills, schemas, policies and scripts; updates to `CHANGELOG.md`, `docs/DECISIONS.md` and ownership records; and no secrets, personal data samples or production exports in source control.

---

## 4. Architecture (ARCHITECTURE.md)

### 4.1 Seven logical layers

| # | Layer | Contents |
|---|---|---|
| 1 | Experience | Leadership, manager and executive workspaces; API and conversational interfaces |
| 2 | Orchestration | Initiator, CFO Orchestrator, role orchestrators, task planner, event router |
| 3 | Agent / skill | A01–A53 agents invoking versioned, bounded skills |
| 4 | Policy and approval | Identity, RBAC/ABAC, Delegation of Authority (DoA), SoD, autonomy, model/tool policy, approval service |
| 5 | Integration | MCP-compatible tool adapters, APIs, webhooks, batch import/export; RPA only where approved |
| 6 | Data | Immutable raw landing, validated staging, canonical finance model, curated marts, semantic metrics, evidence store |
| 7 | Platform | Tenant isolation, secrets, observability, queue/event bus, scheduler, backup, DR, deployment controls |

### 4.2 Model and runtime neutrality
Business logic, skills, schemas and policies must not depend on one LLM. A **provider adapter** maps the canonical task contract to the selected runtime. OpenRouter is treated as a routing layer; Claude Code, Gemini CLI, OpenClaw, Hermes and similar products as runtime hosts; model APIs as inference providers. A consumer chat UI is not a production automation runtime.

### 4.3 Canonical task lifecycle
`CREATED → VALIDATING → PLANNED → READY → RUNNING → OUTPUT_VALIDATION → PENDING_HUMAN_REVIEW → APPROVED / CHANGES_REQUESTED → EXECUTING (only if authorised) → POSTCHECK → COMPLETED`

Exception states: `BLOCKED`, `FAILED`, `TIMED_OUT`, `CANCELLED`, `ESCALATED`, `REQUIRES_RECONCILIATION`.

### 4.4 Data zones
RAW (immutable source payloads) → STAGING (parsed, typed, quarantined) → CANONICAL (mapped entities, accounts, parties, transactions, obligations) → CURATED (reconciled, business-ready) → SEMANTIC (governed KPIs with access control). EVIDENCE holds source documents, approvals, filings, audit packs and provenance.

### 4.5 Deployment patterns
Customer cloud (customer owns account, keys, storage, network); provider-managed cloud (isolated tenant, contractual data-processing controls); self-hosted; hybrid (sensitive records stay with the customer, approved metadata or aggregates may be shared).

---

## 5. Governance and control (GOVERNANCE.md)

### 5.1 Governance bodies
- **Finance AI Governance Committee**: CFO sponsor, Controller, FP&A, Treasury, Tax/Compliance, Internal Audit, InfoSec, Privacy, Technology/AI owner. Since 0.2.0 it also owns the EA-TRL cycle (WF41) and the improvement loop (WF42).
- **Model Risk Review**: model owner, independent validator, finance domain owner, risk/compliance.
- **Change Approval**: system owner, process owner, security reviewer, affected entity approver.

### 5.2 Agent autonomy levels

| Level | Meaning | Default (`policies/autonomy.yaml`) |
|---|---|---|
| L0 | Observe, ingest, classify, monitor | Allowed within read scope |
| L1 | Analyse and recommend | Allowed with source citations |
| L2 | Prepare draft journals, payment batches, filings, master-data changes | Allowed only as drafts; this is the default maximum for finance writes and external commitments |
| L3 | Execute a pre-approved, policy-bounded action | **Disabled** until explicitly enabled; needs human approval, limits and post-checks |
| L4 | Autonomous material decision or uncontrolled financial execution | **Prohibited** |

Payment execution always needs human approval; statutory submission always needs an authorised signatory.

### 5.3 Tool permission classes (`policies/tool_permissions.yaml`)

| Class | Name | Requires |
|---|---|---|
| P0 | Read | Authenticated identity, tenant scope, entity scope |
| P1 | Analyse | P0 + approved skill |
| P2 | Propose | P1 + output validation + evidence |
| P3 | Execute | P2 + explicit tool grant + valid human approval + SoD pass + idempotency key + post-check |

Deny by default.

### 5.4 Mandatory control gates
Entity and tenant scope; source provenance and freshness; data quality and reconciliation; materiality and thresholds; role and authority; SoD; approval version lock; idempotency and execution status; post-execution confirmation and reconciliation.

### 5.5 Approval integrity
An approval binds to an immutable transaction version and payload hash. A material change to entity, beneficiary, bank account, amount, currency, purpose, invoice/contract or category invalidates it (`templates/registers/approval-register.csv` carries `transaction_version` and `payload_hash`).

### 5.6 Model governance and auditability
Every model records purpose, owner, provider/version, inputs, assumptions, evaluation period, limitations, approved and prohibited uses, validation, backtesting, drift, approval and next review. The audit trail keeps task, data access, calculation, tool call, approval, exception, policy version, model version, output and post-action events; it stores decision summaries and reproducible evidence, not private reasoning.

### 5.7 Other policies

| File | Content |
|---|---|
| `policies/approval_matrix.example.yaml` | Illustrative DoA: supplier payment (budget owner + finance approver; maker-checker, mandate check, beneficiary verification) and tax payment (tax owner + authorised signatory). No universal thresholds. |
| `policies/segregation_of_duties.yaml` | Incompatible pairs: vendor master vs payment release; payment initiator vs final approver; journal preparer vs final approver; bank rec preparer vs final reviewer; tax return preparer vs statutory signatory. Since 0.2.0 also generator vs judge, assessor vs assessed owner, proposer vs promotion approver, covenant owner vs final approver of the same transaction. Exceptions need documentation, an independent reviewer and an expiry. |
| `policies/data_access.yaml` | Deny by default; scope by tenant, country, legal entity, department, classification and purpose. Sensitive classes: bank credentials, payroll PII, tax identifiers, customer personal data, secrets. |
| `policies/model_routing.example.yaml` | Low-sensitivity → approved pool; confidential finance → contractually approved enterprise provider; restricted personal or bank data → customer-hosted or explicitly approved only. Fallback disabled until a schema regression test passes. |
| `policies/ai_pair.yaml` (0.2.0) | AI-pair mandate: every automated task needs a named human owner and a covenant (section 12). |
| `policies/improvement_loop.yaml` (0.2.0) | Self-improvement rules: build order, generator–judge separation, promotion gate, canary, non-relaxable constraints. |

---

## 6. Starting a deployment

### 6.1 Organisation Initiator (`INITIATOR.md`)
Collects, one topic at a time: group and countries; legal entities, forms, ownership and jurisdictions; financial year, functional and reporting currencies; industry and business model; deployment choice; greenfield or brownfield; finance systems (Tally, SAP, Oracle, Dynamics, spreadsheets), banking, CRM, HRMS and document stores; accountable executives; residency, retention, security and access constraints.

**Gate 0 baseline** asks for no more than about two high-value documents per department: corporate profile and entity chart; latest audited financial statements and current FY-to-date management accounts or trial balance; a bank statement or feed sample; chart of accounts and a GL export; customer and vendor masters with AR/AP ageing; compliance calendar and last filed evidence; system inventory, data owners and access constraints. India-first: last completed audited FY plus current FY-to-date provisional figures; never assume the FY or legal applicability.

**Outputs:** organisation and entity context; data source register and evidence index; gate plan and maturity baseline; risk, issue, assumption and dependency registers; finance operating model and role map; CFO Orchestrator work plan; readiness decision. A gate is never claimed passed without evidence, and a customer declaration is not independent verification.

### 6.2 Discovery gates (`processes/DISCOVERY_GATES.md`)
Gate 0 is always the baseline. Validation gates: 1 governance and corporate structure; 2 product, revenue and commercial; 3 procurement, supply chain and working capital; 4 finance, accounting, treasury, tax and compliance; 5 HR and payroll; 6 IT, data, security and integrations; 7 enterprise, regulated, listed or three-lines assurance.

| Tier | Gates |
|---|---|
| MSME | 1–5 |
| Mid-market | 1–6 |
| Enterprise / regulated / listed / complex MNC | 1–7 |

Outcomes: `PASS`, `PASS_WITH_ACTIONS`, `HOLD`, `FAIL`, `NOT_APPLICABLE`, `WAIVED_WITH_APPROVAL` (a waiver needs a named approver, rationale, expiry and compensating control). Maturity is rated N/A or 0–4 and recorded separately from evidence confidence. Reassess on material growth, a new country or entity, an acquisition, new debt, a listing or regulated activity. Since 0.2.0 the EA-TRL cycle runs at Gate 6 for the AI estate itself.

The two TOGAF workbooks in the root (`TOGAF_100_Process_Onboarding_Discovery_Framework.xlsx` with MSME, mid-size and large-enterprise discovery sheets plus Gate 0, 100-process mapping and scoring guides; and the 2025-final / 2026-provisional compliance variant) are the detailed question banks behind these gates.

---

## 7. Orchestration

### 7.1 CFO Orchestrator (`CFO-ORCHESTRATOR.md`)
The CFO's governed chief-of-staff. Objectives: protect liquidity, solvency, profitability and control; improve forecast quality, cash conversion and revenue integrity; keep books, close, reporting and consolidation reliable; make obligations visible, owned and evidenced; surface deviations early; keep an auditable Plan–Current–Forecast view.

**Operating cycle (10 steps):** establish scope and freshness → read CFO priorities, budget, risk appetite, DoA and policy versions → request role status → reconcile conflicting metrics → prioritise by materiality, urgency, risk, dependency and value → assign tasks with owners, dates, evidence and approval path → review recommendations, separating facts from estimates → present the CFO decision brief (`templates/reports/CFO_DECISION_BRIEF.md`) → track approved actions → close only with evidence.

**Delegation:** Controller (policy, journals, close, statements); FP&A (budget, forecast, scenarios); Treasury (liquidity, banking, debt, FX, cash stress); AR/Revenue (billing, assurance, credit, collections); AP/Procurement (vendors, invoices, spend, payment preparation); Tax/Compliance (obligations, returns, filings); Audit/Risk (controls, evidence, risk register); Reporting (dashboards).

**Prohibited:** self-approval, bypassing DoA, turning an unverified source into a fact, instructing payment or filing without valid approval, hiding uncertainty.

### 7.2 Role orchestrators (`orchestrators/`)
Twelve: AP, AR, Audit, Compliance, Controller, FP&A, Payroll, Procurement, Reporting, Risk, Tax, Treasury. Each file names its goal, human owners, agents, workflows, measures and escalation points. All follow the same eight-step protocol (read skill and policy → validate data → decompose with owners → read-only first, drafts for changes → reconcile and run controls → escalate exceptions → submit to the CFO Orchestrator or authorised human → record evidence and postconditions) and the same guardrails. `prompts/ROLE_ORCHESTRATOR_TEMPLATE.md` is the runtime prompt with placeholders for tenant, entity scope, mission, objectives, policies, allowed skills, allowed tools and autonomy ceiling.

---

## 8. Agents (`agents/`)

An agent is a **governed capability identity, not a legal or financial authority**. Each agent file sets out its own inputs, steps, checks, escalation points, outputs, owner role and autonomy. All agents also share the same basic contract: inputs (scope, period, policies, data, evidence, owner, output schema); responsibilities (validate scope and provenance, use only assigned skills and tools, separate facts from estimates, list exceptions with evidence, escalate approvals); prohibited actions (self-approval, uncontrolled writes, payment release, statutory filing, legal conclusions, silent data changes); outputs (structured result, confidence and limitations, exceptions, evidence index, next actions, audit metadata).

| Group | Agents |
|---|---|
| Intake and orchestration | A01 Finance Intake · A02 CFO Orchestrator · A03 Controller Orchestrator · A04 FP&A Orchestrator · A05 Treasury Orchestrator |
| Core accounting | A06 General Ledger · A07 Accounts Payable · A08 Accounts Receivable · A09 Bank Reconciliation · A10 Month-End Close · A11 Financial Statements |
| Planning and performance | A12 Budgeting · A13 Forecasting · A14 Variance Analysis · A15 Cost and Margin · A16 CapEx and Fixed Assets · A17 Working Capital |
| Tax, compliance, group | A18 Tax · A19 Compliance · A20 Consolidation · A21 Intercompany |
| Risk, audit, spend, people | A22 Financial Risk · A23 Audit Evidence · A24 Procurement Spend · A25 Payroll Finance · A26 Expense Management |
| Platform and control | A27 Management Reporting · A28 Data Quality · A29 Policy Compliance · A30 Workflow Operations · A31 Document Intelligence · A32 Agent Observability |
| Revenue and credit | A33 Revenue Assurance · A34 Billing and Contract Compliance · A35 Customer Credit Risk · A36 Future Collection · A37 Bad Debt and ECL · A38 Retention and Churn |
| Stability and foresight | A39 Financial Stability · A40 Cash Stress Testing · A41 Financial Risk Register · A42 Variance and Trigger Monitor · A43 Scenario and Contingency Planner · A44 Financial Statement Forecast |
| AI governance (0.2.0) | A45 AI Maturity Assessment · A46 Framework Improvement |
| Added from the master specification (0.5.0) | A47 Expense Forecast · A48 Workforce Forecast · A49 Accruals and Prepayments · A50 Revenue Recognition · A51 Valuation · A52 Fraud and Anomaly · A53 Internal Controls |

`agents/agent_registry.json` is the machine-readable list; `agents/AGENT_CATALOGUE.md` is the human index.

---

## 9. Skills (`skills/`)

A skill is a bounded, versioned capability with owner, risk tier, required inputs, output contract, its own method, checks, a worked example with the expected answer, a guardrail and acceptance criteria.

| Skill | Purpose | Key guardrail |
|---|---|---|
| bank-reconciliation | Reconcile bank statement or feed lines to cash ledger entries | No journal posting; proposed adjustments need Controller review |
| journal-preparation | Prepare a draft journal with calculations and evidence | Never post directly unless separately enabled and approved |
| budget-build | Bottom-up budget by entity, cost centre and period | Approved baseline is versioned and never overwritten |
| rolling-forecast | Rolling forecast with scenario and confidence | A forecast is never labelled actual |
| month-end-close | Coordinate close tasks, reconciliations, accruals and review | Close cannot be final while material controls are unresolved |
| revenue-assurance | Test contract-to-cash completeness and find leakage | No autonomous revenue recognition or invoicing |
| credit-risk-review | Customer risk, exposure and recommended credit limit | Missing data lowers confidence; the credit owner approves |
| future-collection | Invoice-level collection probability, amount and date | Predictions are forecasts, not promises or receipts |
| cash-stress-test | Liquidity under downside and combined scenarios | Restricted cash is never assumed fungible |
| compliance-obligation-review | Assess configured obligations and filing readiness | Applicability needs a verified country pack and an accountable reviewer |
| ea-trl-maturity-assessment (0.2.0) | Score AI readiness | Deterministic engine only; no self-certification |
| ai-pair-covenant-review (0.2.0) | Verify human–AI pairing and autonomy | Role names are not owners |
| framework-improvement-cycle (0.2.0) | Run one AFIP cycle | Phase 2 disabled; no self-approval |

---

## 10. Data, integration and contracts

### 10.1 Ingestion (`pipelines/INGESTION_PIPELINE.md`)
**Batch:** source register → connector → immutable RAW → malware/file validation → parsing/OCR → STAGING → schema/type validation → canonical mapping → duplicate detection → reconciliation → quality gate → CURATED → semantic metrics → agent access.
**Event:** webhook → signature/authentication → replay protection → schema validation → durable queue → idempotent consumer → canonical event → workflow → audit event.
**Required metadata:** source system, record ID, timestamps, extraction job, tenant, entity, schema version, file hash, classification, transformation version, quality status, evidence reference.
**Quarantine:** invalid, ambiguous, duplicate or out-of-scope records are quarantined with reason, owner, resolution and reprocessing history; never silently discarded.

### 10.2 Quality rules (`pipelines/QUALITY_RULES.yaml`)
Q001 entity scope required (critical); Q002 currency required for amounts; Q003 journals balance (critical); Q004 invoice duplicate detection; Q005 bank transaction uniqueness; Q006 source provenance. `scripts/ingestion_quality_check.py` is a sample CSV checker for the four mandatory provenance columns.

### 10.3 Canonical model (`pipelines/CANONICAL_DATA_MODEL.md`)
Organisation, CountryProfile, LegalEntity, EntityRelationship, Party, Customer, Supplier, Employee, Account, CostCentre, ProfitCentre, Journal, JournalLine, Invoice, CreditNote, Payment, BankAccount, BankTransaction, PurchaseOrder, Contract, RevenueEvent, BudgetVersion, ForecastVersion, Metric, Obligation, Filing, Evidence, Workflow, Task, Approval, Risk, Control, AgentRun, AuditEvent. Every financial record carries tenant/entity scope, currency, effective period, source identity and provenance, timestamps and lifecycle status; amounts are decimal-safe; original source values are stored next to mapped values.

### 10.4 Contracts (`contracts/`)

| Schema | Required fields | Notes |
|---|---|---|
| `task.schema.json` | task_id, tenant_id, entity_id, skill_id, created_at, inputs, permission_class | Carries autonomy_level, approval_ref, idempotency_key, trace_id |
| `event.schema.json` | event_id, event_type, tenant_id, entity_id, occurred_at, source | Correlation ID optional |
| `payment.schema.json` 3.0.0 | payment_id, tenant_id, entity_id, beneficiary_id, amount (positive decimal text), currency (3 capital letters), purpose, status | From APPROVED onwards, approval_version and payload_hash are also required |
| `obligation.schema.json` 2.0.0 | obligation_id, tenant_id, entity_id, jurisdiction, category, owner, due_date, status, rule_version | Categories: statutory, regulatory, contractual, board/governance, internal policy, optional management |
| `journal`, `invoice`, `bank_transaction`, `customer`, `vendor` (0.7.0) | tenant_id, entity_id, source_system, source_record_id and the record's own fields | Decimal amounts as text; journals must balance; invoice total = net + tax; approvals required before posting or paying |
| 0.2.0 additions | `ai_pair_covenant`, `pair_task_ledger_entry`, `audit_response`, `readiness_score`, `maturity_finding`, `improvement_change` | See section 12 |

Contract changes follow `contracts/README.md`: backward-compatible additions preferred; breaking changes need a new major version, migration plan, contract tests and consumer sign-off.

### 10.5 Tools and integrations
`tools/CONNECTOR_CONTRACT.md` requires every connector to declare ID, vendor, version, operations, permission class, entity scope, classifications, auth method, rate limits, idempotency, pagination, webhook signature, retry policy, error taxonomy, audit events, health checks and owner; read and write are separate and execute is never exposed without policy and approval. `tools/TOOL_REGISTRY.md` lists TALLY, SAP, BANK, CRM, HRMS, TAX, DMS, BI and STORAGE with mode and control. `integrations/` holds one adapter spec each for Tally, SAP, banking, CRM, HRMS, tax portals, document storage and BI, with the same configuration checklist and go-live tests (connection, scope, extraction, schema, reconciliation, failure/replay, access denial, audit log).

---

## 11. Processes, reporting, templates and operations

### 11.1 Workflows and SOPs
`processes/WF_CATALOGUE.md` lists the mandatory workflows WF01–WF42 (country and entity onboarding, CoA change, customer and vendor lifecycle, credit, revenue assurance, invoice-to-cash, procure-to-pay, payment release, journals, accruals, assets, payroll, bank rec, intercompany, tax, statutory filing, regulatory notices, month/year-end close, consolidation, budget, forecast, variance and cash-stress incidents, credit and risk reviews, audit requests, control remediation, statement approval, agent permission change; plus WF41 AI maturity assessment and WF42 framework improvement). Each must declare trigger, scope, owner, steps, dependencies, evidence, SLA, reminders, escalation, approval gates, version and closure.

| SOP | Essence |
|---|---|
| `SOP_PAYMENT_CONTROL.md` | Validate entity, beneficiary, bank details, invoice, tax, budget, duplicates; independent callback for bank changes; DoA route; approvals bound to payload hash; maker-checker; release only after explicit authorisation; idempotency key and bank-status check before retry; reconcile settlement |
| `SOP_VARIANCE_AND_TRIGGER.md` | Variance = (actual − baseline)/|baseline|·100 with absolute materiality near zero; percentage points vs relative change for rates; persistence and materiality thresholds; incident → root cause → reforecast → risk register → DoA approval → controlled action → evidence. Illustrative thresholds only |
| `SOP_EA_TRL_ASSESSMENT.md` (0.2.0) | WF41, section 12 |
| `SOP_FRAMEWORK_IMPROVEMENT.md` (0.2.0) | WF42, section 12 |

### 11.2 Reporting (`reports/`)
Three levels: **Leadership** (CFO/CXO: P&L, balance sheet, cash, 13-week liquidity, budget vs actual, forecast, margins, working capital, revenue quality, covenants, compliance, top risks); **Manager** (KPI and OKR scorecards, variance, SLA, backlog, ageing, exceptions); **Executive** (task-level: assignments, due items, approvals, evidence needed, validation failures). Drill-down runs leadership → country → entity → function → KPI → transaction/evidence, permission-filtered. `KPI_DICTIONARY.csv` defines DSO, cash runway, forecast accuracy, close duration, collection forecast accuracy and task SLA.

### 11.3 Templates
Registers (CSV): approval, close checklist, compliance obligation, customer onboarding, evidence, financial assumptions, risk, source system, trigger, vendor onboarding; and since 0.2.0 AI-pair covenant, pair task ledger, oversight sampling plan, maturity finding and improvement change. Finance templates: `THREE_PLANS.md` (operating and financial plan; revenue and collection plan; financial stability and risk plan) and `SCENARIO_LIBRARY.md` (revenue downside, collection delay, bad debt, retention, cost inflation, FX, interest, funding disruption, combined). `CFO_DECISION_BRIEF.md` is the decision template.

Since 0.6.0 every register (20, including the KPI dictionary, the policy change log and the new register change log) is described in `templates/registers/registers.json`: owner role, owning agent, key, business fields that must not repeat, required fields, types and allowed values (taken from the matching contract where one exists). `scripts/register.py` is the only writer (AGENTS.md rule 11): `init` copies the templates into a client workspace, `append` refuses invalid rows and duplicates, `correct` replaces a row and logs the old one, and `check` validates a file or every template and seed. The pair task ledger's `prev_entry_hash` chain is built on append and verified on check.

### 11.4 Operations
`DEPLOYMENT.md` phases R0 discover and govern → R1 secure foundation → R2 ingest and normalise → R3 core finance → R4 FP&A and treasury → R5 risk and compliance → R6 agentic operations → R7 scale and optimise, with separate greenfield and brownfield paths (brownfield: inventory, profile, map, preserve source IDs, reconcile opening balances, parallel close and shadow forecasts, cut over by module after signed reconciliation) and go-live criteria (named owners, approved policies and DoA, reconciled balances, tested scopes and SoD, connector failure/replay, approval paths, restore and incident drills, signed UAT). `runbooks/INCIDENT_RESPONSE.md` (detect, stop capability, scope, check external writes, notify, reconcile, recover idempotently, record, re-enable after sign-off) and `runbooks/DR_AND_BACKUP.md` (starting RPO 15 min / RTO 4 h for transactions and workflows; evidence 1 h / 8 h; analytics 24 h). `SECURITY.md` and `DATA-RETENTION.md` set the baselines (tenant isolation everywhere, SSO/MFA, deny-by-default RBAC+ABAC, encryption, private endpoints, no secrets in Git or prompts, signed webhooks, separate read/prepare/execute identities, dual control for bank details, payments, filings and privileged config; record-class-specific retention with legal hold and evidenced deletion).

### 11.5 Assurance
`evaluations/EVALUATION_PLAN.md`: task success, grounding, evidence completeness, schema validity, reproducibility, policy compliance, permissions, abstention, exceptions, latency, cost and resilience, plus finance-specific checks (balanced journals, reconciliation precision/recall, forecast error and interval coverage, collection calibration, credit discrimination and fairness, ECL vs realised loss, leakage precision, obligation applicability reviewed by a qualified owner, payment idempotency and approval integrity). No model is promoted on one aggregate score. `tests/README.md` lists unit, contract, integration, security, workflow, model and UAT layers.

### 11.6 Configuration and customer workspace
`config/org.example.yaml` (tenant, group, entities with Indian April–March FY by default, governance owners to assign before go-live); `config/roles.example.yaml` (group CFO, entity controller, treasury operator, payment approver, auditor); `config/runtime.example.yaml` (adapter mode, queue, event bus, MCP, environments dev → DR, customer storage, provider routing with fallback disabled). The customer workspace template has folders 01 discovery to 08 operations, plus 09 AI maturity since 0.2.0.

Releases (since 0.6.0): each version is a tag and a GitHub release with the framework zip and tar.gz, standalone `fb` executables for Windows, Linux and macOS, and `SHA256SUMS`. `fb` runs the framework's tools against an unpacked folder. The process, version rules and the release checklist are in `docs/RELEASE_PROCESS.md`.

---

## 12. AI governance layer (added in 0.2.0 from the Improvement Plan)

The Improvement Plan (`Improvement Suggestion/`) adds a way to measure and improve the agent estate itself. Implementation details and the plan review are in `docs/IMPROVEMENT_IMPLEMENTATION.md`; in short:

| Concept | What it means here | Files |
|---|---|---|
| EA-TRL 1–10 | Readiness level of the AI estate = min(score band, criteria level, hard caps) across 114 checks in 12 weighted dimensions | `maturity/instrument/ea_trl_v1.json`, `scripts/ea_trl_scoring.py` |
| Intake | One role-routed form, 122 fields, max 18 per role, 3 touchpoints and 1 meeting | `maturity/intake/intake_form_v1.json`, `processes/SOP_EA_TRL_ASSESSMENT.md` |
| AI-pair covenant | Every automated task has a named human owner, an agent version and an autonomy level within its risk ceiling | `policies/ai_pair.yaml`, `contracts/ai_pair_covenant.schema.json`, `maturity/policy/ai_pair_finance_overlay.json` |
| A0–A5 vs L0–L4 | Task autonomy (A) is capped by the finance maximum for its action class: execute ≤ A1, prepare ≤ A2, analyse/observe ≤ A3, A5 prohibited | overlay JSON |
| Improvement loop | Findings → hypothesis → decision (canvases + utility model) → isolated evaluation with a different judge model → gate → canary → benefit | `policies/improvement_loop.yaml`, `scripts/decision_model.py`, `Improvement Suggestion/06_Canvases.html` |

Note the two different "L" scales: framework **autonomy** L0–L4 (per action) and **EA-TRL** levels 1–10 (per enterprise). This guide always writes the latter as "EA-TRL n".

---

### 12.1 Changing policy values
Advanced users (role `policy_administrator`) change values in the canvas under Settings, Policies, or directly with `py scripts/policy_settings.py set <key> <value> --by "Name" --reason "Why"`. `show` lists the settings and their limits. The script rejects anything outside the approved limits, updates the policy files together and logs the change. It records the name given but does not verify it, so a deployment must enforce the role in its identity system.

### 12.2 Assigning task owners
Owners are collected from each client at onboarding (Gate 1), not stored in the framework. One person can own every task in a sub-department, and a small company can give several sub-departments to the same person. The enterprise form has one row per role.

1. `py scripts/onboard_owners.py sheet msme customer-data/owners.csv` creates the form (`msme`, `mid_market` or `enterprise`).
2. Fill in a name plus at least one of employee ID, email or mobile for each row.
3. `py scripts/onboard_owners.py check msme customer-data/owners.csv` reports missing owners and one person holding duties that must stay separate, such as paying and recording invoices. A documented exception goes in `sod_exception_ref`; `policies/segregation_of_duties.yaml` also requires an independent reviewer and an expiry date.

 Save the filled copy in `customer-data/` (excluded from source control) and pass it to the scoring engine with `--owners`.

## 13. Reference specifications in the folder

These are inputs the scaffold was derived from. They are much larger than the scaffold and describe the full target product.

| File | Content |
|---|---|
| `Corporate Finance and Accounting Boost.txt` (MNC-FIN-PRD-001 v1.1, 21 Dec 2026) | Master product specification: vision, scope, group/country/entity architecture, roles and access, interaction catalogue, modules, three plans, calculation standards, canonical data model, workflow engine, the agent catalogue, orchestration, memory and observability, close controls, revenue/credit/collections, treasury, India-first tax and compliance, documents and evidence, integrations, security, runbooks, incidents, KPIs, testing, a Phase 0–6 implementation roadmap with a P0 backlog, production operations and prohibited behaviour |
| `Finance Boost.txt` | Product spec for adaptive client intake, Plan–Current–Forecast and the periodic governance workflow builder (MECE segmentation, minimum intake formats, editability rules, payment approval and periodic workflow catalogues, India recordkeeping) |
| `Finance Boost 2.txt` … `Finance Boost 5.txt` | UX handoff pack parts 1–5: product architecture, roles, navigation, journeys and global screens (part 1, written on 21 December 2026 because the original was missing); onboarding and organisation setup; finance, accounting, treasury, reporting and consolidation screens (UX-29…47); compliance, tax, filings, documents, audit evidence and workflows; dashboards, AI/agent UX, design system, accessibility, security, error states, QA and UAT. Part 1 was missing and was written from the other parts and the master specification. Screen numbers are unique across the pack; part 4 uses the prefix UX-C. |
| `Agentic AI Framework for Corporate Finance.docx` | Narrative framework document (about 138k characters) |
| `TOGAF_*.xlsx` (2 files) | 100-process discovery question banks by organisation size, with Gate 0, process mapping and scoring guides |
| `Improvement Suggestion/` 00–06 | The Improvement Plan: D22–D25 data models, EA-TRL audit and scoring, stakeholder interaction model, intake form, AFIP/KBVS scope with decision model; 06 canvases page added in 0.2.0 |

---

## 14. How to validate the folder

```powershell
py scripts/validate_repository.py
```
```powershell
py scripts/validate_config.py config/org.example.yaml
```
```powershell
py scripts/build_maturity_instrument.py --check
```
```powershell
py tests/run_tests.py
```

```powershell
py simulation/run_simulation.py
```
```powershell
py scripts/build_register_canvas.py
```

Open `docs/REGISTER_CANVAS.html` in a browser to preview and proof every register and info document. Re-run the build after changing a register, contract or doc; the test suite fails if the canvas is stale.

With the dev tools in `.venv`, run `.venv\\Scripts\\python -m pytest tests`. `tests/run_tests.py` runs the same tests with the standard library. With dev dependencies installed (`scripts/requirements-dev.txt`), `py -m pytest tests` runs the same suite.

---

## 15. Known gaps (reviewed 21 December 2026)

| # | Gap | Effect | Next step |
|---|---|---|---|
| G1 | No running application, agent service or live connectors | The framework can guide and check work, but cannot run finance operations by itself | Build per `DEPLOYMENT.md`, phases R1 to R6 |
| G2 | Payment, approval and separation rules have no production engine | The simulation tests reference code, not a live control | Build the policy and approval service in phase R6 |
| G3 | Country rules are not included | Tax and filing due dates cannot be calculated | Build and verify the India country pack with a qualified reviewer |
| G5 | Size variants are first drafts | Agent choice and owner groups may not fit a client | Redesign with real client examples |

Closed since the first review: missing UX pack part 1; no tool allowlist per agent; no contracts for journals, invoices, bank transactions, customers and vendors; shallow config validation; different agent numbers in the specifications; generic agent, orchestrator and skill files; unreadable skill headers; missing tenant and approval rules in the payment and obligation contracts.
