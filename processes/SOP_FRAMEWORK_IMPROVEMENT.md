# SOP: Framework Improvement Cycle — AFIP (WF42)

**Owner:** Framework Owner · **Accountable:** Finance AI Governance Committee (Improvement Board) · **Agent:** A46 · **Skill:** `framework-improvement-cycle`
**Source:** Improvement Suggestion 01 (FW-DM-002, D22–D25) and 05 (SCOPE-AFIP-KBVS-001)

## Build order (from the Improvement Plan)
| Phase | Domains | Status in this repository |
|---|---|---|
| Phase 1 | D24 Self-Improvement Loop (IMP), D25 Improvement Plan & Assessment (ASM) | Implemented as contracts, policy, scoring engine, decision model, SOPs |
| Phase 2 | D22 Dreaming (DRM), D23 Simulation & Self-Play (SIM) | Deliberately disabled until the Phase 1 promotion gate is live (`policies/improvement_loop.yaml`) |

## Operating loop
| # | Step | Records | Tool / control |
|---|---|---|---|
| 1 | Observe | Evidence items, findings (ASM-34/36) | WF41 output |
| 2 | Assess | Assessment cycle, scorecard (ASM-31/35) | `scripts/ea_trl_scoring.py` |
| 3 | Hypothesise | Improvement hypothesis, capability gap (IMP-01/02) | Owner + success metric required |
| 4 | Review evidence | PRISMA-style review (ASM-01…14) for non-trivial changes | Search strategy recorded |
| 5 | Architect change | Target, gap, change request, work package (ASM-17/18/25/22) | `contracts/improvement_change.schema.json` |
| 6 | Decide | Canvas 1–3, utilities, constraints, decision record (ASM-30) | `scripts/decision_model.py`, `Improvement Suggestion/06_Canvases.html` |
| 7 | Build candidate | Candidate variant (IMP-03) | Drafts only; no production change |
| 8 | Evaluate in isolation | Sealed battery, judge panel, separation record, bias check (IMP-07…10) | Judge model ≠ generator model |
| 9 | Gate | Scorecard, promotion gate, safety case (IMP-12/13/18), compliance review (ASM-24) | Human approver who did not propose |
| 10 | Canary | Canary rollout (IMP-14) | Rollback armed; no production finance writes |
| 11 | Promote or roll back | IMP-13 / IMP-15 | Production changes via WF40 |
| 12 | Realise benefit | Benefit record vs KPI (ASM-40/41) at 90 days | Stop if benefit < cost for two cycles |

## Decision method
1. Frame the decision (owner, deadline, problem, objective, scope, reversibility).
2. List alternatives including "do nothing".
3. Elicit weights with AHP; reject if CR ≥ 0.10.
4. Score each alternative and **state each criterion's direction**. A score that already expresses "cheaper is better" is a benefit criterion; only a raw amount is a cost criterion.
5. Build the feasible set from hard constraints K-01…K-10; relax soft constraints only with a named approver and a logged reason. K-05 (regulatory), K-06 (AI-pair coverage), K-07 (human oversight) and K-09 (data residency) are never relaxed.
6. Select (exact for ≤ 20 alternatives; greedy with precedence repair above). Report regret, swing thresholds and the budget shadow price.
7. Commit: owner, budget, canary, rollback trigger, review date.

## Acceptance gates
G1 Scope: canvases signed, owner named. G2 Model: weights elicited (CR < 0.1), constraints ratified. G3 Build: KPIs instrumented before launch. G4 Launch: canary passes, rollback tested. G5 Realise: benefit measured at 90 days.

## KPIs
EA-TRL level +1 per cycle with zero severe safety incidents; benefit ≥ 1.5× cost; cycle time ≤ 60 days; gate pass rate 60–80%; rework ≤ 15%.
