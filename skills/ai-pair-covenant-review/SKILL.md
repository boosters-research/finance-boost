---
name: ai-pair-covenant-review
version: 1.0.0
owner: Finance AI Governance Committee
risk_tier: high
---

# Skill: ai-pair-covenant-review

## Purpose
Verify that every automated finance task has a valid human–AI pair covenant and an autonomy level within both its EA-TRL risk ceiling and the finance policy maximum.

## Required inputs
- AI-pair task inventory (`templates/registers/ai-pair-covenant-register.csv`; proposed start: `maturity/seed/finance_agent_task_inventory.csv`)
- finance overlay (`maturity/policy/ai_pair_finance_overlay.json`) and `policies/ai_pair.yaml`
- HR/identity directory to confirm each human_owner is a current named person
- gateway or orchestrator logs listing tasks actually run (orphan cross-check)

## Output contract
- per-task check: risk score, ceiling, finance maximum, effective maximum, assigned level, violations
- pair coverage (PC) and resulting cap
- orphan automation findings (ASM-58) and above-ceiling findings (ASM-55)

## Procedure
1. Confirm tenant, entity scope and inventory as-of date.
2. Validate each row has task_id, named human_owner, agent_id, autonomy_level, reversibility and review_cadence.
3. Compute R = 0.30·regulatory + 0.25·irreversibility + 0.20·data + 0.15·blast + 0.10·novelty (0–4 each).
4. Ceiling: R<1.5 A4; <2.5 A3; <3.2 A2; ≤3.7 A1; else A0 (band edges take the stricter level).
5. Effective maximum = stricter of the ceiling and the finance maximum for the action class (execute ≤ A1, prepare ≤ A2, analyse/observe ≤ A3, A5 prohibited).
6. Cross-check gateway logs: any task that ran without a covenant is an orphan.
7. Report PC; below 100% caps EA-TRL at 3, below 95% at 2.
8. Propose remediation; never change a covenant or autonomy level directly (WF40).

## Guardrails
A role name is not a human owner. The covenant owner may not also be the final approver of the same transaction where SoD makes those roles incompatible. Orphans are suspended to A0 pending a covenant.

## Acceptance criteria
- Every production task appears in the inventory with a valid covenant or a finding.
- No task is assigned above its effective maximum.
- PC is computed, not declared (V-04: computed value wins).
