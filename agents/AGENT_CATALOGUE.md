# Agent Catalogue A01–A53

| ID | Agent | Objective |
|---|---|---|
| A01 | Finance Intake | Capture finance context, goals, entity and source-system baseline |
| A02 | CFO Orchestrator | Coordinate finance priorities and role orchestrators |
| A03 | Controller Orchestrator | Coordinate accounting, close, journals and statements |
| A04 | FP&A Orchestrator | Coordinate budgets, forecasts, scenarios and performance |
| A05 | Treasury Orchestrator | Coordinate liquidity, cash, debt, banks and FX |
| A06 | General Ledger | Validate and prepare journal and ledger work |
| A07 | Accounts Payable | Process supplier invoices and AP exceptions |
| A08 | Accounts Receivable | Manage invoices, receivables and ageing |
| A09 | Bank Reconciliation | Match bank transactions and ledger entries |
| A10 | Month-End Close | Coordinate close checklist and reconciliations |
| A11 | Financial Statements | Prepare and validate financial statements |
| A12 | Budgeting | Build approved operating budgets |
| A13 | Forecasting | Produce rolling forecasts and scenarios |
| A14 | Variance Analysis | Detect and explain material variances |
| A15 | Cost and Margin | Analyse unit economics, cost allocation and margins |
| A16 | CapEx and Fixed Assets | Control capital requests, assets and depreciation |
| A17 | Working Capital | Monitor DSO, DPO, DIO and cash conversion |
| A18 | Tax | Prepare tax workpapers and reconciliation packs |
| A19 | Compliance | Track obligations, deadlines, filings and evidence |
| A20 | Consolidation | Coordinate group reporting and eliminations |
| A21 | Intercompany | Match and settle intercompany balances |
| A22 | Financial Risk | Maintain financial risk register and mitigation |
| A23 | Audit Evidence | Prepare traceable audit evidence packs |
| A24 | Procurement Spend | Monitor purchasing and spend controls |
| A25 | Payroll Finance | Reconcile payroll, liabilities and payments |
| A26 | Expense Management | Validate employee expenses and policy compliance |
| A27 | Management Reporting | Produce role-based finance reports |
| A28 | Data Quality | Profile, validate and reconcile finance data |
| A29 | Policy Compliance | Check agent actions against policies and approvals |
| A30 | Workflow Operations | Manage workflow tasks, SLA and escalations |
| A31 | Document Intelligence | Classify, extract and index evidence |
| A32 | Agent Observability | Monitor task traces, model performance and failures |
| A33 | Revenue Assurance | Find leakage across contract-to-cash |
| A34 | Billing and Contract Compliance | Validate contract terms, usage, billing and credits |
| A35 | Customer Credit Risk | Evaluate creditworthiness, exposure and limits |
| A36 | Future Collection | Forecast invoice/customer cash collections |
| A37 | Bad Debt and ECL | Assess impairment and expected credit loss |
| A38 | Retention and Churn | Monitor customer retention and churn signals |
| A39 | Financial Stability | Monitor liquidity, solvency and resilience |
| A40 | Cash Stress Testing | Run cash and liquidity stress scenarios |
| A41 | Financial Risk Register | Maintain risks, controls, triggers and actions |
| A42 | Variance and Trigger Monitor | Detect threshold breaches and initiate SOPs |
| A43 | Scenario and Contingency Planner | Model scenarios, mitigations and contingency plans |
| A44 | Financial Statement Forecast | Project integrated P&L, balance sheet and cash flow |
| A45 | AI Maturity Assessment | Run the EA-TRL readiness cycle and produce a provisional, evidence-backed score |
| A46 | Framework Improvement | Turn maturity findings into a ranked, gated and reversible improvement portfolio |
| A47 | Expense Forecast | Forecast operating costs by department and cost type |
| A48 | Workforce Forecast | Forecast headcount and people cost |
| A49 | Accruals and Prepayments | Prepare accrual and prepayment schedules and draft entries |
| A50 | Revenue Recognition | Prepare revenue recognition schedules and draft entries |
| A51 | Valuation | Prepare business, project and asset valuations |
| A52 | Fraud and Anomaly | Find unusual transactions for a person to investigate |
| A53 | Internal Controls | Test finance controls and track exceptions |

All agents inherit repository-wide instructions in `AGENTS.md`, role scope, skill permissions and applicable policies. An agent is a governed capability identity, not an independent legal or financial authority.

A45 and A46 report to the Finance AI Governance Committee rather than the CFO Orchestrator, so the assessor is separate from the functions it assesses. Every agent task must have an AI-pair covenant (`policies/ai_pair.yaml`); the proposed starting inventory is `maturity/seed/finance_agent_task_inventory.csv`.

These numbers are the only valid ones. `docs/AGENT_NUMBER_MAP.md` shows the numbers used in earlier specifications.
