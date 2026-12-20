# SOP: Payment Preparation and Release

1. Ingest payment request and source documents.
2. Validate entity, beneficiary, bank details, invoice/contract, tax, budget and duplicate status.
3. Verify vendor bank changes independently using an approved callback/control.
4. Calculate approval route from current DoA.
5. Bind approvals to transaction version and payload hash.
6. Confirm maker-checker and incompatible-role checks.
7. Submit only after explicit release authorisation.
8. Use idempotency key and check bank status before retry.
9. Reconcile settlement to bank statement and ledger.
10. Escalate unknown, rejected, partial or returned status.
