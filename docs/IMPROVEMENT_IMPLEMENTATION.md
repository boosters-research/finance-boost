# Improvement Plan — Implementation Record

| Field | Value |
|---|---|
| Implements | `Improvement Suggestion/` 00–05 (FW-DM-002, EA-TRL-001, EA-TRL-INT-001, EA-TRL-002, SCOPE-AFIP-KBVS-001) |
| Framework release | 0.2.0 |
| Date | 15 December 2026 |
| Status | Implemented as framework artifacts and tested. The two policies and the finance overlay were approved by Salil Mishra on 20 December 2026; one overlay point awaits confirmation (`config/policy_settings.json`). |

## 1. How the plan was read

The Improvement Plan is a document set for measuring and improving an agentic AI framework. Its own implementation instructions are:

- **Build Order Addendum** (doc 01): Phase 1 = D24 Self-Improvement Loop (IMP) + D25 Improvement Plan & Assessment (ASM); Phase 2 = D22 Dreaming (DRM) + D23 Simulation (SIM), shipped only when Phase 1 can consume and gate their candidates.
- **Assessment Workflow** (doc 02 Part F): scope → evidence pull → score → compute → gate review → certify → feed the loop → re-assess.
- **Interaction model and intake form** (docs 03, 04): T0–T3 touchpoints, one form per role.
- **Decision algorithm and deliverables** (doc 05 §11, §16): canvases, weights, constraints, scored alternatives, decision record.

This framework is a scaffold of documents, policies, contracts and scripts, so "running the implementation" here means turning those instructions into **executable, tested framework artifacts** applied to this finance agent estate. Phase 1 is implemented; Phase 2 is deliberately disabled by policy, as the plan requires. Organisational deliverables (signatures, ratified constraints, a real assessment cycle) need named people and are listed in section 4.

## 2. What was built

| Plan element | Implemented as | Verified by |
|---|---|---|
| ASM-45/46 instrument: 114 audit items, 12 weighted dimensions, rubric, bands | `maturity/instrument/ea_trl_v1.json`, generated from doc 02 with source SHA-256 by `scripts/build_maturity_instrument.py` | `--check` mode; tests assert 114 items, per-dimension counts, weights sum to 1 |
| ASM-52 gate/cap rules as data | `cap_rules` in the instrument JSON | Test: every cap points at a G item |
| EA-TRL-002 intake form: 122 fields, capture matrix | `maturity/intake/intake_form_v1.json` (generated) | Tests: 122 fields, 114/114 captured, every reference resolves, ≤ 18 fields per role |
| Part D scoring (D1–D6) and ASM-50/51 | `scripts/ea_trl_scoring.py` (deterministic, stdlib only) | 18 tests in `tests/test_ea_trl_scoring.py` incl. worked-example pattern, caps, NA renormalisation, band edges, pair coverage |
| AI-pair covenant ASM-54/55/56/57/58 | `contracts/ai_pair_covenant.schema.json`, `pair_task_ledger_entry.schema.json`, registers `ai-pair-covenant-register.csv`, `pair-task-ledger.csv`, `oversight-sampling-plan.csv` | Contract tests |
| A0–A5 autonomy for **finance** | `maturity/policy/ai_pair_finance_overlay.json` + `policies/ai_pair.yaml`: effective autonomy = stricter of risk ceiling and finance maximum (execute ≤ A1, prepare ≤ A2, analyse/observe ≤ A3, A5 prohibited) | Test: YAML and JSON agree; execute above A1 is a violation |
| G-01 automation task inventory | `maturity/seed/finance_agent_task_inventory.csv`: one covenant row for every agent A01–A46 plus the two execute-class tasks (payment release, statutory filing) | Test: all within ceiling and finance policy; owners left blank on purpose |
| ASM-47/48 responses and evidence | `contracts/audit_response.schema.json` | Contract tests |
| ASM-36/37 findings | `contracts/maturity_finding.schema.json`, `templates/registers/maturity-finding-register.csv` | Engine emits findings for caps, orphans and above-ceiling autonomy |
| D24 IMP loop + ASM-25 change pipeline | `contracts/improvement_change.schema.json` (hypothesis → change request → candidate → separation → evaluation → gate → canary → benefit), `policies/improvement_loop.yaml`, `templates/registers/improvement-change-register.csv` | Test: separation fields required; Phase 2 disabled; self-approval prohibited |
| IMP-09 generator–judge separation, ASM-43 assessor independence | `policies/segregation_of_duties.yaml` additions | Test |
| Doc 05 decision model (§9–§11) | `scripts/decision_model.py`: normalisation with explicit direction, utility, AHP with CR, constrained portfolio (exact/greedy), satisficing, regret, swing, shadow price | 8 tests incl. exact reproduction of the documented KBVS utilities |
| Doc 05 canvases (index item 06, missing) | `Improvement Suggestion/06_Canvases.html`: three editable canvases and a live utility model that exports JSON for the decision script | Test: self-contained, all canvases present |
| Assessment workflow (doc 02 Part F, doc 03) | `processes/SOP_EA_TRL_ASSESSMENT.md` (WF41), agent A45, skills `ea-trl-maturity-assessment`, `ai-pair-covenant-review` | Catalogue and link tests |
| Improvement loop (doc 01 operating loop, doc 05) | `processes/SOP_FRAMEWORK_IMPROVEMENT.md` (WF42), agent A46, skill `framework-improvement-cycle` | Catalogue and link tests |
| Customer delivery | `customers/IMPLEMENTATION_WORKSPACE_TEMPLATE/09_ai_maturity/`; EA-TRL hooked into Discovery Gate 6 | — |

### 2.1 What the engine says about this framework today
Running the engine on the seed inventory with a synthetic all-strong response set (`tests/fixtures/ea_trl_synthetic_responses.json`, not an assessment of anyone):

```
Composite 74.7 (EA-TRL 7 band) → final EA-TRL 2 (Exploring), bound by cap
pair_coverage=0.0, 50 findings
```

That is the intended behaviour: until each task has a **named person** as pair-owner, pair coverage is 0% and the plan caps readiness at EA-TRL 2, however good everything else is. Naming owners for all 48 tasks lifts that cap (tested).

## 3. Review findings on the Improvement Plan

The plan was checked by computing it, not only reading it. Salil Mishra approved correcting the plan on 20 December 2026, and documents 00, 01, 02, 04 and 05 were corrected on 21 December. The table describes the original text.

| ID | Where | Finding | How it is handled |
|---|---|---|---|
| RF-01 | Doc 01 header and domain index | D25 is listed with 44 entities and the catalogue total as 337, but doc 02 Part E adds ASM-45…58. D25 therefore has 58 entities and the total is 351. | Contracts cite ASM IDs directly; no count is relied on |
| RF-02 | Doc 04 §19 | The capture matrix states 78 evidence and 36 question items; the rows give **87 evidence and 27 question**. Coverage 114/114 is correct. | Counts come from the generated JSON |
| RF-03 | Doc 02 D8 | Worked-example composite is printed as 62.4; the stated dimension scores and weights give **62.9**. The band (6) is unchanged. | Test pins 62.9 |
| RF-04 | Doc 02 D8 | Final result is named "Level 5 (Assured)", but Part A names level 5 **Operating** and level 6 Assured. | Engine uses Part A names |
| RF-05 | Doc 05 §12 | The cost criterion is scored as affordability (cheapest option A4 scores 9, most expensive A2 scores 2) and then normalised as a cost criterion, which inverts it twice and gives the most expensive option full cost credit. Recomputed with the correct direction: **A1 0.606, A2 0.550, A3 0.503, A4 0.500**. A1 is still selected, but on merit; the budget is not binding and the conclusion "purely a budget question" does not hold. | `decision_model.py` requires an explicit direction per criterion; example file uses the corrected direction; a test still reproduces the documented 0.670/0.700/0.481/0.350 under the documented convention |
| RF-06 | Doc 05 §12.3 | "A1 beats A3 unless differentiation weight rises to ≈ 0.59": computed swing is **≈ 0.41** under the document's own convention. The A2-vs-A1 swing of ≈ 0.11 is confirmed. | `swing_threshold()` reports it |
| RF-07 | Doc 05 §12.3 | "$100k buys ≈ 0.06 utility": for a single choice the gain is a step, **0.03** for any increase of at least $50k. | `shadow_price()` re-solves rather than extrapolating |
| RF-08 | Doc 02 D6 vs Part F | D6 says an automation above its autonomy ceiling caps the enterprise at level 4; Part F says it invalidates the cycle. | Engine applies the cap of 4 and raises a High finding; the readiness score contract allows status `INVALIDATED` for the committee to apply. **Decided 20 December 2026:** the cap stays unless a human requests reassessment, which the CFO or the CFO's agent decides and logs. Built in 0.3.0 (`templates/registers/reassessment-log.csv`). |
| RF-09 | Doc 02 D6 | Ceiling bands overlap at 1.5, 2.5, 3.2 and 3.7. | A score on an edge takes the stricter level (tested) |
| RF-10 | Doc 00 index | `06_Canvases.html` is listed but was not in the folder. | Created |
| RF-11 | All docs vs framework | "L" is used for both EA-TRL levels (1–10) and framework autonomy (L0–L4); the plan's A0–A5 scale has no mapping to finance controls. | Finance overlay adds the mapping; docs write "EA-TRL n" |
| RF-12 | Doc 01 | Extends a D1–D21 catalogue (242 entities) that is not in this folder, and was authored by an isolated subagent session. Cross-references such as MEM-06, OBS-12 and HIT-01 cannot be checked here. | Contracts do not depend on D1–D21 IDs |

## 4. What still needs people

The plan's own deliverables (doc 05 §16) are decisions and signatures. The tooling is ready; these actions are not something an agent can do for you:

1. **Confirm one overlay point:** drafts may run at A2 and monitoring or analysis at A3. The policies themselves are approved; advanced users change their values with `scripts/policy_settings.py`.
2. **Name one person for each of the 30 owner roles** in `maturity/seed/pair_owner_directory.csv` (name plus employee ID, email or mobile; keep the filled copy in `customer-data/`), which covers all 48 tasks, and confirm the proposed risk factors (COO / process owners). This alone moves the cap from EA-TRL 2.
3. **Sign off four contract fixes** found by the simulation (`simulation/REPORT.md`).
4. **First WF41 cycle:** not needed now. A company simulation of 100 test cases runs instead (`simulation/REPORT.md`).
5. **CFO signs the canvases** (G1) and the CFO approves the weights; ratify constraints and weights (G2) for the first improvement portfolio.

## 5. How to run it

```powershell
py scripts/build_maturity_instrument.py --check
```
```powershell
py scripts/ea_trl_scoring.py tests/fixtures/ea_trl_synthetic_responses.json --tasks maturity/seed/finance_agent_task_inventory.csv --summary
```
```powershell
py scripts/decision_model.py maturity/examples/kbvs_architecture_decision.json
```
```powershell
py tests/run_tests.py
```

Open `Improvement Suggestion/06_Canvases.html` in a browser for the canvases.
