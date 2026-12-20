# Stakeholder Interaction Model
## EA-TRL Maturity Audit — Minimal-Interaction Operating Design

| Field | Value |
|---|---|
| Document ID | EA-TRL-INT-001 |
| Version | 1.0 |
| Companion | EA-TRL-002 (Intake Form) |
| Principle | Capture 100% of required evidence in 3 touchpoints, with 0 follow-up interviews |
| Target | ≤ 20 minutes per stakeholder, ≤ 10 business days end-to-end |

---

## 1. Design Constraints

| # | Constraint | Design response |
|---|---|---|
| 1 | Every audit item must be answerable | 114/114 mapped to a field or an uploaded artifact |
| 2 | Stakeholders must not be interviewed twice | One form, role-routed; duplicate facts asked once |
| 3 | Executives will not fill long forms | Executive section limited to 18 fields; rest delegated |
| 4 | People describe instead of evidence | Upload-first: artifact > prose |
| 5 | Follow-up questions destroy response rates | "Unknown" + reason code is a valid answer; scores default to 0 |
| 6 | Different roles own different facts | Role-based routing; each role sees only its sections |
| 7 | Assessments stall waiting on one team | Deadline + non-response default; no blocking loops |
| 8 | Answers must be defensible to auditors | Every response bound to hashed evidence |

---

## 2. Interaction Budget

| Touchpoint | Mode | Duration | Who | What happens | Output |
|---|---|---|---|---|---|
| **T0 — Discovery** | Automated, no human | 0 (background) | Platform connectors | Pre-fills identity, cloud, gateway, CI, observability, registry data | ~40% of factual fields pre-populated |
| **T1 — Submission** | Async, single form | 15–20 min per role | 10 role owners | Confirm pre-fills, answer role-scoped questions, upload evidence | Structured submission per role |
| **T2 — Attestation** | Sync, 30 min | 30 min total | Executive sponsor + CRO | Review exceptions, sign attestation, approve remediation | Signed readiness score |
| **T3 — Exception** | Async, only if triggered | ≤ 15 min | 1–2 roles | Resolve contradiction flagged by the validator (max 2 items) | Correction record |

**No other interactions.** No kickoff workshop, no mid-assessment interviews, no clarification emails. Contradictions below the severity threshold are resolved by rule, not by asking.

---

## 3. Stakeholder Map

| Code | Role | Accountability | Sections owned | Fields | Est. time |
|---|---|---|---|---|---|
| EXE | Executive Sponsor / Steering Chair | Strategy, funding, risk appetite, attestation | A, B | 18 | 20 min |
| CRO | Chief Risk / Compliance Officer | Register, policy, tiering, MRM, incidents | C | 12 | 15 min |
| CDO | Chief Data Officer | Catalog, quality, lineage, residency | D | 10 | 12 min |
| CTO | CTO / Enterprise Architect | Reference architecture, platform, DR | E | 10 | 12 min |
| AIE | AI CoE / Agent Engineering Lead | Artifacts, evals, guardrails, self-improvement | F | 10 | 12 min |
| COO | COO / Business Unit Owner | AI-pair inventory, autonomy, oversight | G | 12 | 15 min |
| CISO | Chief Information Security Officer | Identity, secrets, egress, supply chain, red team | H | 9 | 12 min |
| ETH | Responsible AI / Ethics Board Chair | Principles, disclosure, bias, grievance | I | 8 | 10 min |
| CHR | CHRO / Talent Lead | Literacy, upskilling, CoE, culture | J | 8 | 10 min |
| CFO | CFO / FinOps Lead | Backlog value, TCO, benefit realization | K | 8 | 10 min |
| SRE | Head of SRE / Observability | Tracing, logging, metrics, drift, forensics | L | 9 | 12 min |
| PRO | Procurement / Vendor Management | Vendor portfolio, contracts, interop, OSS | M | 8 | 10 min |

**Maximum per role: 18 fields.** Total field-instances: 122 (110 unique facts + 12 shared confirmations).

---

## 4. RACI by Dimension

| Dimension | R (does) | A (accountable) | C (consulted) | I (informed) | Interaction |
|---|---|---|---|---|---|
| STR Strategy | EXE | EXE | CRO, CFO | Board | T1 + T2 |
| GRC Governance | CRO | CRO | EXE, CISO | Board | T1 |
| DAT Data | CDO | CDO | CRO, CISO | EXE | T1 |
| PLT Platform | CTO | CTO | AIE, CISO | EXE | T1 |
| MAL Engineering | AIE | CTO | SRE, CISO | COO | T1 |
| APR AI-Pair | COO | COO | CHR, CRO, AIE | EXE | T1 + T3 |
| SEC Security | CISO | CISO | CTO, CRO | EXE | T1 |
| ETH Ethics | ETH | ETH | CRO, CHR | EXE | T1 |
| TAL Talent | CHR | CHR | COO, AIE | EXE | T1 |
| VAL Value | CFO | CFO | COO, EXE | Board | T1 |
| OBS Observability | SRE | CTO | AIE, CRO | COO | T1 |
| ECO Ecosystem | PRO | CFO | CISO, CTO | EXE | T1 |

Note: **A ≠ R only for MAL, OBS, ECO** — deliberate separation so the builder is not the sole asserter.

---

## 5. Evidence Ownership

| Evidence class | Owner | Auto-collectable? | Used by |
|---|---|---|---|
| Strategy / board minutes | EXE | No | STR-01, STR-02, STR-08 |
| AI register export | CRO | Yes (if CMDB exists) | GRC-01, APR-01 |
| Policy bundle | CRO | No | GRC-02 |
| Risk tiering | CRO | Partial | GRC-03 |
| Data catalog / lineage | CDO | Yes | DAT-01, DAT-04 |
| Architecture docs | CTO | No | PLT-01, PLT-03 |
| Gateway / model routing config | CTO | Yes | PLT-02, MDL-05 |
| Agent artifact registry | AIE | Yes | MAL-01 |
| Eval suite + results | AIE | Yes (CI API) | MAL-02, MAL-09, OBS-04 |
| **Automation task inventory** | COO | Partial | APR-01…03, GRC-05 |
| **Pair task ledger sample** | COO | Yes (if ledger exists) | APR-05 |
| Identity registry | CISO | Yes | SEC-01 |
| SBOM / AI-BOM | CISO | Yes | SEC-06 |
| RAI charter | ETH | No | ETH-01 |
| Training completion | CHR | Yes (LMS API) | TAL-01, TAL-02 |
| Cost / TCO model | CFO | Partial | VAL-06, PLT-07 |
| Traces (OTel) | SRE | Yes | OBS-01, OBS-03 |
| Vendor contracts | PRO | No | ECO-01, ECO-02 |

**Rule:** if a fact is auto-collectable, the human confirms rather than enters it.

---

## 6. Cadence & Deadlines

| Phase | Working days | Rule if missed |
|---|---|---|
| T0 Discovery | Day 0 | Proceed with empty pre-fill |
| T1 Submission window | Days 1–7 | Non-response → item = 0, flag `NON_RESPONSE` |
| Automated validation | Day 8 | Contradictions logged; only severity ≥ High triggers T3 |
| T2 Attestation | Days 9–10 | Score published as `PROVISIONAL` if unsigned |
| T3 Exceptions | Day 11 | Unresolved → conservative score (lower value) |

**Non-response is data, not a blocker.** It is recorded as a missing-evidence finding, which itself lowers the score. This removes the incentive to stall.

---

## 7. Anti-Fatigue Rules

| # | Rule | Effect |
|---|---|---|
| 1 | One form, one link per role | No parallel questionnaires |
| 2 | Closed questions first; free text only for rationale on a score <3 | Less writing |
| 3 | Upload beats describe | Evidence over narrative |
| 4 | Auto-derive anything computable | ~40% pre-filled |
| 5 | Conditional branching | Sections hidden when not applicable |
| 6 | Max 18 fields per role | Bounded effort |
| 7 | Save-and-resume, mobile-friendly | Completion in sittings |
| 8 | No duplicate facts across roles | Single source of truth |
| 9 | Inline glossary and examples | No clarification questions |
| 10 | "Unknown" is a valid answer with a reason code | No follow-up |
| 11 | Deadline + default scoring | No chase loops |
| 12 | One-page summary returned to each role | Perceived fairness, higher compliance |

---

## 8. Data Flow & Single Source of Truth

```
T0 connectors ──┐
                ├─→ Pre-filled dossier ─→ T1 role forms ─→ Validation
Policy docs ────┘                                            │
                                                             ├─→ T2 attestation
                                                             ├─→ T3 exceptions
                                                             └─→ Score + findings
```

| Fact | Asked once to | Reused by |
|---|---|---|
| Automation task list | COO (G-01) | GRC-01, GRC-05, APR-01…03, VAL-06 |
| Model/provider inventory | CTO (E-02) | GRC-07, ECO-01, MDL-02 |
| Identity mechanism | CISO (H-01) | SEC-01, GRC-05 |
| Eval harness | AIE (F-02) | MAL-02, OBS-04, VAL-02 |
| Tracing backend | SRE (L-01) | OBS-01, GRC-09 |

**Entity keys** (task_id, agent_id, vendor_id, system_id) are the join keys; no free-text matching.

---

## 9. Meeting Policy

| Touchpoint | Sync or async | Justification |
|---|---|---|
| T0 | Async (automated) | No human time |
| T1 | Async | Scales across roles and time zones |
| T2 | Sync, 30 min | Signature and exception arbitration need a decision |
| T3 | Async | Avoid calendar latency; bounded to 2 items |

**Only one meeting in the entire audit.** Everything else is a form plus evidence.

---

## 10. Process KPIs

| KPI | Target | Why |
|---|---|---|
| First-pass completeness | ≥ 90% | Fewer gaps |
| Median time per role | ≤ 20 min | Fatigue control |
| Follow-up rate | ≤ 5% of items | Interaction minimisation |
| Cycle time | ≤ 10 business days | Decision velocity |
| Evidence coverage K | ≥ 0.9 for L5+ | Certifiability |
| Inter-rater κ | ≥ 0.7 | Score reliability |
| Response rate | ≥ 95% of roles | Coverage |

---

## 11. Failure Modes & Mitigations

| Failure | Symptom | Mitigation |
|---|---|---|
| Form fatigue | Partial submissions | 18-field cap, save/resume |
| Evidence theatre | Polished PDFs, no system proof | Hash + live system sampling |
| Role ambiguity | Two roles answer same field | Routing matrix is authoritative; duplicates rejected |
| Exec absenteeism | No attestation | Provisional score; board escalation |
| Contradiction spiral | Endless clarifications | Max 2 T3 items; conservative default |
| Gaming | Scores inflated | Independent assessor, sealed benchmarks, meta-evaluation |
| Orphan automation hidden | Task list under-reports | Cross-check against gateway logs and HR role map |
| Unknown abuse | Everything "Unknown" | Unknown = 0; unknown rate reported per dimension |

---

## 12. Governance of the Interaction Model Itself

- The routing matrix is versioned with the instrument (`ASM-45`).
- Any change to a field must state which audit item it satisfies; the form builder enforces referential integrity (every `ASM-46` item must have ≥1 field or evidence).
- Post-cycle, `ASM-42 Meta-Evaluation` reviews: time per role, follow-up rate, contradiction count, and whether any question was unanswerable.
- A question asked twice in a cycle is a defect, logged and removed next version.
