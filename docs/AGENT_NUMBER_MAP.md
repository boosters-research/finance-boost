# Agent Number Map

The only valid agent numbers are A01 to A53 in `agents/AGENT_CATALOGUE.md`. Use this page to read older notes or copies of the specifications. The current files were corrected on 21 December 2026.

A number in an old copy can mean a different agent today. For example, the old A04 was Variance Analysis, which is now A14.

## Master specification and intake specification, before version 1.1
| Old | Old name | Now | Name |
|---|---|---|---|
| A01 | Finance Supervisor | A02 | CFO Orchestrator |
| A02 | Data Quality | A28 | Data Quality |
| A03 | Budgeting | A12 | Budgeting |
| A04 | Variance Analysis | A14 | Variance Analysis |
| A05 | FP&A | A04 | FP&A Orchestrator |
| A06 | Revenue Forecast | A13 | Forecasting |
| A07 | Expense Forecast | A47 | Expense Forecast |
| A08 | Workforce Forecast | A48 | Workforce Forecast |
| A09 | CapEx Planning | A16 | CapEx and Fixed Assets |
| A10 | Scenario Planning | A43 | Scenario and Contingency Planner |
| A11 | Transaction Classification | A06 | General Ledger |
| A12 | Accounts Payable | A07 | Accounts Payable |
| A13 | Accounts Receivable | A08 | Accounts Receivable |
| A14 | Reconciliation | A09 | Bank Reconciliation |
| A15 | Accruals and Prepayments | A49 | Accruals and Prepayments |
| A16 | Revenue Recognition | A50 | Revenue Recognition |
| A17 | Fixed Assets | A16 | CapEx and Fixed Assets |
| A18 | Financial Close | A10 | Month-End Close |
| A19 | Consolidation | A20 | Consolidation |
| A20 | Treasury | A05 | Treasury Orchestrator |
| A21 | Working Capital | A17 | Working Capital |
| A22 | Tax | A18 | Tax |
| A23 | Financial Statements | A11 | Financial Statements |
| A24 | Cash Flow | A05 | Treasury Orchestrator |
| A25 | Valuation | A51 | Valuation |
| A26 | Financial Risk | A22 | Financial Risk |
| A27 | Fraud and Anomaly | A52 | Fraud and Anomaly |
| A28 | Internal Controls | A53 | Internal Controls |
| A29 | Audit | A23 | Audit Evidence |
| A30 | Compliance | A19 | Compliance |
| A31 | Management Reporting | A27 | Management Reporting |
| A32 | Finance Operations | A30 | Workflow Operations |
| A33 | Revenue Assurance | A33 | Revenue Assurance |
| A34 | Billing and Contract Compliance | A34 | Billing and Contract Compliance |
| A35 | Customer Credit Risk | A35 | Customer Credit Risk |
| A36 | Future Collection | A36 | Future Collection |
| A37 | Bad Debt and ECL | A37 | Bad Debt and ECL |
| A38 | Customer Retention and Churn | A38 | Retention and Churn |
| A39 | Financial Stability Monitor | A39 | Financial Stability |
| A40 | Cash Stress Testing | A40 | Cash Stress Testing |
| A41 | Financial Risk Register | A41 | Financial Risk Register |
| A42 | Variance and Trigger Monitor | A42 | Variance and Trigger Monitor |
| A43 | Scenario and Contingency Planner | A43 | Scenario and Contingency Planner |
| A44 | Financial Statement Forecast | A44 | Financial Statement Forecast |

## Word document, before 21 December 2026
Its 48 roles were narrower, so several can now belong to one agent.

| Old | Role | Now | Name |
|---|---|---|---|
| AG-001 | Finance Intake Agent | A01 | Finance Intake |
| AG-002 | Finance Data Quality Agent | A28 | Data Quality |
| AG-003 | Chart of Accounts Agent | A06 | General Ledger |
| AG-004 | Journal Preparation Agent | A06 | General Ledger |
| AG-005 | Accrual and Prepayment Agent | A49 | Accruals and Prepayments |
| AG-006 | General Ledger Review Agent | A06 | General Ledger |
| AG-007 | Bank Reconciliation Agent | A09 | Bank Reconciliation |
| AG-008 | Balance Sheet Reconciliation Agent | A10 | Month-End Close |
| AG-009 | Intercompany Agent | A21 | Intercompany |
| AG-010 | Month-End Close Agent | A10 | Month-End Close |
| AG-011 | Year-End Close Agent | A10 | Month-End Close |
| AG-012 | Financial Statements Agent | A11 | Financial Statements |
| AG-013 | Consolidation Agent | A20 | Consolidation |
| AG-014 | FP&A Agent | A04 | FP&A Orchestrator |
| AG-015 | Revenue Forecast Agent | A13 | Forecasting |
| AG-016 | Cost and  | A15 | Cost and Margin |
| AG-017 | Workforce Cost Agent | A48 | Workforce Forecast |
| AG-018 | CapEx | A16 | CapEx and Fixed Assets |
| AG-019 | Scenario Planning Agent | A43 | Scenario and Contingency Planner |
| AG-020 | Variance Analysis Agent | A14 | Variance Analysis |
| AG-021 | Working Capital Agent | A17 | Working Capital |
| AG-022 | Cash Forecast Agent | A05 | Treasury Orchestrator |
| AG-023 | Treasury Operations Agent | A05 | Treasury Orchestrator |
| AG-024 | FX and Interest Risk Agent | A05 | Treasury Orchestrator |
| AG-025 | Debt and Covenant Agent | A39 | Financial Stability |
| AG-026 | Accounts Receivable Agent | A08 | Accounts Receivable |
| AG-027 | Credit Risk Agent | A35 | Customer Credit Risk |
| AG-028 | Collections Agent | A36 | Future Collection |
| AG-029 | Revenue Assurance Agent | A33 | Revenue Assurance |
| AG-030 | Billing and Revenue Recognition Agent | A50 | Revenue Recognition |
| AG-031 | Accounts Payable Agent | A07 | Accounts Payable |
| AG-032 | Vendor Risk Agent | A07 | Accounts Payable |
| AG-033 | Payment Control Agent | A53 | Internal Controls |
| AG-034 | Expense Audit Agent | A26 | Expense Management |
| AG-035 | Fixed Asset Agent | A16 | CapEx and Fixed Assets |
| AG-036 | Tax Data Agent | A18 | Tax |
| AG-037 | Tax Compliance Agent | A18 | Tax |
| AG-038 | Transfer Pricing Agent | A18 | Tax |
| AG-039 | Compliance Monitoring Agent | A19 | Compliance |
| AG-040 | Audit Evidence Agent | A23 | Audit Evidence |
| AG-041 | Financial Risk Agent | A41 | Financial Risk Register |
| AG-042 | Credit Loss / ECL Agent | A37 | Bad Debt and ECL |
| AG-043 | Financial Stability Agent | A39 | Financial Stability |
| AG-044 | Financial Reporting Agent | A27 | Management Reporting |
| AG-045 | Investor Reporting Agent | A27 | Management Reporting |
| AG-046 | Finance Policy Agent | A29 | Policy Compliance |
| AG-047 | Finance Audit Agent | A53 | Internal Controls |
| AG-048 | Regulatory Change Agent | A19 | Compliance |

## Agents added from the specifications
A47 Expense Forecast, A48 Workforce Forecast, A49 Accruals and Prepayments, A50 Revenue Recognition, A51 Valuation, A52 Fraud and Anomaly, and A53 Internal Controls. Their risk factors are proposals to confirm with each task owner at onboarding.
