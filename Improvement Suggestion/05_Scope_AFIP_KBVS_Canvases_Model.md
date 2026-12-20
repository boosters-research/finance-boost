# Scope — Agentic AI Framework Improvement Process & Knowledge Base Visualisation System
## With Rational Decision Model, Decision Canvases, Mathematical Model and Constraints

| Field | Value |
|---|---|
| Document ID | SCOPE-AFIP-KBVS-001 |
| Version | 1.1 (corrected 2026-12-21) |
| Status | For decision |
| Decision model | Rational Decision Model (RDM), 8 stages |
| Canvases | 3 (Scope · Decision · Evidence & Delivery) |
| Programs | AFIP (improvement process) · KBVS (knowledge visualisation) |
| Related | FW-DM-002 (D22–D25), EA-TRL-001/002 |

---

# 1. Executive Scope Statement

Two programmes are chartered, sharing one decision and governance spine.

| Programme | Code | One-line scope | Primary outcome |
|---|---|---|---|
| Agentic AI Framework Improvement Process | **AFIP** | A governed, evidence-based loop that turns assessment findings into gated, reversible framework changes | Raise EA-TRL by ≥1 level per cycle without safety regression |
| Knowledge Base Visualisation System | **KBVS** | A semantic, role-aware visual layer over the framework and enterprise knowledge base | Cut time-to-answer by ≥40% with ≥90% retrieval recall |

Both are **decision-support systems**, not data dumps: every artifact must terminate in a named decision, an owner, and a measurable consequence.

---

# 2. Programme A — AFIP Scope

## 2.1 Purpose

Convert assessment findings (EA-TRL), operational signals (drift, incidents, cost), and dream/simulation hypotheses into a ranked, constrained, reversible improvement portfolio — and prove the benefit.

## 2.2 In scope

| # | Included | Boundary |
|---|---|---|
| A1 | Intake of findings from EA-TRL, PRISMA reviews, incident postmortems | Consumes ASM-36, ASM-14 |
| A2 | Hypothesis formation and capability-gap mapping | Produces IMP-01, IMP-02 |
| A3 | TOGAF ADM change pipeline (vision → target → gap → roadmap → work package) | ASM-15…ASM-30 |
| A4 | Candidate engineering, isolated evaluation, judge separation | IMP-03…IMP-11 |
| A5 | Promotion gates, canary, rollback | IMP-12…IMP-15 |
| A6 | Benefit realization and KPI verification | ASM-38…ASM-41 |
| A7 | Decision records and rationale capture | ASM-26, ASM-30 |

## 2.3 Out of scope

- Model pre-training, fine-tuning infrastructure, GPU procurement.
- Business-unit process redesign beyond AI-pair role changes.
- Vendor commercial negotiation (consumes outputs only).
- Content authoring for the knowledge base (KBVS consumes it).
- Regulatory filing execution (produces evidence, not submissions).

## 2.4 Actors

| Actor | Responsibility |
|---|---|
| Improvement Board | Owns portfolio, approves gates, arbitrates constraints |
| Framework Owner | Accountable for EA-TRL movement |
| AI CoE | Engineers candidates, runs evaluations |
| Risk & Compliance | Validates safety case and regulatory impact |
| Business Pair-Owner | Accepts operational change, owns benefit |
| Independent Assessor | Certifies results (ASM-43) |

## 2.5 Inputs / Outputs

| Inputs | Outputs |
|---|---|
| Assessment findings, gaps, incidents | Ranked improvement portfolio |
| Drift and cost telemetry | Approved change requests and work packages |
| PRISMA evidence tables | Candidate scorecards and promotion decisions |
| Simulation/dream hypotheses | Benefit realization records |
| Constraints (budget, capacity, risk) | Decision log with rationale |

---

# 3. Programme B — KBVS Scope

## 3.1 Purpose

Make the framework's knowledge (entities, decisions, findings, evidence) navigable as a **semantic graph with progressive disclosure**, so a user reaches the right artifact in ≤3 interactions.

## 3.2 In scope

| # | Included | Boundary |
|---|---|---|
| B1 | Ingestion of governed artifacts (D1–D25 entities, documents, decisions) | Read-only over source systems |
| B2 | Semantic indexing: embeddings, entity resolution, relation extraction | Produces MEM-10…MEM-15 |
| B3 | Graph construction and maintenance | KG nodes/edges with provenance |
| B4 | Multi-view rendering: graph, matrix, timeline, dependency, decision map | Web + embedded |
| B5 | Role-aware views and progressive disclosure | RBAC/ABAC-constrained |
| B6 | Search, filter, path-finding, "explain this decision" | Query ≤1 s p95 |
| B7 | Freshness, lineage and provenance display | Every node traceable |
| B8 | Accessibility and cognitive-load controls | WCAG 2.2 AA |

## 3.3 Out of scope

- Authoring or editing source content.
- Replacing the system of record.
- Free-form generative answers without citations.
- Public/anonymous access.
- Long-term archival storage.

## 3.4 Actors

| Actor | Responsibility |
|---|---|
| Knowledge Owner | Curates corpora, resolves ontology conflicts |
| Consumer (analyst, auditor, architect) | Uses views to make decisions |
| Platform SRE | Operates graph, index, render latency |
| Data Steward | Enforces classification and residency |
| Accessibility Reviewer | Validates WCAG and cognitive-load rules |

---

# 4. Scope Boundary Matrix

| Dimension | AFIP | KBVS | Shared |
|---|---|---|---|
| Data | Findings, evals, incidents | Documents, entities, edges | Provenance, classification |
| Users | Board, CoE, risk | Analysts, auditors, architects | Executives |
| Time horizon | Quarterly cycle | Continuous | Annual strategy |
| Change authority | Framework architecture | Visualisation layer | Governance board |
| Failure mode | Unsafe promotion | Misleading view | Loss of trust |
| Systems of record | ASM/IMP/DRM/SIM | Source repositories | Identity, audit |

---

# 5. Rational Decision Model (RDM)

## 5.1 Stages

| # | Stage | Question | Artifact |
|---|---|---|---|
| 1 | Frame | What decision, whose decision, by when? | Scope Canvas |
| 2 | Objectives | What are we optimizing? | Objective set O |
| 3 | Criteria & weights | How is each objective measured; how much does it matter? | C, w |
| 4 | Alternatives | What are the real options, including "do nothing"? | A |
| 5 | Evidence | What do we know, with what uncertainty? | Scores s, probabilities p |
| 6 | Constraints | What is infeasible regardless of score? | Feasible set F |
| 7 | Evaluate & choose | Which option maximizes expected utility subject to F? | a* |
| 8 | Commit, monitor, learn | Who acts, what reverses it, what did we learn? | Decision record |

## 5.2 Canvas ↔ RDM mapping

| Canvas | RDM stages | Purpose |
|---|---|---|
| Canvas 1 — Scope | 1 | Frame the decision and boundary |
| Canvas 2 — Decision | 2, 3, 4, 5, 6, 7 | Structure criteria, alternatives, constraints, choice |
| Canvas 3 — Evidence & Delivery | 8 | Commit, instrument, review |

## 5.3 Bounded rationality clause

The model is deliberately **satisficing-compatible** (Simon): when the feasible set is large or evidence is thin, accept the first alternative with `U(a) ≥ U_target` rather than solving for the optimum. The optimum is a benchmark, not a mandate.

---

# 6. Canvas 1 — Scope Canvas

| Block | Prompt | AFIP | KBVS |
|---|---|---|---|
| Decision to be made | What exactly is being decided? | Which improvements enter the next cycle | Which visualisation architecture to build |
| Decision owner | Single accountable person | Improvement Board chair | CTO |
| Deadline | By when must it be decided? | End of quarter | 6 weeks |
| Problem statement | What hurts today? | Improvements are ad hoc; benefit unproven | Knowledge is findable only by experts; 40% of time is search |
| Objective | Outcome we want | +1 EA-TRL level, zero safety regression | −40% time-to-answer, ≥90% recall |
| In scope | What we will touch | D22–D25 entities, gates, benefit tracking | Ingest, index, graph, views, search |
| Out of scope | Explicit exclusions | Model training, vendor negotiation | Authoring, system of record, free-form answers |
| Actors | Who is affected | Board, CoE, risk, pair-owners | Analysts, auditors, architects |
| Inputs | What we receive | Findings, telemetry, evidence | Governed artifacts, metadata, ACLs |
| Outputs | What we produce | Portfolio, change requests, benefit records | Views, paths, explanations |
| Interfaces | Systems we touch | ASM, IMP, OBS, COM | CMS, wiki, repos, IdP, graph DB |
| Assumptions | What we assume true | Evidence exists; assessor independent | Metadata quality ≥80%; ACLs available |
| Success test | How we know it worked | Level up + benefit realized + no incident | Time/recall/latency targets met |
| Reversibility | Can we undo? | Yes — canary + rollback | Yes — feature-flagged views |

---

# 7. Canvas 2 — Rational Decision Canvas

| Block | Prompt | AFIP content | KBVS content |
|---|---|---|---|
| Decision statement | One sentence | "Select the improvement portfolio for Q3 under budget and risk constraints." | "Select the KBVS architecture for build." |
| Objectives (O) | What we maximize | Value, safety, speed, durability | Time-to-answer, recall, adoption, cost |
| Criteria (C) | Measurable proxies | Benefit score, risk score, cycle time, reversibility | TTV, TCO, differentiation, risk, scale, UX |
| Weights (w) | Elicited, sum = 1 | Benefit .30 · Risk .25 · Speed .25 · Durability .20 | TTV .20 · Cost .15 · Diff .15 · Risk .15 · Scale .15 · UX .20 |
| Alternatives (A) | Include do-nothing | A1 fix gates · A2 add dreaming · A3 scale sim · A4 do nothing | A1 buy · A2 build 3D · A3 hybrid OSS · A4 extend wiki |
| Evidence | Source + confidence | Eval batteries, incident data, PRISMA | Vendor benchmarks, pilot, cost model |
| Constraints | Hard limits | Budget, WIP, regulatory, precedence | Budget, FTE, 6-month window, WCAG |
| Scoring | Normalized utility | Weighted sum table | Weighted sum table |
| Recommendation | Chosen + rationale | Portfolio maximizing U within F | A1 (see §12) |
| Reversibility | Cost to undo | Canary + rollback | Feature flag + dual-run |
| Decision record | Where logged | ASM-30 | ASM-30 |
| Review date | When revisited | 90 days | 30 days post-launch |

---

# 8. Canvas 3 — Evidence & Delivery Canvas

| Block | Prompt | AFIP | KBVS |
|---|---|---|---|
| Workstreams | What work packages | Intake · Evaluate · Gate · Rollout · Realize | Ingest · Index · Graph · Views · Harden |
| Dependencies | What must precede | Evidence before gate; gate before canary | ACLs before views; graph before search |
| Risks | What can go wrong | Unsafe promotion; benefit illusion | Misleading graph; stale index |
| Controls | How we detect | Judge separation, canary metrics, audit | Provenance badges, freshness SLO, recall tests |
| KPIs | How we measure | ΔLevel, ΔBenefit, incident rate, cycle time | TTA, recall@k, p95 latency, adoption |
| Data sources | Where evidence lives | OBS traces, eval runs, benefit register | Graph store, logs, user studies |
| Governance | Cadence and forum | Monthly board, quarterly re-score | Bi-weekly steering |
| Cost | Build + run | 4 FTE + evaluation compute | $450k build + $90k/yr run |
| Benefits | Quantified | Risk reduction, throughput, compliance | 12k hours/yr recovered |
| Exit criteria | When to stop | Benefit < cost for 2 cycles | Recall < 0.8 after 2 iterations |
| Decision log | Where recorded | IMP-16 / ASM-26 | ASM-26 |

---

# 9. Mathematical Model

## 9.1 Sets and notation

```
A = {a_1, ..., a_n}          alternatives
C = {c_1, ..., c_m}          criteria
w ∈ R^m,  w_j ≥ 0,  Σ_j w_j = 1
s_ij                          raw score of a_i on c_j
u_ij ∈ [0,1]                  normalized score
U_i                           utility of a_i
x_i ∈ {0,1}                   selection variable
b_i, h_i, ρ_i                 budget, headcount, risk of a_i
B, H, P                       caps
P ⊆ A×A                       precedence relation
D                             coverage dimensions
```

## 9.2 Normalization

```
Benefit criterion:  u_ij = (s_ij − min_j s) / (max_j s − min_j s)
Cost criterion:     u_ij = (max_j s − s_ij) / (max_j s − min_j s)
```

Degenerate range (`max = min`) → `u_ij = 1` for all alternatives (criterion carries no information).

## 9.3 Utility

```
U_i = Σ_j w_j · u_ij
```

Risk-adjusted utility with loss aversion λ ≥ 0:

```
RU_i = E[U_i] − λ · CVaR_α(L_i)
```

where `CVaR_α(L) = E[L | L ≥ VaR_α(L)]` is the expected tail loss.

## 9.4 Weight elicitation (AHP)

Pairwise matrix `M` (m×m), `M_jk ≈ w_j / w_k`, `M_kj = 1/M_jk`.

```
w = principal eigenvector of M, normalized so Σ w_j = 1
λ_max = largest eigenvalue
CI = (λ_max − m) / (m − 1)
CR = CI / RI(m)          accept if CR < 0.10
```

## 9.5 Selection problem (constrained portfolio)

```
maximize    Σ_i U_i · x_i
subject to  Σ_i b_i x_i ≤ B                      (budget)
            Σ_i h_i x_i ≤ H                      (headcount)
            Σ_i ρ_i x_i ≤ P                      (risk appetite)
            x_i ≤ x_j        ∀ (j,i) ∈ P         (precedence)
            Σ_i a_id x_i ≥ 1 ∀ d ∈ D             (coverage)
            x_i = 0          ∀ i ∈ Forbidden     (regulatory)
            l_d ≤ (Σ_{i∈d} b_i x_i)/B ≤ u_d      (portfolio balance)
            x_i ∈ {0,1}
```

**Feasible set** `F = { x : all constraints hold }`. If `F = ∅`, relax the lowest-priority constraint and record the relaxation (never silently).

**Dual interpretation:** shadow price `λ_B = ∂U*/∂B` tells the marginal value of one more unit of budget — the number the board should see.

## 9.6 Satisficing fallback

```
a* = first a ∈ A (ordered by U) with U(a) ≥ U_target and a ∈ F
```

Use when `n > 100`, when scores are ordinal, or when evidence confidence < 0.6.

## 9.7 Robustness

```
Regret:        R(a) = max_{a'} U(a') − U(a)
Minimax:       a* = argmin_a max_θ R(a, θ)
Weight swing:  rank stable if sign(U_i − U_k) unchanged for w ± δ
```

Report the **swing threshold**: the weight change at which the winner changes.

## 9.8 AFIP-specific model

Capability state `Q_t ∈ [0,100]^12` (one per EA-TRL dimension).

```
Intervention π has effect   ΔQ_π ~ N(μ_π, σ_π²)
Net value                   ENV(π) = p_π·ΔV_π − (1−p_π)·L_π − C_π
Promotion rule              promote if P(ΔQ_π > 0 | data) ≥ 1−α
                                   and ENV(π) > 0
                                   and SafetyCase(π) = PASS
WIP constraint              L = λ·W  ≤ L_max        (Little's Law)
Cycle constraint            Σ_{π∈cycle} e_π ≤ E_cycle
```

Bayesian update after canary:

```
p_π ← (p_π · L(data|success)) / (p_π · L(data|success) + (1−p_π)·L(data|failure))
```

## 9.9 KBVS-specific model

Graph `G = (V, E)`, `|V| = N`, `|E| = M`.

```
Edge rule            (u,v) ∈ E  ⇔  cos(e_u, e_v) ≥ τ
Layout (stress)      min Σ_{u<v} w_uv (‖p_u − p_v‖ − d_uv)²
Modularity           Q = (1/2M) Σ_ij [A_ij − k_i k_j / 2M] δ(c_i, c_j)
Relevance            r(q,v) = α·sim(q,v) + β·centrality(v) + γ·recency(v)
View information     IG(V_view) = H(KB) − H(KB | V_view)
Clutter              χ = M / N²
Coverage             Cov = |∪_{v∈V_view} topic(v)| / |topics|
```

## 9.10 Combined portfolio

One budget, two programmes:

```
maximize  Σ_i U_i x_i  +  Σ_k U_k x_k
s.t.      Σ b_i x_i + Σ b_k x_k ≤ B_total
          shared headcount, risk and precedence constraints
```

Solve as a single ILP; report each programme's marginal contribution and the shared shadow price.

---

# 10. Constraint Catalogue

## 10.1 Hard constraints (infeasibility)

| ID | Constraint | Formal expression | Parameter | Owner | On breach |
|---|---|---|---|---|---|
| K-01 | Budget | Σ b_i x_i ≤ B | B = case-specific ($600k KBVS) | CFO | Reject plan |
| K-02 | Headcount | Σ h_i x_i ≤ H | H = 9 FTE | COO | Reject plan |
| K-03 | Risk appetite | Σ ρ_i x_i ≤ P | P = 12 risk-points | CRO | Reject plan |
| K-04 | Precedence | x_i ≤ x_j ∀(j,i)∈P | Graph | Board | Re-sequence |
| K-05 | Regulatory exclusion | x_i = 0 ∀ i ∈ Forbidden | EU AI Act list | CRO | Remove item |
| K-06 | AI-pair coverage | PC = 1.0 for any promoted automation | ASM-54 | COO | Block promotion |
| K-07 | Human oversight | autonomy ≤ ceiling(R) | AUT-03 | CRO | Downgrade autonomy |
| K-08 | Timeline | Σ duration ≤ T | T = 6 months | CTO | Re-scope |
| K-09 | Data residency | region(v) ∈ allowed(entity) | Policy | DPO | Block view |
| K-10 | Accessibility | contrast ≥ 4.5:1, keyboard nav = true | WCAG 2.2 AA | ETH | Block release |

## 10.2 Soft constraints (penalized)

| ID | Constraint | Formal expression | Penalty | Owner |
|---|---|---|---|---|
| S-01 | WIP limit | L = λW ≤ L_max | +0.05 per unit over | Board |
| S-02 | Cycle time | E[cycle] ≤ 60 days | +0.03 per day over | COO |
| S-03 | Coverage balance | each dimension ≥ 1 item | +0.10 per missing | Board |
| S-04 | View size | 5 ≤ |V_view| ≤ 9 | +0.02 per node over | UX |
| S-05 | Edge density | δ ≤ 0.30 | +0.04 per 0.05 over | UX |
| S-06 | Freshness | age(v) ≤ 24 h | +0.05 per hour over | SRE |
| S-07 | Latency | p95 render ≤ 500 ms | +0.05 per 100 ms | SRE |
| S-08 | Recall | Recall@10 ≥ 0.90 | +0.10 per 0.05 under | KB Owner |
| S-09 | Cluster balance | max cluster ≤ 2× median | +0.03 per breach | KB Owner |
| S-10 | Orphan nodes | deg(v) ≥ 1 ∀ v ∈ view | +0.05 per orphan | KB Owner |

Penalized objective:

```
maximize  Σ_i U_i x_i − Σ_k μ_k · max(0, g_k(x) − cap_k)
```

## 10.3 Constraint interaction rules

1. Hard constraints are never traded for score.
2. If `F = ∅`, relax **soft → hard** in reverse priority order, and log each relaxation with a named approver.
3. Any relaxation of K-05, K-06, K-07 or K-09 is **not permitted** — the plan is infeasible and must be re-scoped.
4. Shadow prices are reported for K-01…K-03 to show what the binding constraint costs.

---

# 11. Decision Algorithm

```
1  Frame decision (Canvas 1) → decision statement, owner, deadline
2  Enumerate A, including "do nothing"
3  Define C and elicit w (AHP); reject if CR ≥ 0.10
4  Score s_ij; normalize to u_ij
5  Compute U_i, and RU_i where uncertainty is material
6  Build F from K-01…K-10; if F = ∅ → relax soft, then approved hard
7  Solve ILP (n ≤ 50 → branch-and-bound exact); else satisficing
8  Run sensitivity: weight swing, minimax regret, scenario analysis
9  Select a*; record rationale, rejected alternatives, and swing thresholds
10 Commit: owner, budget, canary, rollback trigger, review date
11 Instrument KPIs; update p_π after canary
12 Close the loop: feed results to the next cycle
```

Complexity: the selection problem is NP-hard (0/1 knapsack with precedence). With `n ≤ 50` an exact ILP solve is practical; above that, use a greedy `U_i / b_i` heuristic with precedence repair.

---

# 12. Worked Decision — KBVS Architecture

## 12.1 Scores (1–10)

| Criterion | w | A1 Buy | A2 Build 3D | A3 Hybrid OSS | A4 Extend Wiki |
|---|---|---|---|---|---|
| Time-to-value (benefit) | .20 | 9 | 7 | 6 | 10 |
| Affordability (benefit; higher = cheaper) | .15 | 4 | 2 | 6 | 9 |
| Differentiation (benefit) | .15 | 4 | 9 | 7 | 2 |
| Risk (benefit = low risk) | .15 | 8 | 7 | 6 | 9 |
| Scalability (benefit) | .15 | 8 | 7 | 8 | 5 |
| UX quality (benefit) | .20 | 7 | 9 | 8 | 4 |

## 12.2 Normalized utilities

| Alternative | U | Cost | Feasible (B = $600k) |
|---|---|---|---|
| A1 Buy | **0.606** | $450k | Yes |
| A2 Build 3D | 0.550 | $650k | **No** |
| A3 Hybrid OSS | 0.503 | $560k | Yes |
| A4 Extend Wiki | 0.500 | $120k | Yes |

## 12.3 Result

- **Selected: A1** — highest utility of all four alternatives, and within budget.
- A2 is second (0.550) and exceeds the budget by $50k. Releasing the $50k would not change the choice.
- **Regret:** 0. The feasible choice is also the unconstrained best.
- **Shadow price:** 0 for budget. More budget does not raise the achievable utility.
- **Robustness:** with the other weights rescaled, A2 overtakes A1 only if the differentiation weight rises from 0.15 to ≈ 0.21, and A3 only above ≈ 0.31. The decision rests on merit, not on budget.

---

# 13. KPIs and Acceptance

## 13.1 AFIP

| KPI | Baseline | Target | Source |
|---|---|---|---|
| EA-TRL level | current | +1 | ASM-51 |
| Benefit realization | — | ≥ 1.5× cost | ASM-40 |
| Cycle time | 120 d | ≤ 60 d | IMP-16 |
| Gate pass rate | — | 60–80% | IMP-13 |
| Safety incidents | — | 0 severe | SAF-06 |
| Rework rate | — | ≤ 15% | IMP-15 |

## 13.2 KBVS

| KPI | Baseline | Target | Source |
|---|---|---|---|
| Time-to-answer | 12 min | ≤ 7 min | User study |
| Recall@10 | — | ≥ 0.90 | Gold set |
| p95 render | — | ≤ 500 ms | APM |
| Adoption | — | ≥ 60% MAU | Analytics |
| Orphan nodes | — | 0 | Graph audit |
| Accessibility | — | WCAG AA | Audit |

## 13.3 Acceptance gates

| Gate | Criterion |
|---|---|
| G1 Scope | Canvases signed; owner named |
| G2 Model | Weights elicited (CR < 0.1); constraints ratified |
| G3 Build | KPIs instrumented before launch |
| G4 Launch | Canary passes; rollback tested |
| G5 Realize | Benefit measured at 90 days |

---

# 14. Governance & RACI

| Activity | Board | Framework Owner | CoE | Risk | Business | Assessor |
|---|---|---|---|---|---|---|
| Scope approval | A | R | C | C | I | I |
| Weight elicitation | A | R | C | C | C | I |
| Constraint setting | A | C | I | R | C | I |
| Candidate build | I | A | R | C | I | I |
| Evaluation | I | A | R | C | I | C |
| Promotion | A | R | C | C | C | I |
| Benefit review | A | R | I | I | C | C |
| Meta-evaluation | I | C | I | I | I | R/A |

---

# 15. Assumptions, Dependencies, Risks

| Type | Item | Mitigation |
|---|---|---|
| Assumption | Evidence exists for ≥80% of criteria | Evidence-gap register; score 0 with flag |
| Assumption | Weights are stable within a cycle | Re-elicit only at cycle boundary |
| Assumption | Metadata quality supports graph edges | Quality gate before indexing |
| Dependency | Identity and ACLs available | Block views without ACL |
| Dependency | Trace/telemetry pipeline live | Fallback to sampled logs |
| Risk | Gaming the scoring | Independent assessor, sealed benchmarks |
| Risk | Graph becomes misleading | Provenance badges, freshness SLO, recall tests |
| Risk | Constraint relaxation without authority | Immutable decision log; K-05/06/07/09 non-relaxable |
| Risk | Analysis paralysis | Satisficing clause + deadline |

---

# 16. Deliverables

| # | Deliverable | Owner | Due |
|---|---|---|---|
| D1 | Signed Scope Canvas | Board | W1 |
| D2 | Signed Decision Canvas + weights | Board | W2 |
| D3 | Constraint catalogue ratified | CRO/CFO | W2 |
| D4 | Scored alternatives + sensitivity | CoE | W3 |
| D5 | Decision record (ASM-30) | Board | W3 |
| D6 | AFIP portfolio plan | Framework Owner | W4 |
| D7 | KBVS architecture + pilot | CTO | W6 |
| D8 | Instrumented KPIs | SRE | W6 |
| D9 | 90-day benefit review | CFO | W18 |

---

## Appendix — Notation Quick Reference

| Symbol | Meaning |
|---|---|
| `A`, `a_i` | alternatives |
| `C`, `c_j` | criteria |
| `w_j` | weight, Σ = 1 |
| `s_ij`, `u_ij` | raw, normalized score |
| `U_i`, `RU_i` | utility, risk-adjusted utility |
| `x_i` | selection variable |
| `F` | feasible set |
| `λ_B` | shadow price of budget |
| `p_π` | probability an improvement succeeds |
| `ΔQ` | capability change |
| `Q_t` | EA-TRL dimension vector |
| `G`, `V`, `E` | knowledge graph |
| `τ` | edge similarity threshold |
| `χ` | clutter index |
