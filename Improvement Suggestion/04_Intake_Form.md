# EA-TRL Maturity Audit — Intake Form
## Single-Pass, Role-Routed, Evidence-First Instrument

| Field | Value |
|---|---|
| Document ID | EA-TRL-002 |
| Version | 1.1 (corrected 2026-12-21) |
| Companion | EA-TRL-INT-001 (Interaction Model) |
| Instrument | ASM-45 v1.0 |
| Fields | 122 (9 scope + 113 evidence) |
| Audit coverage | 114 / 114 items mapped |
| Interactions | 3 touchpoints, 1 meeting, 0 follow-up interviews |

---

## 0. How This Form Works

1. **One link per role.** Each role sees only its section(s). No role sees the full 122 fields.
2. **Pre-filled first.** T0 discovery populates ~40% of factual fields; the human confirms or corrects.
3. **Upload over describe.** A file, export, or link beats a paragraph. Prose is capped at 280 characters.
4. **"Unknown" is valid.** Every field accepts `Unknown` + a reason code (`NOT_APPLICABLE`, `NOT_COLLECTED`, `RESTRICTED`, `PENDING`). It scores 0; it does **not** trigger a follow-up.
5. **Deadline is final.** At the deadline, unanswered required fields score 0 with flag `NON_RESPONSE`.
6. **One meeting.** Only T2 attestation is synchronous.

**Reason codes:** `NA` not applicable · `NC` not collected · `RE` restricted / cannot share · `PD` pending delivery · `NR` non-response.

---

## 1. Section A — Scope & Routing (9 fields, Owner: EXE)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| A-01 | Which legal entities / business units are in scope? | Multi-select from org master | Yes | Scope | EXE |
| A-02 | Which jurisdictions are in scope? | Multi-select countries | Yes | Scope · GRC-10 | EXE |
| A-03 | Which regimes apply? | Multi: EU AI Act · GDPR · UK GDPR · HIPAA · SOX · DORA · NIST AI RMF · ISO 42001 · sector | Yes | GRC-06 | EXE |
| A-04 | Primary sector | Enum: financial · health · public · industrial · retail · tech · other | Yes | Scope | EXE |
| A-05 | Target EA-TRL level for this cycle | Int 1–10 | Yes | Scope | EXE |
| A-06 | Assessment window | Date range | Yes | Scope | EXE |
| A-07 | Executive sponsor | Person picker | Yes | STR-02 | EXE |
| A-08 | Assessment owner (single accountable person) | Person picker | Yes | Scope | EXE |
| A-09 | Existing certifications and expiry | Multi + dates: ISO 27001 · ISO 42001 · SOC 2 · ISO 9001 · sector | No | GRC-12 · GOV-09 | EXE |

---

## 2. Section B — Strategy & Leadership (9 fields, Owner: EXE)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| B-01 | Upload the board-approved AI strategy; state approval date | Upload/Link + Date | Yes | STR-01 | EXE |
| B-02 | Name the steering committee, attach charter, select cadence | Person list + Upload + Enum (weekly/monthly/quarterly/ad hoc) | Yes | STR-02 | EXE |
| B-03 | Upload the use-case portfolio export | CSV template (use_case_id, name, owner, value_hypothesis, stage, tier, status) | Yes | STR-03 | EXE |
| B-04 | Committed AI budget and funding horizon | Currency + Int years + approval ref | Yes | STR-04 | EXE |
| B-05 | Link the EA roadmap and target operating model | Link + Link | Yes | STR-05 | EXE |
| B-06 | Upload the risk appetite statement; enter thresholds per risk class | Upload + 5 numeric thresholds | Yes | STR-06 | EXE |
| B-07 | Upload the AI-pair mandate and the pair-owner role description | Upload + Upload | Yes | STR-07 | EXE |
| B-08 | Board AI training completion and date of last value review | Pct + Date | Yes | STR-08 | EXE |
| B-09 | Upload build/buy/partner strategy; list current partners | Upload + Multi-select vendors | No | STR-09 · ECO-01 | EXE |

---

## 3. Section C — Governance, Risk & Compliance (12 fields, Owner: CRO)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| C-01 | Upload the AI register; confirm count of production automations | CSV (asset_id, type, owner, tier, status, model, vendor) + Int | Yes | GRC-01 · APR-01 | CRO |
| C-02 | Upload the AI policy bundle; state acknowledgement rate | Upload ×N + Pct | Yes | GRC-02 | CRO |
| C-03 | Upload the risk tiering rubric; give counts per tier | Upload + 4 Int | Yes | GRC-03 | CRO |
| C-04 | Upload validation reports; confirm validator independence | Upload list + Bool | Yes | GRC-04 | CRO |
| C-05 | Upload the accountability matrix (automation → accountable human) | CSV (task_id, human_owner, role, backup) | Yes | GRC-05 · APR-01 | CRO |
| C-06 | Select the frameworks mapped and upload the crosswalk | Multi (see A-03) + Upload | Yes | GRC-06 | CRO |
| C-07 | Upload the AI vendor list with assessment status | CSV (vendor, service, risk, assessment, date) | Yes | GRC-07 | CRO |
| C-08 | Upload the AI incident runbook; give last test date and reporting SLA | Upload + Date + Int hours | Yes | GRC-08 | CRO |
| C-09 | Link the evidence repository; state retention and WORM status | Link + Int years + Bool | Yes | GRC-09 · AUD | CRO |
| C-10 | Upload the residency policy; select enforcement mechanism | Upload + Enum (technical/contractual/none) | Yes | GRC-10 · DAT-09 | CRO |
| C-11 | Upload control test results and state test frequency | Upload + Enum (continuous/monthly/quarterly/annual) | Yes | GRC-11 | CRO |
| C-12 | Upload board/regulator attestations with dates | Upload list + dates | No | GRC-12 | CRO |

---

## 4. Section D — Data Readiness & Lineage (10 fields, Owner: CDO)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| D-01 | Link the data catalog; state % of AI-relevant assets catalogued with owner | Link + Pct | Yes | DAT-01 | CDO |
| D-02 | Upload data quality SLAs; list monitored domains | Upload + Multi-select | Yes | DAT-02 | CDO |
| D-03 | Select the classification scheme; state % auto-tagged | Enum (3/4/5-tier custom) + Pct | Yes | DAT-03 | CDO |
| D-04 | Link the lineage tool; state % of AI pipelines covered | Link + Pct | Yes | DAT-04 | CDO |
| D-05 | Select the access model; confirm purpose binding | Enum (RBAC/ABAC/ReBAC) + Bool | Yes | DAT-05 | CDO |
| D-06 | Upload the RAG corpus registry; state freshness SLO | CSV (corpus, owner, source, last_sync, classification) + Int hours | Yes | DAT-06 | CDO |
| D-07 | State vector/graph store and whether a re-embed policy exists | Enum (vendor/self-hosted/none) + Bool | Yes | DAT-07 | CDO |
| D-08 | Upload data contracts; confirm schema registry | Upload list + Link | No | DAT-08 | CDO |
| D-09 | State residency enforcement for AI data | Enum (technical/contractual/none) | Yes | DAT-09 · GRC-10 | CDO |
| D-10 | Upload synthetic data registry and quality scores | CSV (set_id, source, purpose, quality, provenance) | No | DAT-10 · DRM-13 | CDO |

---

## 5. Section E — Platform & Architecture (10 fields, Owner: CTO)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| E-01 | Upload the reference architecture and standards | Upload/Link | Yes | PLT-01 | CTO |
| E-02 | Is there a model gateway? State provider count and whether agents call providers directly | Bool + Int + Bool | Yes | PLT-02 · MDL-05 | CTO |
| E-03 | Select agent runtime isolation; confirm ephemeral per task | Enum (container/microVM/WASM/none) + Bool | Yes | PLT-03 · RUN-02 | CTO |
| E-04 | Confirm environment separation and IaC coverage | Bool + Pct | Yes | PLT-04 | CTO |
| E-05 | Link the tool/MCP registry; state registered tool count | Link + Int | Yes | PLT-05 · TOL-07 | CTO |
| E-06 | Select orchestrator; confirm durable execution and resumability | Enum (vendor/self-built/none) + Bool + Bool | Yes | PLT-06 · STA-02 | CTO |
| E-07 | Confirm cost telemetry and attribution granularity | Bool + Enum (per-run/per-agent/per-tenant/none) | Yes | PLT-07 · COM-02 | CTO |
| E-08 | Confirm fallback, rate limits, circuit breakers; give last chaos test | 3×Bool + Date | Yes | PLT-08 · TOL-15 | CTO |
| E-09 | Upload DR runbook; enter RTO/RPO | Upload + Int min + Int min | Yes | PLT-09 | CTO |
| E-10 | Upload MCP/A2A conformance report; confirm federation readiness | Upload + Bool | No | PLT-10 · INT-08 | CTO |

---

## 6. Section F — Agent & Model Engineering (10 fields, Owner: AIE)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| F-01 | Link the agent/prompt artifact registry; confirm digest pinning | Link + Bool | Yes | MAL-01 · AGT-02 | AIE |
| F-02 | Link the eval suite; confirm it runs in CI on every change | Link + Bool | Yes | MAL-02 · OBS-04 | AIE |
| F-03 | Upload the model selection and benchmark log | Upload | Yes | MAL-03 · MDL-12 | AIE |
| F-04 | Upload context/prompt engineering standards | Upload | Yes | MAL-04 · PRM-08 | AIE |
| F-05 | Confirm least-privilege tool scoping with no ambient authority | Bool + Upload scopes | Yes | MAL-05 · TOL-06 | AIE |
| F-06 | Upload the agent lifecycle policy (design → retire) | Upload | Yes | MAL-06 | AIE |
| F-07 | Upload guardrail config and test results; confirm fail-closed | Upload ×2 + Bool | Yes | MAL-07 · SAF-01 | AIE |
| F-08 | Upload the memory design and consolidation policy | Upload | Yes | MAL-08 · MEM-06 | AIE |
| F-09 | Confirm regression gates in CI; give blocked releases in last quarter | Bool + Int | Yes | MAL-09 · OBS-12 | AIE |
| F-10 | Upload self-improvement records and separation proof | Upload + Bool | No | MAL-10 · IMP-09 | AIE |

---

## 7. Section G — AI-Pair Operating Model (12 fields, Owner: COO)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| G-01 | Upload the automation task inventory | CSV (task_id, name, human_owner, agent_id, autonomy_level, reversibility, blast_radius, data_class, regulatory_tier, review_cadence) | Yes | APR-01/02/03 · GRC-05 | COO |
| G-02 | Declared pair coverage (auto-computed from G-01) | Pct (Auto) | Yes | APR-01 | COO |
| G-03 | Upload HITL config for irreversible/high-risk actions; state last bypass test | Upload + Date | Yes | APR-04 · HIT-01 | COO |
| G-04 | Upload a 30-day pair task ledger sample | CSV (task_id, actor_type, actor_id, action, output_ref, timestamp) | Yes | APR-05 | COO |
| G-05 | Confirm orphan-automation detection and upload the last report | Bool + Upload | Yes | APR-06 | COO |
| G-06 | Upload the human↔agent handoff schema | Upload | Yes | APR-07 · ORC-11 | COO |
| G-07 | Upload the oversight sampling plan; state sample rate and defect rate | Upload + Pct + Pct | Yes | APR-08 · ASM-57 | COO |
| G-08 | State escalation SLA and override count (last quarter) | Int min + Int | Yes | APR-09 · HIT-03 | COO |
| G-09 | Link the pair performance dashboard | Link | Yes | APR-10 | COO |
| G-10 | Upload the autonomy promotion policy and promotion records | Upload ×2 | Yes | APR-11 · ASM-55 | COO |
| G-11 | Upload role architecture and pair-owner training completion | Upload + Pct | Yes | APR-12 · TAL-02 | COO |
| G-12 | Link the performance-management framework showing pair accountability | Link | No | APR-13 | COO |

**G-01 is the master artifact.** It alone satisfies APR-01, APR-02, APR-03, GRC-01 (via C-01 join), GRC-05, and drives the autonomy-ceiling check.

---

## 8. Section H — Security & Identity (9 fields, Owner: CISO)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| H-01 | Select the agent/workload identity mechanism | Enum (SPIFFE/SPIRE · DID · mTLS · OAuth client · shared key · none) | Yes | SEC-01 | CISO |
| H-02 | Select the secrets mechanism; state max credential TTL | Enum (vault/broker/env/none) + Int min | Yes | SEC-02 | CISO |
| H-03 | Upload tool scope policy; confirm per-call consent for sensitive tools | Upload + Bool | Yes | SEC-03 | CISO |
| H-04 | Upload the prompt-injection / exfiltration test report | Upload | Yes | SEC-04 | CISO |
| H-05 | Select egress policy; confirm default-deny | Enum (allowlist/denylist/open) + Bool | Yes | SEC-05 · RUN-08 | CISO |
| H-06 | Upload SBOM/AI-BOM and signing attestation | Upload ×2 | Yes | SEC-06 · AGT-10 | CISO |
| H-07 | Upload the threat model (MITRE ATLAS) | Upload | Yes | SEC-07 | CISO |
| H-08 | Upload the red-team report and remediation status | Upload + Pct | Yes | SEC-08 | CISO |
| H-09 | Upload abuse-detection rules and last tuning date | Upload + Date | No | SEC-09 | CISO |

---

## 9. Section I — Safety, Ethics & Trust (8 fields, Owner: ETH)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| I-01 | Upload the RAI charter; list review board members | Upload + Person list | Yes | ETH-01 | ETH |
| I-02 | Upload AI-disclosure UI samples | Upload | Yes | ETH-02 | ETH |
| I-03 | Upload moderation config; confirm input and output enforcement | Upload + Bool | Yes | ETH-03 · SAF-02 | ETH |
| I-04 | Upload bias/fairness test reports | Upload | Yes | ETH-04 | ETH |
| I-05 | Upload the ethics escalation path | Upload | Yes | ETH-05 | ETH |
| I-06 | Upload worker-impact assessments | Upload | No | ETH-06 | ETH |
| I-07 | Upload grievance process and open case count | Upload + Int | Yes | ETH-07 | ETH |
| I-08 | Upload sustainability/energy reporting | Upload | No | ETH-08 | ETH |

---

## 10. Section J — Talent, Skills & Culture (8 fields, Owner: CHR)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| J-01 | State AI literacy completion rate | Pct | Yes | TAL-01 | CHR |
| J-02 | Upload pair-owner curriculum; confirm mandatory before pairing | Upload + Bool | Yes | TAL-02 | CHR |
| J-03 | Name the CoE / guild and its mandate | Person + Upload | Yes | TAL-03 | CHR |
| J-04 | Upload job families and AI career paths | Upload | No | TAL-04 | CHR |
| J-05 | Provide psychological-safety survey score and trend | Int + Enum (up/flat/down) | No | TAL-05 | CHR |
| J-06 | Upload change-management and comms plan | Upload | Yes | TAL-06 | CHR |
| J-07 | Link the prompt/playbook knowledge base | Link | No | TAL-07 | CHR |
| J-08 | State board/exec AI training coverage | Pct | No | TAL-08 | CHR |

---

## 11. Section K — Delivery & Value Realization (8 fields, Owner: CFO)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| K-01 | Upload the prioritized backlog with business cases | CSV (item, owner, roi, cost, stage) | Yes | VAL-01 | CFO |
| K-02 | Upload the AI-specific definition of done | Upload | Yes | VAL-02 | CFO |
| K-03 | Provide baseline and time-to-value metrics | 3× number + unit | Yes | VAL-03 | CFO |
| K-04 | Upload the pilot→production scaling playbook | Upload | Yes | VAL-04 | CFO |
| K-05 | Upload the benefit register; confirm KPI linkage | Upload + Bool | Yes | VAL-05 · ASM-40 | CFO |
| K-06 | Provide TCO and unit cost per automated task | Currency + Currency | Yes | VAL-06 · COM-01 | CFO |
| K-07 | Upload adoption analytics; state value-leakage estimate | Upload + Currency | Yes | VAL-07 | CFO |
| K-08 | Upload portfolio rationalization results | Upload | No | VAL-08 | CFO |

---

## 12. Section L — Observability & Assurance (9 fields, Owner: SRE)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| L-01 | Select tracing backend; confirm OTel GenAI conventions | Enum (vendor/self/none) + Bool | Yes | OBS-01 | SRE |
| L-02 | Confirm PII redaction in logs; give last verification date | Bool + Date | Yes | OBS-02 | SRE |
| L-03 | Link the metrics dashboard; list tracked metrics | Link + Multi (latency/cost/success/loops/tokens) | Yes | OBS-03 | SRE |
| L-04 | Upload eval calibration and judge-bias results | Upload | Yes | OBS-04 · IMP-10 | SRE |
| L-05 | Confirm drift detection; state thresholds | Bool + 3× number | Yes | OBS-05 | SRE |
| L-06 | Confirm replay capability; give last forensic drill | Bool + Date | Yes | OBS-06 · STA-04 | SRE |
| L-07 | Upload sealed benchmark register and assessor contract | Upload ×2 | Yes | OBS-07 · ASM-44 | SRE |
| L-08 | Upload meta-evaluation records | Upload | No | OBS-08 · ASM-42 | SRE |
| L-09 | Confirm continuous assurance automation coverage | Pct | No | OBS-09 | SRE |

---

## 13. Section M — Ecosystem, Interop & Supply Chain (8 fields, Owner: PRO)

| Field | Question | Type / Options | Req | Satisfies | Owner |
|---|---|---|---|---|---|
| M-01 | Upload vendor/model portfolio and exit plans | CSV (vendor, model, criticality, exit_plan, tested) | Yes | ECO-01 · MDL-01 | PRO |
| M-02 | Upload standard AI contract clauses; confirm usage in active contracts | Upload + Pct | Yes | ECO-02 | PRO |
| M-03 | Upload MCP/A2A conformance report | Upload | Yes | ECO-03 | PRO |
| M-04 | Upload OSS license scan | Upload | Yes | ECO-04 | PRO |
| M-05 | Upload marketplace/registry governance policy | Upload | No | ECO-05 | PRO |
| M-06 | Upload ecosystem risk monitoring feed | Upload | No | ECO-06 | PRO |
| M-07 | Upload federation trust anchors and peering records | Upload | No | ECO-07 · INT-03 | PRO |
| M-08 | List standards-body participation | Multi-select + text ≤280 | No | ECO-08 | PRO |

---

## 14. Evidence Upload Manifest

| # | Artifact | Format | Field | Reused by (audit items) |
|---|---|---|---|---|
| 1 | AI strategy | PDF/DOCX | B-01 | STR-01 |
| 2 | Steering charter | PDF | B-02 | STR-02 |
| 3 | Use-case portfolio | CSV | B-03 | STR-03 |
| 4 | Risk appetite | PDF | B-06 | STR-06 |
| 5 | AI-pair mandate + role | PDF ×2 | B-07 | STR-07, APR-01 |
| 6 | AI register | CSV | C-01 | GRC-01, APR-01, PLT-05 |
| 7 | Policy bundle | PDF ×N | C-02 | GRC-02 |
| 8 | Tiering rubric | PDF | C-03 | GRC-03 |
| 9 | Validation reports | PDF ×N | C-04 | GRC-04 |
| 10 | Accountability matrix | CSV | C-05 | GRC-05, APR-01 |
| 11 | Control crosswalk | XLSX | C-06 | GRC-06 |
| 12 | Vendor list | CSV | C-07 | GRC-07, ECO-01 |
| 13 | Incident runbook | PDF | C-08 | GRC-08 |
| 14 | Data catalog link | URL | D-01 | DAT-01 |
| 15 | RAG corpus registry | CSV | D-06 | DAT-06 |
| 16 | Reference architecture | PDF | E-01 | PLT-01 |
| 17 | Tool/MCP registry | URL | E-05 | PLT-05, TOL-07 |
| 18 | Agent artifact registry | URL | F-01 | MAL-01, AGT-02 |
| 19 | Eval suite | URL | F-02 | MAL-02, OBS-04 |
| 20 | Guardrail config | YAML/JSON | F-07 | MAL-07, SAF-01 |
| 21 | **Automation task inventory** | CSV | G-01 | APR-01/02/03, GRC-05 |
| 22 | **Pair task ledger sample** | CSV | G-04 | APR-05, ASM-56 |
| 23 | Oversight sampling plan | PDF | G-07 | APR-08, ASM-57 |
| 24 | Identity registry | URL | H-01 | SEC-01 |
| 25 | SBOM / AI-BOM | JSON | H-06 | SEC-06, AGT-10 |
| 26 | Red-team report | PDF | H-08 | SEC-08 |
| 27 | RAI charter | PDF | I-01 | ETH-01 |
| 28 | Benefit register | XLSX | K-05 | VAL-05, ASM-40 |
| 29 | Tracing dashboard | URL | L-01 | OBS-01, OBS-03 |
| 30 | Sealed benchmark register | PDF | L-07 | OBS-07, ASM-44 |

**Bulk-capture leverage:** items 6, 10, 21, 22, 25, 28, 29, and 2 cover 38 of the 114 audit items between them.

---

## 15. Auto-Derivation Rules (ask nothing that can be computed)

| ID | Derived value | Source | Used by |
|---|---|---|---|
| AUT-01 | Pair Coverage PC | G-01 (human_owner present ÷ total tasks) | APR-01, cap rule |
| AUT-02 | Orphan count | G-01 where human_owner is null | APR-06 |
| AUT-03 | Autonomy ceiling per task | G-01 risk factors + D6 formula | APR-02, APR-03 |
| AUT-04 | Above-ceiling count | G-01 vs AUT-03 | APR-04, cap rule |
| AUT-05 | Agent inventory | Gateway logs (T0) | GRC-01, PLT-02 |
| AUT-06 | Tool count | MCP registry (T0) | PLT-05 |
| AUT-07 | Eval coverage % | CI API (T0) | MAL-02, OBS-04 |
| AUT-08 | Training completion | LMS API (T0) | TAL-01, J-01 |
| AUT-09 | TCO per task | COM-02 metering ÷ G-01 tasks | VAL-06 |
| AUT-10 | Dimension scores | Item responses | ASM-50 |
| AUT-11 | Composite S and level | Dimension scores + caps | ASM-51 |
| AUT-12 | Evidence coverage K | Uploaded ÷ required | Confidence |

---

## 16. Validation Rules

| ID | Rule | On failure |
|---|---|---|
| V-01 | Every required field has a value or `Unknown` + reason | Block submit; show inline |
| V-02 | CSV templates pass schema (columns, types, no dup keys) | Block submit |
| V-03 | Percentages in 0–100; dates not in future | Block submit |
| V-04 | Declared PC must equal computed PC (AUT-01) | Computed wins; flag |
| V-05 | Autonomy level ≤ ceiling (AUT-03) | Auto-finding; cap L4 |
| V-06 | Every upload has SHA-256 + source system | Block submit |
| V-07 | If G-01 non-empty, B-07 must exist | Block submit |
| V-08 | Same entity key, conflicting values across sections | Flag; T3 if severity High |
| V-09 | File type/size limits (≤ 25 MB; PDF/CSV/XLSX/JSON/YAML) | Block upload |
| V-10 | Free text ≤ 280 characters | Truncate prompt |
| V-11 | Unknown rate per dimension > 30% | Warn; confidence penalty |
| V-12 | All `G` items must have ≥1 evidence artifact | Mark dimension uncertifiable |

**Contradiction policy:** only a contradiction with severity ≥ High and impact on a `G` item triggers T3. Everything else is resolved conservatively (lower score) and logged.

---

## 17. Completeness Gate

A submission is `ACCEPTED` only when:

1. All required fields answered (value or `Unknown`+reason).
2. All CSV templates pass schema.
3. Every `G` item has a hashed evidence artifact.
4. No unresolved High-severity contradiction.
5. Submitter identity and timestamp recorded (ASM-47).

Otherwise it is `DRAFT`, and at the deadline becomes `LAPSED` → all unanswered items score 0 with `NON_RESPONSE`.

---

## 18. Non-Response Defaults

| Situation | Default score | Flag | Effect |
|---|---|---|---|
| Required field blank at deadline | 0 | `NON_RESPONSE` | Lowers dimension score |
| `Unknown · NC` | 0 | `NOT_COLLECTED` | Recorded as evidence gap |
| `Unknown · NA` | Excluded | `NOT_APPLICABLE` | Weight renormalised |
| `Unknown · RE` | 0 | `RESTRICTED` | Noted in finding |
| Evidence missing for `G` | 0 | `UNCERTIFIABLE` | Gate fails, cap applies |

---

## 19. Capture Matrix — 114/114 Audit Items

| Item | Captured by | Method |
|---|---|---|
| STR-01 | B-01 | E |
| STR-02 | B-02 · A-07 | E |
| STR-03 | B-03 | E |
| STR-04 | B-04 | Q |
| STR-05 | B-05 | E |
| STR-06 | B-06 | E |
| STR-07 | B-07 | E |
| STR-08 | B-08 | Q |
| STR-09 | B-09 | E |
| GRC-01 | C-01 · AUT-05 | E |
| GRC-02 | C-02 | E |
| GRC-03 | C-03 | E |
| GRC-04 | C-04 | E |
| GRC-05 | C-05 · G-01 | E |
| GRC-06 | C-06 · A-03 | E |
| GRC-07 | C-07 | E |
| GRC-08 | C-08 | E |
| GRC-09 | C-09 | E |
| GRC-10 | C-10 · D-09 | E |
| GRC-11 | C-11 | E |
| GRC-12 | C-12 · A-09 | E |
| DAT-01 | D-01 | E |
| DAT-02 | D-02 | E |
| DAT-03 | D-03 | E |
| DAT-04 | D-04 | E |
| DAT-05 | D-05 | Q |
| DAT-06 | D-06 | E |
| DAT-07 | D-07 | Q |
| DAT-08 | D-08 | E |
| DAT-09 | D-09 | Q |
| DAT-10 | D-10 | E |
| PLT-01 | E-01 | E |
| PLT-02 | E-02 · AUT-05 | Q |
| PLT-03 | E-03 | Q |
| PLT-04 | E-04 | Q |
| PLT-05 | E-05 · AUT-06 | E |
| PLT-06 | E-06 | Q |
| PLT-07 | E-07 | Q |
| PLT-08 | E-08 | Q |
| PLT-09 | E-09 | E |
| PLT-10 | E-10 | E |
| MAL-01 | F-01 | E |
| MAL-02 | F-02 · AUT-07 | E |
| MAL-03 | F-03 | E |
| MAL-04 | F-04 | E |
| MAL-05 | F-05 | E |
| MAL-06 | F-06 | E |
| MAL-07 | F-07 | E |
| MAL-08 | F-08 | E |
| MAL-09 | F-09 | Q |
| MAL-10 | F-10 | E |
| APR-01 | G-01 · G-02 · C-05 · AUT-01 | E |
| APR-02 | G-01 | E |
| APR-03 | G-01 | E |
| APR-04 | G-03 · AUT-04 | E |
| APR-05 | G-04 | E |
| APR-06 | G-05 · AUT-02 | E |
| APR-07 | G-06 | E |
| APR-08 | G-07 | E |
| APR-09 | G-08 | Q |
| APR-10 | G-09 | E |
| APR-11 | G-10 | E |
| APR-12 | G-11 | E |
| APR-13 | G-12 | E |
| SEC-01 | H-01 | Q |
| SEC-02 | H-02 | Q |
| SEC-03 | H-03 | E |
| SEC-04 | H-04 | E |
| SEC-05 | H-05 | Q |
| SEC-06 | H-06 | E |
| SEC-07 | H-07 | E |
| SEC-08 | H-08 | E |
| SEC-09 | H-09 | E |
| ETH-01 | I-01 | E |
| ETH-02 | I-02 | E |
| ETH-03 | I-03 | E |
| ETH-04 | I-04 | E |
| ETH-05 | I-05 | E |
| ETH-06 | I-06 | E |
| ETH-07 | I-07 | E |
| ETH-08 | I-08 | E |
| TAL-01 | J-01 · AUT-08 | Q |
| TAL-02 | J-02 · G-11 | E |
| TAL-03 | J-03 | E |
| TAL-04 | J-04 | E |
| TAL-05 | J-05 | Q |
| TAL-06 | J-06 | E |
| TAL-07 | J-07 | E |
| TAL-08 | J-08 | Q |
| VAL-01 | K-01 | E |
| VAL-02 | K-02 | E |
| VAL-03 | K-03 | Q |
| VAL-04 | K-04 | E |
| VAL-05 | K-05 | E |
| VAL-06 | K-06 · AUT-09 | Q |
| VAL-07 | K-07 | E |
| VAL-08 | K-08 | E |
| OBS-01 | L-01 | Q |
| OBS-02 | L-02 | Q |
| OBS-03 | L-03 | E |
| OBS-04 | L-04 · F-02 | E |
| OBS-05 | L-05 | Q |
| OBS-06 | L-06 | Q |
| OBS-07 | L-07 | E |
| OBS-08 | L-08 | E |
| OBS-09 | L-09 | Q |
| ECO-01 | M-01 · C-07 | E |
| ECO-02 | M-02 | E |
| ECO-03 | M-03 | E |
| ECO-04 | M-04 | E |
| ECO-05 | M-05 | E |
| ECO-06 | M-06 | E |
| ECO-07 | M-07 | E |
| ECO-08 | M-08 | Q |

**Coverage: 114 / 114. Method mix: E (evidence) 87 · Q (closed question) 27 · auto-derived overlays 12.**

---

## 20. Submission Package (what each role returns)

| Element | Required | Format |
|---|---|---|
| Completed section | Yes | Form JSON |
| Evidence artifacts | Yes (for G items) | Files with SHA-256 |
| Unknown reason codes | Yes where used | Enum |
| Rationale (score < 3) | Yes | ≤ 280 chars |
| Attestation checkbox | Yes | Signed |
| Delegation record (if delegated) | Optional | Person + date |

---

## 21. Interaction Summary

| Metric | Value |
|---|---|
| Touchpoints | 3 (T0 auto, T1 form, T2 sign-off) |
| Synchronous meetings | 1 |
| Forms per role | 1 |
| Max fields per role | 18 |
| Follow-up interviews | 0 by design |
| Expected cycle time | 10 business days |
| Coverage | 114/114 audit items |
