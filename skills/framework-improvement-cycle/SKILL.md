---
name: framework-improvement-cycle
version: 1.0.0
owner: Framework Owner
risk_tier: high
---

# Skill: framework-improvement-cycle

## Purpose
Run one AFIP cycle: turn findings into a constrained, reversible improvement portfolio, evaluate candidates in isolation, gate promotion and prove benefit.

## Required inputs
- open findings (ASM-36), incidents, drift and cost telemetry
- constraint catalogue: budget B, headcount H, risk appetite P, precedence, regulatory exclusions, timeline
- criteria and weights (AHP pairwise matrix; CR < 0.10)
- candidate scores per criterion with direction (benefit or cost) stated explicitly
- evaluation battery (sealed), judge panel model IDs, generator model ID

## Output contract
- signed Scope, Decision and Evidence & Delivery canvases (`Improvement Suggestion/06_Canvases.html`)
- ranked portfolio with utilities, regret, swing thresholds and shadow price (`scripts/decision_model.py`)
- change records (`contracts/improvement_change.schema.json`) and decision record (ASM-30)
- canary plan with rollback trigger; 90-day benefit realisation record

## Procedure
1. Frame the decision: owner, deadline, problem, objective, in/out of scope, reversibility (Canvas 1).
2. Enumerate alternatives including "do nothing"; elicit weights with AHP and reject if CR ≥ 0.10.
3. Score, normalise with explicit direction, compute utilities (Canvas 2).
4. Build the feasible set from hard constraints K-01…K-10; relax soft constraints only with a named approver; never relax K-05, K-06, K-07 or K-09.
5. Select the portfolio (exact for n ≤ 20, otherwise greedy with precedence repair); report regret, swing and shadow price.
6. Engineer candidates; record IMP-09 generator–judge separation; run the sealed battery and the finance regression suite.
7. Submit the scorecard to the promotion gate (promote / canary / reject) approved by an authorised human who did not propose it.
8. Canary with rollback armed; no production finance writes in canary.
9. Measure benefit at 90 days against the KPI; stop a line of work whose benefit is below cost for two cycles.
10. Log every decision in the append-only improvement ledger and feed results to the next WF41 cycle.

## Guardrails
Phase 2 (dreaming D22, simulation D23) stays disabled until this gate is live. Hard constraints are never traded for score. Self-approval is prohibited. Production policy or permission changes go through WF40.

## Acceptance criteria
- Every promoted change traces to a finding, a decision record, a separation record and a gate approval.
- Utilities and selection reproduce from the stored inputs.
- Rollback was tested before canary.
