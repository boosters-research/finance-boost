# Enterprise AI Maturity Model Audit
## EA-TRL Readiness Level (1–10), Audit Checklist & Scoring Mechanism

| Field | Value |
|---|---|
| Document ID | EA-TRL-001 |
| Version | 1.1 (corrected 2026-12-21) |
| Status | Baselined |
| Scope | Enterprise AI-Transformation Readiness, with mandatory AI-pair automation |
| Items | 114 audit checks across 12 dimensions |
| Output | Composite score (0–100) + Certified Level (1–10) |
| Related | FW-DM-002 (D25 / ASM models) |

---

# Part A — The Maturity Scale

**Enterprise AI-Transformation Readiness Level (EA-TRL), 1–10.** Readiness is *not* a single score; it is the **minimum** of three independent constraints: the composite score band, the all-mandatory-criteria gate, and hard caps from missing controls.

| Level | Name | Defining characteristic | Automation posture | Typical evidence |
|---|---|---|---|---|
| 1 | Latent | No strategy, shadow AI, no inventory | Humans only; ad hoc copilots | None / hearsay |
| 2 | Exploring | Awareness, policy drafted, inventory started | Individual opt-in tooling | Register v0, draft policy |
| 3 | Piloting | Funded pilots, use-case portfolio, risk tiering | Named pilots, no production scale | Pilot charters, tiering |
| 4 | Standardizing | Reference architecture, platform, guardrails, identity | Templated automation, HITL default | Architecture doc, eval harness |
| 5 | Operating | AI-pair in production for defined tasks, AgentOps | **Mandatory AI-pair** with assigned autonomy | Task ledger, oversight plan |
| 6 | Assured | Model risk mgmt, incident response, audit trail, compliance mapping | Autonomy within policy, exception escalation | Control tests, attestations |
| 7 | Scaling | Portfolio management, FinOps, ecosystem, continuous monitoring | Supervised autonomy, sampled audit | Unit economics, drift SLOs |
| 8 | Adaptive | Closed-loop self-improvement with isolation and gating | Bounded autonomy, evidence-based promotion | IMP/DRM/SIM loop records |
| 9 | Transformational | Operating model redesigned, value realization measured | AI-pair is the default work unit | Benefit realization, role redesign |
| 10 | Frontier | Industry-leading, standards-setting, federated | Cross-org federation, continuous assurance | Peer-reviewed, standards body |

---

# Part B — Dimensions & Weights

| # | Dimension | Code | Weight | Rationale |
|---|---|---|---|---|
| 1 | Strategy & Leadership | STR | 7% | Direction, but cheap to fake |
| 2 | Governance, Risk & Compliance | GRC | 11% | Highest regulatory exposure |
| 3 | Data Readiness & Lineage | DAT | 10% | Garbage-in is the top failure mode |
| 4 | Platform & Architecture | PLT | 10% | Determines scale ceiling |
| 5 | Agent & Model Engineering | MAL | 10% | Quality of the actual automations |
| 6 | **AI-Pair Operating Model** | **APR** | **14%** | **Enforced control; highest weight** |
| 7 | Security & Identity | SEC | 10% | Agent = new attack surface |
| 8 | Safety, Ethics & Trust | ETH | 7% | License to operate |
| 9 | Talent, Skills & Culture | TAL | 6% | Adoption bottleneck |
| 10 | Delivery & Value Realization | VAL | 6% | Proves it was worth it |
| 11 | Observability & Assurance | OBS | 6% | Detect and prove |
| 12 | Ecosystem, Interop & Supply Chain | ECO | 3% | Future-proofing |

**Level notation:** in this document `L1`–`L10` always mean EA-TRL levels. They are not the framework autonomy levels L0–L4; task autonomy uses A0–A5, mapped to finance controls in `maturity/policy/ai_pair_finance_overlay.json`.

**Type legend:** `G` = gate (fail caps the level) · `M` = mandatory (must score ≥3 to allow that level) · `S` = scored (contributes to dimension score only).

---

# Part C — The Audit Checklist (114 items)

## C1. Strategy & Leadership (STR) — 9

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| STR-01 | L2·M | Board-approved AI strategy exists | Signed strategy, board minutes | Dated, owned, with measurable objectives |
| STR-02 | L2·M | Executive sponsor and AI steering committee with charter | Charter, RACI, meeting minutes | Decision rights and quorum defined |
| STR-03 | L3·S | Use-case portfolio with prioritization and value hypotheses | Portfolio register, scoring model | Each use case has owner + value hypothesis |
| STR-04 | L3·S | Multi-year investment and funding model committed | Budget lines, approval memo | Funding beyond pilot horizon |
| STR-05 | L4·S | AI embedded in EA roadmap and target operating model | Roadmap, TOM diagram | AI appears as a first-class capability |
| STR-06 | L4·M | AI risk appetite statement with tolerance thresholds | Risk appetite doc | Quantified thresholds, board-approved |
| STR-07 | L5·M | AI-pair mandate encoded in operating model and job design | Operating model, role descriptions | Pair-owner role exists formally |
| STR-08 | L6·S | Board AI literacy and quarterly value review | Training records, board pack | Quarterly cadence with metrics |
| STR-09 | L7·S | Build-buy-partner and ecosystem strategy | Sourcing strategy, partner map | Decision criteria documented |

## C2. Governance, Risk & Compliance (GRC) — 12

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| GRC-01 | L2·G | Complete AI inventory/register of models, agents, use cases | Register export, sample 10 entries | 100% of production automations listed |
| GRC-02 | L2·M | AI policy set: acceptable use, data, model, agent | Policy docs, acknowledgement log | Published, versioned, attested |
| GRC-03 | L3·M | Risk classification and tiering per use case | Tiering rubric, classified register | Every use case tiered |
| GRC-04 | L4·M | Model risk management: independent validation and challenge | Validation reports, challenge log | Independent from builders |
| GRC-05 | L4·M | Human oversight and accountability matrix | RACI per automation | Every automation has accountable human |
| GRC-06 | L5·S | Regulatory mapping (EU AI Act, ISO/IEC 42001, NIST AI RMF, sector rules) | Control crosswalk | Controls mapped and tested |
| GRC-07 | L5·S | Third-party/supplier AI due diligence | Vendor assessments | All material vendors assessed |
| GRC-08 | L5·G | AI incident and escalation process with reporting timelines | Runbook, incident log | Tested, with defined SLAs |
| GRC-09 | L6·S | Audit rights, retention, and evidence repository | Repository, retention schedule | Tamper-evident, queryable |
| GRC-10 | L6·S | Cross-border data and residency controls | Residency policy, config | Enforced technically, not just policy |
| GRC-11 | L7·S | Continuous control monitoring and testing | Automated test results | Controls tested on schedule |
| GRC-12 | L8·S | Board/regulator attestation and reporting | Attestation filings | Signed, current |

## C3. Data Readiness & Lineage (DAT) — 10

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| DAT-01 | L2·M | Data catalog with ownership | Catalog export | Owner assigned per domain |
| DAT-02 | L3·S | Data quality SLAs and profiling | Quality dashboards | SLAs defined and monitored |
| DAT-03 | L3·M | Classification and PII tagging | Tag samples | Automated, not manual-only |
| DAT-04 | L4·M | End-to-end lineage | Lineage graph | Source→output traceable |
| DAT-05 | L4·M | Purpose limitation and access control | Access policies, audit | Deny-by-default, purpose-bound |
| DAT-06 | L5·S | RAG/knowledge corpus governance and freshness | Corpus registry, staleness metrics | Freshness SLO met |
| DAT-07 | L5·S | Vector/graph store lifecycle and re-embedding policy | Index config, migration log | Model-change re-embed plan |
| DAT-08 | L6·S | Data contracts and schema registry | Contract files | Breaking changes gated |
| DAT-09 | L6·S | Residency and sovereignty enforcement | Region configs, egress logs | Technically enforced |
| DAT-10 | L7·S | Synthetic data governance and provenance | Synthetic set registry | Provenance + quality score |

## C4. Platform & Architecture (PLT) — 10

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| PLT-01 | L3·M | Reference architecture and standards published | Architecture doc | Covers agent, tool, model, data |
| PLT-02 | L4·M | Model gateway / provider abstraction | Gateway config | No direct provider calls from agents |
| PLT-03 | L4·M | Agent runtime with sandbox and isolation | Runtime config, sandbox spec | Per-task ephemeral isolation |
| PLT-04 | L4·M | Environment separation (dev/stage/prod) with IaC | Pipelines, IaC repo | No prod changes outside pipeline |
| PLT-05 | L5·M | Tool/MCP integration layer and registry | Registry, allowlist | Tools registered and scoped |
| PLT-06 | L5·S | Orchestration engine with durable execution | Run history | Resumable after failure |
| PLT-07 | L5·S | Cost telemetry and FinOps | Cost dashboards | Per-run attribution |
| PLT-08 | L6·S | Resilience: fallback, rate limits, circuit breakers | Config, chaos results | Degradation tested |
| PLT-09 | L7·S | Multi-region DR and capacity planning | DR runbook, load tests | RTO/RPO defined and met |
| PLT-10 | L8·S | Interop standards (MCP/A2A) and federation readiness | Conformance report | Protocol conformance proven |

## C5. Agent & Model Engineering (MAL) — 10

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| MAL-01 | L3·M | Versioned prompt/agent artifact registry | Registry, version history | Immutable, digest-pinned |
| MAL-02 | L4·G | Evaluation harness with golden sets | Eval suite, results | Runs in CI on every change |
| MAL-03 | L4·S | Model selection and benchmark discipline | Benchmark log | Documented selection rationale |
| MAL-04 | L4·S | Context engineering standards | Prompt/context guidelines | Published and followed |
| MAL-05 | L5·M | Least-privilege tool scoping | Tool bindings, scopes | No ambient authority |
| MAL-06 | L5·S | Agent lifecycle: design → deploy → retire | Lifecycle policy | Retirement path defined |
| MAL-07 | L5·M | Guardrail composition and testing | Rail config, test results | Fail-closed, tested |
| MAL-08 | L6·S | Memory design and consolidation | Memory spec, jobs | Retention + forgetting policy |
| MAL-09 | L6·S | Regression gates in CI | Gate config, blocked builds | Quality gates block release |
| MAL-10 | L8·G | Self-improvement with isolation and gating | IMP-07/08/09 records | Different generator/judge models |

## C6. AI-Pair Operating Model (APR) — 13 *(enforced control)*

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| APR-01 | L3·G | Every automated task has a named human pair-owner | Task register vs HR | 100% coverage, zero orphans |
| APR-02 | L3·G | Autonomy level (A0–A5) assigned per task | Autonomy register | Every task classified |
| APR-03 | L4·M | Reversibility and blast-radius classification | Classification sheet | Irreversible tasks flagged |
| APR-04 | L4·G | Human-in-the-loop approval for irreversible/high-risk actions | Approval logs, sampled runs | No bypass path found |
| APR-05 | L4·M | Shared task ledger attributing human vs AI output | Ledger export | Per-task provenance |
| APR-06 | L5·M | Orphan-automation detection running continuously | Detection report | Automated, with alerting |
| APR-07 | L5·M | Handoff protocol with structured context transfer | Handoff schema, samples | No raw-chat handoffs |
| APR-08 | L5·M | Oversight sampling and QA plan per pair | Sampling plan, QA results | Defined rate, results acted on |
| APR-09 | L5·M | Escalation and override with SLA | Runbook, SLA metrics | Human can halt within SLA |
| APR-10 | L6·S | Pair performance metrics (throughput, quality, override rate, toil) | Dashboard | Tracked per pair |
| APR-11 | L6·S | Evidence-based autonomy promotion policy | Promotion records | A-level upgrades require evidence |
| APR-12 | L7·S | Role redesign and pair training | Job architecture, training | Roles updated for pairing |
| APR-13 | L7·S | Pair accountability in performance management | PM framework | Human accountable for AI output |

**A0–A5 autonomy scale:** A0 suggest-only · A1 act-with-approval · A2 act-with-notification · A3 act-within-policy · A4 supervised autonomy with sampling · A5 bounded full autonomy (requires L8+).

## C7. Security & Identity (SEC) — 9

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| SEC-01 | L4·G | Workload/agent identity (SPIFFE/DID) | Identity registry | No shared or static identities |
| SEC-02 | L4·M | Secrets management and brokering | Vault config | Short-lived, never in prompts |
| SEC-03 | L5·M | Least-privilege tool scopes and per-call consent | Scope policies | Consent required for sensitive tools |
| SEC-04 | L5·M | Prompt injection and data-exfiltration defenses | Test results | Detects indirect injection |
| SEC-05 | L5·M | Sandbox and egress controls | Netpol config | Default-deny egress |
| SEC-06 | L6·G | Supply chain: SBOM/AI-BOM and signed artifacts | Attestations | Signed, verifiable |
| SEC-07 | L5·S | Threat modeling (MITRE ATLAS) | Threat models | Updated per release |
| SEC-08 | L6·S | Red teaming and adversarial testing | Campaign reports | Regular, findings remediated |
| SEC-09 | L7·S | Agent abuse detection and response | Detection rules | Monitored and tuned |

## C8. Safety, Ethics & Trust (ETH) — 8

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| ETH-01 | L3·M | Responsible AI principles and review board | Charter, minutes | Review before high-risk launch |
| ETH-02 | L4·M | Transparency and AI disclosure to users | UI samples | Users know they interact with AI |
| ETH-03 | L5·M | Content safety and moderation | Rail config | Enforced at input and output |
| ETH-04 | L5·S | Bias and fairness testing | Test reports | Tested per use-case class |
| ETH-05 | L5·S | Ethics escalation path | Runbook | Defined decision authority |
| ETH-06 | L6·S | Worker impact and dignity assessment | Impact assessments | Done before role changes |
| ETH-07 | L6·S | Grievance and redress mechanism | Process, case log | Accessible and tracked |
| ETH-08 | L7·S | Environmental/sustainability accounting | Energy/carbon metrics | Reported per workload |

## C9. Talent, Skills & Culture (TAL) — 8

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| TAL-01 | L3·M | AI literacy baseline for all staff | Training completion | ≥90% completion |
| TAL-02 | L4·M | Role-based upskilling for pair-owners | Curriculum, records | Mandatory before pairing |
| TAL-03 | L4·S | AI CoE or federated guild | Org chart | Clear mandate |
| TAL-04 | L4·S | Career paths and hiring for AI roles | Job families | Defined progression |
| TAL-05 | L5·S | Psychological safety and experimentation culture | Survey data | Measured and improving |
| TAL-06 | L5·S | Change management and communications plan | Plan, comms log | Executed per rollout |
| TAL-07 | L6·S | Knowledge management of prompts/playbooks | Knowledge base | Curated and versioned |
| TAL-08 | L7·S | Leadership AI fluency and succession | Exec training | Board-level fluency |

## C10. Delivery & Value Realization (VAL) — 8

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| VAL-01 | L3·M | Prioritized backlog with business cases | Backlog, cases | Each item has ROI estimate |
| VAL-02 | L4·S | Agile delivery with AI-specific definition of done | DoD checklist | Includes evals and safety |
| VAL-03 | L5·S | Baseline and time-to-value metrics | Baseline study | Baselines captured pre-launch |
| VAL-04 | L5·S | Pilot→production scaling playbook | Playbook | Repeatable, used |
| VAL-05 | L6·S | Benefit realization vs KPI | Benefit register | Measured post-launch |
| VAL-06 | L6·S | TCO and unit economics | Cost model | Per-task unit cost known |
| VAL-07 | L6·S | Adoption and value-leakage measurement | Usage analytics | Leakage quantified |
| VAL-08 | L7·S | Portfolio rationalization and decommission | Portfolio review | Retired use cases actioned |

## C11. Observability & Assurance (OBS) — 9

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| OBS-01 | L4·G | Agent tracing (OTel GenAI conventions) | Trace samples | End-to-end spans |
| OBS-02 | L4·M | Logging with PII redaction | Log samples | Redaction verified |
| OBS-03 | L5·S | Metrics: latency, cost, success, loop rate | Dashboards | Alert thresholds set |
| OBS-04 | L5·M | Eval datasets and judge calibration | Eval reports | Judges calibrated, bias checked |
| OBS-05 | L6·S | Online quality monitoring and drift detection | Drift alerts | Baselines + thresholds |
| OBS-06 | L6·S | Incident forensics and replay | Replay records | Deterministic reconstruction |
| OBS-07 | L7·G | Sealed benchmarks and independent assessor | Seal records, contract | Assessor independent |
| OBS-08 | L8·S | Meta-evaluation of the assessment | ASM-42 records | Assessment itself audited |
| OBS-09 | L8·S | Continuous assurance and audit automation | Automated evidence | Evidence generated, not assembled |

## C12. Ecosystem, Interop & Supply Chain (ECO) — 8

| ID | Lvl·Type | Audit Check | Evidence to Sample | Pass Criterion |
|---|---|---|---|---|
| ECO-01 | L5·M | Vendor/model portfolio with exit strategy | Portfolio, exit plans | No un-exitable dependency |
| ECO-02 | L5·M | Contractual AI clauses (liability, data use, indemnity) | Contract samples | Standard clauses in use |
| ECO-03 | L6·M | MCP/A2A interoperability conformance | Conformance report | Tested against spec |
| ECO-04 | L6·S | Open-source license compliance | SBOM license scan | No incompatible licenses |
| ECO-05 | L7·S | Marketplace/registry governance | Registry policy | Curated, trust-scored |
| ECO-06 | L7·S | Ecosystem risk monitoring | Monitoring feed | Advisories triaged |
| ECO-07 | L8·S | Federation and cross-org trust | Trust anchors | Verified peering |
| ECO-08 | L9·S | Standards contribution | WG membership, RFCs | Active participation |

---

# Part D — Scoring Mechanism

### D1. Item rubric (r = 0…4)

| r | Label | Descriptor |
|---|---|---|
| 0 | Absent | No practice, no evidence, or evidence contradicted |
| 1 | Initial | Ad hoc, individual, undocumented |
| 2 | Defined | Documented and repeatable, inconsistently applied |
| 3 | Managed | Measured, enforced, audited; exceptions handled |
| 4 | Optimized | Automated, continuously improved, benchmarked externally |

`M` and `G` items **pass only at r ≥ 3**. `S` items contribute proportionally.

### D2. Formulas

```
Item score      s_i  = r_i / 4
Dimension score D_d  = 100 × Σ(w_i · s_i) / Σ w_i        w_i = 2 if M/G, else 1
Composite score S    = Σ_d (W_d × D_d)                   Σ W_d = 1.00
Coverage K           = evidenced_items / 114
Confidence  C        = 0.6·K + 0.4·κ_norm                κ_norm = min(1, max(0,(κ−0.4)/0.4))
Prov. level          = band(S)
Criteria level       = max n where all M/G items with Lvl ≤ n pass
                       AND every D_d ≥ 8·(n−1)
Cap level            = min over failed gates of their cap
FINAL LEVEL          = min(Prov. level, Criteria level, Cap level)
```

### D3. Score → level bands

| S | 0–11 | 12–23 | 24–35 | 36–47 | 48–59 | 60–70 | 71–80 | 81–89 | 90–95 | 96–100 |
|---|---|---|---|---|---|---|---|---|---|---|
| Band | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |

### D4. Hard caps (a failed gate can never be averaged away)

| Failed item | Cap | Reason |
|---|---|---|
| GRC-01 (no inventory) | 2 | You cannot govern what you cannot see |
| APR-01 or APR-02 (orphan automation / no autonomy level) | 3 | Violates the AI-pair mandate |
| APR-04 (no HITL on irreversible actions) | 4 | Unacceptable blast radius |
| MAL-02 (no eval harness) | 4 | Quality is unmeasured |
| SEC-01 (no agent identity) | 5 | No attributable actor |
| GRC-08 (no incident process) | 5 | Cannot contain failure |
| OBS-01 (no tracing) | 5 | No audit trail |
| SEC-06 (no supply-chain attestation) | 6 | Untrusted components |
| OBS-07 (no sealed benchmark / independent assessor) | 7 | Cannot trust self-reported results |
| MAL-10 (self-improvement without isolation) | 7 | Model collapse / reward hacking risk |

### D5. AI-Pair coverage (enforcement metric)

```
Pair Coverage PC = automated tasks with a valid AI-Pair Covenant / total automated tasks
```

| PC | Consequence |
|---|---|
| 100% | Eligible for L4+ |
| 95–99% | Cap at L3, remediation plan required |
| < 95% | Cap at L2, escalation to steering committee |

Partial pairing is not partial credit; it is unmanaged automation.

### D6. Task-level autonomy ceiling (per automation)

```
Risk R = 0.30·regulatory_tier + 0.25·irreversibility
       + 0.20·data_sensitivity + 0.15·blast_radius + 0.10·novelty     (each 0–4)
```

| R | Max autonomy |
|---|---|
| < 1.5 | A4 — supervised autonomy |
| 1.5 to < 2.5 | A3 — act within policy |
| 2.5 to < 3.2 | A2 — act with notification |
| 3.2 to 3.7 | A1 — act with approval |
| > 3.7 | A0 — suggest only |

Assigning autonomy **above** the ceiling is an automatic finding and caps the enterprise at L4. The cap stays until a human requests reassessment and the CFO, or the CFO's agent, decides the case. Every decision is logged and can be cited as a precedent (decided 2026-12-20).

### D7. Certification thresholds

| Level | Who may certify | Extra requirement |
|---|---|---|
| 1–2 | Self-assessment | None |
| 3–4 | Internal audit | Evidence sampled ≥ 20% |
| 5–6 | Independent assessor | κ ≥ 0.7, K ≥ 0.9 |
| 7–8 | Accredited external body | Sealed benchmarks, on-site |
| 9–10 | Peer review + regulator engagement | Published case evidence |

### D8. Worked example

| Step | Result |
|---|---|
| Dimension scores | STR 62 · GRC 58 · DAT 66 · PLT 71 · MAL 64 · APR **72** · SEC 55 · ETH 60 · TAL 52 · VAL 61 · OBS 68 · ECO 48 |
| Composite S | **62.9** → band **L6** |
| Criteria level | all M/G pass to L6 except SEC-06 → **L5** |
| Caps | SEC-06 caps at 6; OBS-07 caps at 7 |
| **Final** | **min(6, 5, 6) = Level 5 (Operating)** |
| Report line | "Composite 62.9 (L6 band) held at L5 by SEC-06 supply-chain attestation; ECO 48 is the weakest dimension." |

---

# Part E — Data Models (extends D25, ASM-45…58)

| ID | Data Model | Purpose | Core Fields | Key Relationships | Innovations / Notes |
|---|---|---|---|---|---|
| ASM-45 | Assessment Instrument | Versioned audit checklist | `instrument_id`, `version`, `item_ids`, `scoring_model`, `published_at` | 1:N Audit Item | Immutable instrument versions |
| ASM-46 | Audit Item | One checklist question | `item_id`, `dimension`, `min_level`, `item_type`, `text`, `evidence_spec`, `weight` | N:1 Instrument; 1:N Audit Response | M/G/S typing enables gates |
| ASM-47 | Audit Response | Assessor answer for one item | `response_id`, `item_id`, `assessor_id`, `raw_score`, `rationale`, `answered_at` | N:1 Audit Item; 1:N Evidence Link | Dual-assessor option |
| ASM-48 | Evidence Link | Artifact backing a response | `link_id`, `response_id`, `artifact_uri`, `hash_sha256`, `sample_method` | N:1 Audit Response | Hash + sampling for anti-gaming |
| ASM-49 | Rubric Level Descriptor | 0–4 behavioural anchors | `rubric_id`, `dimension`, `level_value`, `descriptor`, `example_evidence` | 1:N Audit Item | Calibration anchor |
| ASM-50 | Dimension Score | Computed score per dimension | `dim_score_id`, `cycle_id`, `dimension`, `score`, `weight`, `items_passed` | N:1 ASM-31; 1:N Readiness Score | Formula-versioned |
| ASM-51 | Readiness Score | Composite score + final level | `readiness_id`, `cycle_id`, `composite`, `band_level`, `criteria_level`, `cap_level`, `final_level`, `confidence` | N:1 ASM-31; N:1 ASM-43 | Reproducible from inputs |
| ASM-52 | Gate / Cap Rule | Machine-readable cap logic | `rule_id`, `item_id`, `condition`, `cap_level`, `rationale` | N:M Audit Item | Policy-as-data, not prose |
| ASM-53 | Assessor Calibration Record | Inter-rater reliability and training | `calib_id`, `assessor_id`, `kappa`, `coverage`, `calibrated_at` | N:1 ASM-43 | κ ≥ 0.7 to certify |
| ASM-54 | AI-Pair Covenant | Binding human↔AI task agreement | `covenant_id`, `task_id`, `human_owner`, `agent_version`, `autonomy_level`, `reversibility`, `review_cadence`, `status` | N:1 ORC-09; N:1 AGT-02 | The enforcement artifact |
| ASM-55 | Autonomy Level Assignment | A0–A5 with ceiling check | `assignment_id`, `covenant_id`, `assigned_level`, `risk_score`, `ceiling_level`, `approved_by` | N:1 ASM-54 | Above-ceiling = finding |
| ASM-56 | Pair Task Ledger | Per-task human vs AI attribution | `entry_id`, `task_id`, `actor_type`, `actor_id`, `action`, `output_ref`, `timestamp` | N:1 ASM-54 | Makes "who did what" auditable |
| ASM-57 | Oversight Sampling Plan | QA sampling design per pair | `plan_id`, `covenant_id`, `sample_rate`, `criteria`, `last_run`, `defect_rate` | N:1 ASM-54 | Risk-based sampling |
| ASM-58 | Orphan Automation Finding | Automation lacking a valid pair | `finding_id`, `task_id`, `detected_at`, `severity`, `remediation_ref` | N:1 ASM-36 | Caps level; auto-escalates |

---

# Part F — Assessment Workflow

1. **Scope** — select business units, automations, and level target → freeze instrument version (ASM-45).
2. **Evidence pull** — automated collection first (traces, registries, attestations), manual only for gaps (ASM-48).
3. **Score** — two independent assessors per dimension; reconcile to κ ≥ 0.7 (ASM-47, ASM-53).
4. **Compute** — dimension scores → composite → band → criteria → caps → final (ASM-50/51).
5. **Gate review** — every `G` failure generates a finding with a named owner and date (ASM-36/37).
6. **Certify** — assign certification authority by level (Part D7); record independence controls (ASM-43).
7. **Feed the loop** — findings → PRISMA review → TOGAF change request → improvement plan.
8. **Re-assess** — quarterly for L1–4, semi-annual for L5–6, annual + triggered for L7+.

**Anti-gaming controls:** evidence hashes and randomized re-sampling; sealed benchmarks; assessor independence enforced by `ASM-43`; the assessment itself is assessed by `ASM-42`; any automation above its autonomy ceiling caps the level at 4 (D6) and stays a finding until it is fixed or reassessed.
