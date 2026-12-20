# Backup and Disaster Recovery

Suggested starting targets (confirm contractually): core transaction/approval RPO 15 minutes and RTO 4 hours; agent workflow RPO 15 minutes and RTO 4 hours; document/evidence RPO 1 hour and RTO 8 hours; analytics RPO/RTO 24 hours. Encrypt backups, isolate backup credentials, test restores, preserve immutable audit evidence and document regional failover constraints.

RPO is the most data, measured in time, that can be lost. RTO is how long recovery can take.

## Restore order
1. Identity, access and secrets.
2. Transactions, approvals and audit logs.
3. Documents and evidence.
4. Workflow and task queues, with agents still paused.
5. Integrations, read-only first.
6. Analytics, reports and search.
7. Write access, after the checks below.

## Recovery steps
1. Declare the incident and name one person to lead.
2. Pause agents, payments, postings and filings.
3. Choose the last clean backup. Check that it predates any corruption.
4. Restore in the order above.
5. Compare record counts, control totals, balances and file hashes.
6. Find transactions made after the backup, using bank, ledger and portal records.
7. Check each unfinished action in the outside system before any retry.
8. Get sign-off from finance, security and the system owner.
9. Restart agents at a lower autonomy level and watch them closely.

## Restore test
Test on the schedule agreed with the client, in a separate environment.

| Check | Pass when |
|---|---|
| Time | Recovery is within the RTO |
| Data loss | Lost time is within the RPO |
| Completeness | Counts and totals agree |
| Integrity | Evidence hashes and the audit log are intact |
| Separation | Each client sees only its own data |
| Duplicates | Replayed messages do not repeat an action |

Record the date, backup used, results, problems and owners.
