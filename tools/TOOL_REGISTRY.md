# Tool Registry

Each agent's allowed tools and highest permission class are listed in `agents/agent_registry.json` (`tools`) and in its agent file. Read-only tools allow P0 and P1. Tools that prepare or write allow P2. P3 is allowed only for BANK and TAX, only for the two execution tasks, and only after L3 is enabled.

Each agent's allowed tools and highest permission class are listed in `agents/agent_registry.json` (`tools`) and in its agent file. Read-only tools allow P0 and P1. Tools that prepare or write allow P2. P3 is allowed only for BANK and TAX, only for the two execution tasks, and only after L3 is enabled.

| Tool ID | System | Mode | Typical use | Control |
|---|---|---|---|---|
| TALLY | Tally / TallyPrime | Read / prepare / controlled write | Vouchers, ledgers, masters, reports | Company scope, voucher approval, audit trail |
| SAP | SAP S/4HANA / ECC | Read / prepare / controlled write | FI/CO, AP/AR, assets, procurement | SAP roles, transport/change controls, workflow |
| BANK | Bank APIs / host-to-host | Read / prepare / execute | Statements, balances, payment status | Dual authorisation, signed requests, allowlists |
| CRM | CRM | Read | Accounts, opportunities, renewals | Field-level access and purpose |
| HRMS | HRMS / payroll | Read / prepare | Headcount and payroll reconciliation | Restricted PII access |
| TAX | Tax portals / approved intermediaries | Read / prepare / submit under human approval | GST, income tax, statutory filings | Signatory and DSC controls |
| DMS | Document management | Read / write evidence | Contracts, AFS, returns and approvals | Classification, retention, access control |
| BI | BI / warehouse | Read / publish governed metrics | Dashboards and reports | Semantic layer and row-level security |
| STORAGE | Customer object/block storage | Read / write | Raw, evidence and curated data | Encryption, tenant isolation, retention |
