# Operating Runbooks

Step-by-step procedures for the work that happens most often or carries the most risk. They are adapted from the master specification (MNC-FIN-PRD-001, sections 17 to 25). Each client sets its own deadlines, limits and approvers, and the process owner reviews the runbook before first use.

In every runbook, agents prepare and people approve.

## 1. Month-end close (WF28)
**Owner:** Entity Controller. **Starts:** the accounting period ends. **Agents:** A03, A06, A09, A10, A11.

1. Open the close cycle and announce the cut-off.
2. Confirm that each source system has sent complete data.
3. Reconcile payables, receivables, bank and payroll.
4. Prepare accruals and prepayments.
5. Check revenue recognition, fixed assets and inventory.
6. Reconcile tax and match intercompany balances.
7. Review unusual and manual journals.
8. Produce the trial balance and compare it with the subledgers.
9. Draft the statements and run balance sheet and cash flow checks.
10. Explain material variances.
11. Resolve exceptions, or have a named person accept them.
12. Get the Controller's review and the required approvals.
13. Lock the period, issue reports and store the evidence.

**Done when:** critical reconciliations are complete, material journals are approved, no critical check fails and the period lock is confirmed.

**If a task is late:** tell the Controller which reports it affects. Do not skip the task or enter an unsupported balancing figure.

## 2. Year-end close (WF29)
**Owner:** Group Controller. Complete the month-end steps, then:

1. Confirm the accounting policies for the year.
2. Complete year-end adjustments, tax provisions and impairment reviews.
3. Review provisions and possible liabilities.
4. Confirm intercompany balances in writing.
5. Prepare audit schedules and the disclosure checklist.
6. Get statutory approvals and signatures.
7. Agree the closing balances with next year's opening balances.
8. Store the signed statements and audit evidence.

## 3. Daily treasury (WF22, WF34)
**Owner:** Group Treasurer. **Agents:** A05, A09, A36, A40.

1. Load balances and statements. Confirm each account's owner and currency.
2. Separate restricted cash.
3. Reconcile bank movements.
4. Add expected receipts and approved payments, including payroll, tax, debt and capital spending.
5. Update the 13-week forecast and explain changes.
6. Test the minimum reserve, covenant headroom and currency exposure.
7. Propose funding or transfers and get approval.
8. After approved action, confirm the result with the bank.
9. Issue the daily cash report.

**If cash is below reserve:** start section 4 the same day.

## 4. Cash stress incident (WF34)
**Owner:** Group Treasurer. **Approver:** CFO.

1. Confirm available cash directly with the bank data.
2. Find the cause and the first date the reserve or covenant is breached.
3. Run the approved scenarios. Do not count the same shock twice.
4. List responses with cash effect, cost, time needed and risk.
5. Get the CFO's decision.
6. Monitor daily until headroom is restored.
7. Record the outcome and update the scenario library.

**Report:** scenario version, opening and restricted cash, lowest balance and date, funding gap, covenant headroom, responses and model limits.

## 5. Revenue assurance (WF08)
**Owner:** Revenue Assurance Lead. **Agents:** A33, A34.

1. Load contracts, orders, delivery, usage, invoices and credit notes.
2. Confirm that the data is complete and from the same period.
3. Match contracts to billable activity.
4. Compare price, discount, billing frequency and minimum commitment.
5. Find delivered but unbilled items, and billed but unsupported items.
6. Compare invoices with recognised revenue and the ledger.
7. Estimate the leakage and assign an owner.
8. Get approval before changing billing or accounts.
9. Verify the correction. Record what was recovered and what remains.

## 6. Customer credit review (WF06, WF35)
**Owner:** Credit Manager. **Agent:** A35.

1. Verify the customer's identity and group.
2. Collect permitted financial and payment data.
3. Calculate current exposure, including undelivered orders.
4. Review payment behaviour, stability and concentration.
5. Score the customer. List data gaps and confidence.
6. Propose a limit and conditions.
7. Get independent approval.
8. Publish the limit and set the next review date.
9. Watch for overdue balances and warning signs.

## 7. Collections (WF10)
**Owner:** AR Manager. **Agents:** A08, A36.

1. Confirm the invoice is due, correct and not disputed.
2. Send the first reminder approved by the client.
3. Contact the customer. Record the reason and any promise to pay.
4. If a promise is missed, escalate to the account owner and Credit Manager.
5. Get approval for a payment plan, credit hold or legal step.
6. Update the collection and cash forecasts.
7. If recovery is doubtful, pass the facts to the impairment review.

Agents draft messages. A person approves anything sent to a customer unless the client has enabled an approved template.

## 8. Regulatory change and notices (WF26, WF27)
**Owner:** Head of Compliance. **Agents:** A18, A19.

**For a rule change**
1. Save the official source with its publication and effective dates.
2. Compare it with the current rule version.
3. Identify affected entities, obligations and transition rules.
4. Get a compliance or legal review.
5. Test applicability and due dates, then approve the new version.
6. Tell owners. Keep the old version for earlier periods.

**For a notice**
1. Record the authority, reference, date received and response deadline on the same day.
2. Assign an owner and the right specialist.
3. Collect the facts and evidence. Do not change original records.
4. Draft the reply and get compliance, legal and signatory approval.
5. Submit through the approved channel and store the acknowledgement.
6. Track the authority's decision and any follow-up.

An agent may summarise a rule. It may not decide alone that a rule applies.

## 9. Integration failure
**Owner:** the source system owner. **Agent:** A28.

1. Find the failed or late connection, and the affected entities and periods.
2. Check whether some records were loaded.
3. Compare source and loaded counts and totals.
4. Check for duplicates and quarantine invalid records.
5. Retry safe reads only.
6. For a payment, posting or filing with an unknown result, check the outside system before any retry.
7. Reconcile again, then restart dependent work.

## 10. Data correction
**Owner:** Data Steward. **Approver:** the owner of the affected figure.

1. Record the error, its source and the first affected date.
2. Keep the original record. Add a correction; never overwrite it.
3. List affected reports, filings, payments and decisions.
4. Get approval for the correction and any restatement.
5. Apply it, reconcile and rerun affected reports.
6. Tell everyone who received the wrong figure.

## 11. Agent suspension and return (WF40)
**Owner:** AI Platform Owner. **Agents:** A29, A32.

1. Suspend the agent if it acts outside its scope, runs without approval, repeats serious errors or loses its trace.
2. Remove its access to write tools first.
3. Find every output since the last good check. Tell the people who used them.
4. Move urgent work to the human owner.
5. Find the cause: data, prompt, model, tool or permission.
6. Fix it and rerun the agent's tests.
7. Get approval from someone who did not make the fix.
8. Return at a lower autonomy level, sample every output at first, then review.
