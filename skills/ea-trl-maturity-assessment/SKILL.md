---
name: ea-trl-maturity-assessment
version: 1.0.0
owner: Finance AI Governance Committee
risk_tier: high
---

# Skill: ea-trl-maturity-assessment

## Purpose
Assess the enterprise's AI-transformation readiness (EA-TRL 1–10) for the finance agent estate using the 114-item, 12-dimension instrument, and produce a reproducible provisional score with findings.

## Required inputs
- cycle_id, scope (entities, automations) and target level (intake A-01…A-08)
- frozen instrument: `maturity/instrument/ea_trl_v1.json`
- role submissions per `maturity/intake/intake_form_v1.json` (one form per role, max 18 fields each)
- hashed evidence (SHA-256 + source system) for every G item
- AI-pair task inventory (G-01 / `templates/registers/ai-pair-covenant-register.csv`)
- inter-rater agreement kappa from two independent assessors per dimension

## Output contract
- readiness score (`contracts/readiness_score.schema.json`): dimension scores, composite, band, criteria level, cap level, final level, confidence K/kappa, pair coverage
- findings (`contracts/maturity_finding.schema.json`) with owner and due date
- T2 attestation pack and the one-line report

## Procedure
1. Confirm tenant, scope, assessment window and the frozen instrument version.
2. Run T0 auto-derivation (AUT-01…AUT-12); humans confirm rather than re-enter auto-collected facts.
3. Collect T1 role submissions; apply validation rules V-01…V-12; accept `Unknown` + reason code.
4. Run `python scripts/ea_trl_scoring.py responses.json --tasks inventory.csv`.
5. Apply the contradiction policy: only High-severity contradictions on G items go to T3 (max 2 items); everything else takes the conservative score.
6. Raise a finding for every cap, orphan automation and above-ceiling autonomy.
7. Hold T2 attestation (one 30-minute meeting); unsigned results stay `PROVISIONAL`.
8. Route certification to the authority required for the level (EA-TRL D7); never self-certify.
9. Persist score, findings, evidence index, instrument version and audit metadata; feed findings to WF42.

## Guardrails
Arithmetic is done only by the deterministic engine. A G item without hashed evidence fails. Non-response scores 0 and is reported, not chased. Autonomy above ceiling is a finding, never a lower-score trade-off. The assessor must be independent of the assessed process owner (ASM-43, `segregation_of_duties.yaml`).

## Acceptance criteria
- 114/114 items have a response, an `Unknown` reason code or a `NON_RESPONSE` flag.
- The score reproduces exactly from the stored inputs and instrument version.
- Every applied cap names its item, level and rationale.
- No certification is recorded without the required certifier.
