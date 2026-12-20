# SOP: EA-TRL AI Maturity Assessment Cycle (WF41)

**Owner:** Framework Owner · **Accountable:** Finance AI Governance Committee · **Agent:** A45 · **Skills:** `ea-trl-maturity-assessment`, `ai-pair-covenant-review`
**Source:** Improvement Suggestion 02 (EA-TRL-001), 03 (EA-TRL-INT-001), 04 (EA-TRL-002)

## Interaction budget
Three touchpoints, one meeting, no follow-up interviews. Target ≤ 20 minutes per role and ≤ 10 business days end to end.

| Day | Step | Who | Rule if missed |
|---|---|---|---|
| 0 | **Scope and freeze.** Select entities, automations and target level (A-01…A-08). Freeze the instrument version (`maturity/instrument/ea_trl_v1.json`). Run `python scripts/build_maturity_instrument.py --check` to prove the instrument matches the Improvement Plan. | Assessment owner | Cycle does not start |
| 0 | **T0 discovery.** Auto-derive AUT-01…AUT-12 from connectors: gateway logs, MCP/tool registry, CI eval API, LMS, cost metering, task inventory. | A45 (A0–A2) | Proceed with empty pre-fill |
| 1–7 | **T1 submission.** One form link per role (EXE, CRO, CDO, CTO, AIE, COO, CISO, ETH, CHR, CFO, SRE, PRO). Upload beats describe; free text ≤ 280 characters; `Unknown` + reason code is valid. | Role owners | Unanswered required field = 0, `NON_RESPONSE` |
| 8 | **Validate and score.** Apply V-01…V-12, the completeness gate and the contradiction policy. Run `python scripts/ea_trl_scoring.py responses.json --tasks inventory.csv`. | A45 + two independent assessors per dimension (κ ≥ 0.7) | Contradictions logged; conservative value used |
| 9–10 | **T2 attestation (only meeting, 30 min).** Executive sponsor and CRO review caps, findings and the report line; sign or reject. | EXE + CRO | Score published as `PROVISIONAL` |
| 11 | **T3 exceptions.** Only High-severity contradictions on G items, max two. | 1–2 roles | Unresolved → lower score |
| 12+ | **Certify.** Route to the certifier required for the level: 1–2 self; 3–4 internal audit (≥ 20% evidence sample); 5–6 independent assessor (κ ≥ 0.7, K ≥ 0.9); 7–8 accredited body; 9–10 peer review + regulator. | Certifier | Stays `PROVISIONAL` |
| 12+ | **Feed the loop.** Each finding gets an owner and date (ASM-36/37) and enters WF42. | Framework Owner | Escalate to committee |

## Scoring rules (implemented in `scripts/ea_trl_scoring.py`)
- Item score `s = r/4`; G and M items pass only at r ≥ 3; a G item without hashed evidence fails.
- Dimension score `D = 100·Σ(w·s)/Σw` with w = 2 for G/M and 1 for S; `NA` items are excluded and weights renormalised.
- Composite `S = Σ W_d·D_d` with dimension weights STR 7, GRC 11, DAT 10, PLT 10, MAL 10, APR 14, SEC 10, ETH 7, TAL 6, VAL 6, OBS 6, ECO 3 (%).
- Final level = min(band of S, criteria level, cap level). Criteria level is the highest n where every G/M item at or below n passes and every dimension ≥ 8·(n−1).
- Caps: GRC-01 → 2; APR-01/02 → 3; APR-04, MAL-02 → 4; SEC-01, GRC-08, OBS-01 → 5; SEC-06 → 6; OBS-07, MAL-10 → 7.
- Pair coverage: 100% eligible for 4+; 95–99% caps at 3; < 95% caps at 2. Any task above its autonomy ceiling caps at 4.
- Reassessment: a human may ask for a task above its ceiling to be reassessed. The CFO or the CFO's agent (A02) decides, never on A02's own task, and logs the decision with a rationale. The cap stays while the case is open. Pass the log with `--reassessments`.
- Confidence `C = 0.6·K + 0.4·κ_norm`, K = evidenced items ÷ 114.

## Finance-specific rules
- The AI-pair inventory is the master artifact (G-01). Each agent task carries a covenant (`contracts/ai_pair_covenant.schema.json`).
- Effective autonomy = stricter of the EA-TRL ceiling and the finance maximum for the action class (`maturity/policy/ai_pair_finance_overlay.json`). Execute-class tasks never exceed A1; A5 is prohibited.
- Assessors may not assess a process they own (`segregation_of_duties.yaml`).

## Re-assessment
Quarterly for EA-TRL 1–4, semi-annual for 5–6, annual and event-triggered for 7+. Also re-assess after a new country or entity, an acquisition, a new execute-class tool, or a severe AI incident.

## Closure
Close only when the score is attested or explicitly left provisional, every cap has a finding with an owner, and the evidence index, instrument version and engine version are stored.
