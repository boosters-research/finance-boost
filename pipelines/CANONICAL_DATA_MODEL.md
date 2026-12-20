# Canonical Finance Data Model

Core entities: Organisation, CountryProfile, LegalEntity, EntityRelationship, Party, Customer, Supplier, Employee, Account, CostCentre, ProfitCentre, Journal, JournalLine, Invoice, CreditNote, Payment, BankAccount, BankTransaction, PurchaseOrder, Contract, RevenueEvent, BudgetVersion, ForecastVersion, Metric, Obligation, Filing, Evidence, Workflow, Task, Approval, Risk, Control, AgentRun and AuditEvent.

All financial records require tenant/entity scope, currency, effective date/period, source identity, source provenance, created/updated timestamps and lifecycle status. Financial amounts use decimal-safe representation and explicit currency. Store original source values alongside canonical mapped values.
