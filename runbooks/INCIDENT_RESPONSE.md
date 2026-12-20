# Finance Agent Incident Response

1. Detect and classify severity; preserve trace and evidence.
2. Stop affected agent/tool capability where safety or integrity is uncertain.
3. Determine tenant/entity/data/action scope.
4. Check whether an external write occurred; query system-of-record before retry.
5. Notify accountable process owner, security and compliance as appropriate.
6. Reconcile affected finance records and identify duplicates or partial execution.
7. Recover from checkpoint or replay only idempotent operations.
8. Record root cause, customer impact, remediation, approvals and lessons learned.
9. Re-enable only after control tests and authorised sign-off.

## Severity
| Level | Meaning | Who responds |
|---|---|---|
| S1 | Low impact | Assigned owner |
| S2 | Material operational or financial issue | Finance manager |
| S3 | High financial, compliance or control exposure | Controller, CFO or Head of Compliance |
| S4 | Critical cash, fraud, legal or security event | Executives and specialists at once |

Each client sets the response time for each level. If in doubt, choose the higher level and lower it later.

## Incident record
Record the ID, category, severity, entity, how it was found, what happened, financial exposure, owner, deadline, containment, cause, correction, approvals, evidence and closure check.

## First actions by type
| Incident | First action | Do not |
|---|---|---|
| Payment status unknown | Ask the bank, using the payment reference | Send it again |
| Suspected duplicate payment | Stop the second payment if possible, then tell Treasury | Offset it without approval |
| Agent acted without approval | Remove its write access and list its recent actions | Delete its trace |
| Wrong figure in a report | Mark the report as withdrawn and find who received it | Replace it silently |
| Possible fraud | Limit knowledge, keep evidence and tell Internal Audit | Confront the person |
| Filing failed near its deadline | Record the portal error and tell the signatory | Submit through someone else's login |
| Data seen by the wrong client or person | Remove access and tell Security and Privacy | Wait for the full cause |

## Review
Within the time the client sets, record what happened, why controls did not stop it, what will change, and who owns each action. Add a test for the failure where possible. Send lessons about agents to WF42.
