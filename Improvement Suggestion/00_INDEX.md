# AI Maturity Audit — Document Set

| # | Document | Purpose |
|---|---|---|
| 01 | [Framework D22–D25](01_Framework_D22-D25_Self-Improvement.md) | Extends the Agentic AI Framework data model catalog with Dreaming, Simulation/Self-Play, Self-Improvement Loop, and Improvement Plan/Assessment (351 entities total, including the 14 audit entities added in document 02). |
| 02 | [EA-TRL Maturity Audit & Scoring](02_EA-TRL_Maturity_Audit_and_Scoring.md) | 10-level Enterprise AI-Transformation Readiness model, 114-item audit checklist across 12 dimensions, scoring formulas, hard caps, and AI-pair enforcement. |
| 03 | [Stakeholder Interaction Model](03_Stakeholder_Interaction_Model.md) | Minimal-interaction design: 3 touchpoints, 1 meeting, role routing, RACI, evidence ownership, deadlines and non-response defaults. |
| 04 | [Intake Form](04_Intake_Form.md) | The actual instrument: 122 fields, upload manifest, auto-derivation, validation rules, and a 114/114 capture matrix. |
| 05 | [Scope — AFIP & KBVS](05_Scope_AFIP_KBVS_Canvases_Model.md) | Scope for the improvement process and the knowledge-base visualisation system, 3 RDM-aligned canvases, mathematical model, constraint catalogue and worked decision. |
| 06 | [Canvases (interactive)](06_Canvases.html) | Single-page, editable, shadcn-styled HTML with the 3 canvases and live utility model. |

## Reading order

1. **02** for the model and scoring logic.
2. **03** for who answers what and how many interactions it takes.
3. **04** for the operational form.
4. **01** for where assessment results feed self-improvement.

## Design invariants

- **Coverage:** 114 / 114 audit items map to a field or artifact (verified).
- **Interaction budget:** 3 touchpoints (T0 auto-discovery, T1 form, T2 attestation) + 1 optional exception pass.
- **AI-pair enforcement:** APR carries 14% weight, 3 hard gates, and a binary Pair Coverage rule (100% required for L4+).
- **No averaging away failures:** gate failures cap the level regardless of composite score.
- **No follow-up interviews:** `Unknown` + reason code is a valid answer and scores 0.
