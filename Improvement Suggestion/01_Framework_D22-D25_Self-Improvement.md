# Agentic AI Framework — Data Models D22–D25
## Dreaming, Simulation, Self-Improvement, Improvement Plan & Framework Assessment

| Field | Value |
|---|---|
| Document ID | FW-DM-002 |
| Version | 1.1 (corrected 2026-12-21; see `docs/IMPROVEMENT_IMPLEMENTATION.md`) |
| Status | Baselined |
| Extends | Data Model Catalog D1–D21 (242 entities; that catalogue is not part of this folder, so references to its IDs are unverified here) |
| Adds | 109 entities (351 total): 95 here and 14 (ASM-45…58) in EA-TRL-001 Part E |
| Authored by | Isolated subagent session, model `opencode/nemotron-3.5-super-vl-free` |
| Reviewed / corrected | Duplicate entities merged; domain-index counts reconciled against D1–D21 |

---

## D22. Dreaming & Offline Consolidation (DRM) — 16 entities

| ID | Data Model | Purpose | Core Fields | Key Relationships | Innovations / Notes |
|---|---|---|---|---|---|
| DRM-01 | Dream Cycle | Scheduled offline session that replays and recombines experience | `cycle_id`, `policy_id`, `start_ts`, `end_ts`, `stage_sequence`, `status`, `tenant_id` | N:1 Dream Policy; 1:N Replay Buffer | Generative replay; sleep-time compute; offline RL |
| DRM-02 | Dream Policy / Schedule | Governs when/how long dreaming runs | `policy_id`, `tenant_id`, `cadence_cron`, `max_cycles_per_day`, `budget_tokens`, `active_flag` | 1:N Dream Cycle | Compute budget governance; off-peak windows |
| DRM-03 | Replay Buffer | Ring buffer of experience sampled for replay | `buffer_id`, `agent_id`, `capacity`, `eviction_policy`, `current_size`, `retention_ttl` | N:1 Agent; 1:N Experience Episode | Prioritized experience replay |
| DRM-04 | Experience Episode | One observed interaction trace kept for replay | `episode_id`, `agent_id`, `session_id`, `trace_id`, `reward_signal`, `tenant_id` | N:1 Session; N:1 OBS-01 Trace | OTel-linked; raw offline training data |
| DRM-05 | Generative Replay Job | Synthesizes experience from sampled episodes | `job_id`, `cycle_id`, `generator_model_id`, `input_episode_ids`, `output_set_id`, `status` | N:1 Dream Cycle; N:1 Synthetic Experience Set | Synthetic data provenance; model diversity |
| DRM-06 | Counterfactual Rollout | Imagined what-if trajectory under alternate actions | `rollout_id`, `world_model_id`, `start_state`, `intervened_action`, `imagined_reward`, `horizon` | N:1 SIM-01 World Model; 1:N Imagined Trajectory | Counterfactual reasoning; offline planning |
| DRM-07 | Imagined Trajectory | One state-action-reward sequence from a rollout | `trajectory_id`, `rollout_id`, `step_index`, `state_snapshot`, `action`, `reward_estimate` | N:1 DRM-06 | Step-level synthetic experience |
| DRM-08 | Memory Consolidation Task | Distils replay into durable memory structures | `task_id`, `cycle_id`, `source_episodes`, `target_memory_ref`, `consolidation_type`, `status` | N:1 Dream Cycle; N:1 MEM-06 Consolidation Job | Cross-ref MEM; episodic→semantic promotion |
| DRM-09 | Dream Journal | Append-only log of dreams, insights, hypotheses | `journal_id`, `cycle_id`, `entry_text`, `salience_score`, `hypothesis_ids`, `created_at` | N:1 Dream Cycle; 1:N Hypothesis Record | Diversity log; model-collapse avoidance |
| DRM-10 | Hypothesis Record | Dream-born improvement idea awaiting evaluation | `hypothesis_id`, `cycle_id`, `journal_entry_id`, `hypothesis_text`, `target_capability`, `status` | N:1 Dream Cycle; N:1 IMP-01 | Offline ideation → candidate generation |
| DRM-11 | Salience / Novelty Score | Scored rarity of an experience or dream | `score_id`, `subject_id`, `subject_type`, `novelty_value`, `salience_value`, `baseline_distribution` | N:1 DRM-04 / DRM-07 | Novelty search; diversity guard |
| DRM-12 | Dream Safety Envelope | Bounds applied to generated content pre-write | `envelope_id`, `cycle_id`, `max_novelty_delta`, `blocked_topics`, `reviewer_model_id`, `approval_status` | N:1 Dream Cycle; N:1 MDL-03 Reviewer Model | Guarded synthetic data; fail-closed |
| DRM-13 | Synthetic Experience Set | Batch of experience from one replay job | `set_id`, `job_id`, `episode_count`, `provenance_ref`, `quality_score`, `storage_uri` | N:1 DRM-05; 1:N DRM-04 | Provenance-tagged synthetic corpus |
| DRM-14 | Dream Outcome Evaluation | Downstream effect of a dream cycle on live performance | `eval_id`, `cycle_id`, `baseline_metric`, `post_dream_metric`, `delta_pct`, `significance_flag` | N:1 Dream Cycle; 1:N IMP-12 | Offline-to-online impact; gating input |
| DRM-15 | Sleep-Stage Analog | NREM/REM-style phase controlling replay vs recombination | `stage_id`, `cycle_id`, `stage_type`, `duration_s`, `sampling_temperature`, `recombination_rate` | N:1 Dream Cycle | Sleep-stage staging of consolidation |
| DRM-16 | Forgetting / Pruning Decision | Records dropped experience and the reason | `decision_id`, `cycle_id`, `episode_ids_removed`, `pruning_rule`, `reason_code`, `freed_bytes` | N:1 Dream Cycle; N:1 DRM-03 | Bounded memory; GDPR-compatible forgetting |

---

## D23. Simulation & Self-Play (SIM) — 17 entities

| ID | Data Model | Purpose | Core Fields | Key Relationships | Innovations / Notes |
|---|---|---|---|---|---|
| SIM-01 | World Model | Learned dynamics model predicting next state/reward | `model_id`, `version`, `architecture`, `training_data_ref`, `state_dim`, `action_dim` | 1:N DRM-06; 1:N Simulation Environment | Learned dynamics; model-based planning |
| SIM-02 | Simulation Environment | Hosted sandbox running scenario instances | `env_id`, `template_id`, `sandbox_profile`, `max_duration_s`, `tool_whitelist`, `reset_policy` | N:1 RUN-02 Sandbox; 1:N Scenario Generator | Digital twin; tool-whitelisted sandbox |
| SIM-03 | Scenario Generator | Produces varied scenarios from curriculum + distribution | `generator_id`, `curriculum_id`, `task_distribution_id`, `variation_params`, `output_schema` | N:1 Curriculum; N:1 Task Distribution | Procedural scenario generation |
| SIM-04 | Curriculum | Ordered task sequence with difficulty schedule | `curriculum_id`, `difficulty_schedule`, `task_pool_ref`, `promotion_criteria`, `version` | 1:N Scenario Generator | Curriculum learning; capability progression |
| SIM-05 | Task Distribution | Probability distribution over simulated tasks | `distribution_id`, `sampler_type`, `task_weights`, `difficulty_range`, `seed` | N:1 SIM-03; 1:N Simulation Run | Open-ended task sampling |
| SIM-06 | Synthetic User / Persona | Simulated interlocutor with defined traits | `persona_id`, `trait_vector`, `behavior_policy`, `language_profile`, `source_dataset` | Extends TST-02; 1:N Self-Play Match | Persona simulation; scalable user testing |
| SIM-07 | Multi-Agent Tournament | Bracket/round-robin competition across a population | `tournament_id`, `population_id`, `format_type`, `match_count`, `winner_id`, `status` | N:1 Population; 1:N Self-Play Match | Population-based training |
| SIM-08 | Self-Play Match | One competitive game between two agents | `match_id`, `tournament_id`, `agent_a_id`, `agent_b_id`, `env_id`, `result`, `duration_s` | N:1 Tournament; N:1 AGT-02 | Zero-sum self-play |
| SIM-09 | Population | Evolving set of agent variants under selection | `population_id`, `genome_template`, `member_count`, `selection_pressure`, `novelty_pressure` | 1:N Agent Genome; 1:N Tournament | Open-ended evolution; elite pool |
| SIM-10 | Agent Genome / Policy Config | Serializable policy + hyperparameter configuration | `genome_id`, `population_id`, `policy_ref`, `hyperparameters`, `prompt_genome_ref`, `mutation_log` | N:1 Population; 1:N SIM-08 | Evolvable agent DNA |
| SIM-11 | Fitness Function | Scalar objective scoring agents in a context | `function_id`, `population_id`, `metric_expr`, `weight_vector`, `evaluator_model_id` | N:1 Population; 1:N IMP-12 | Multi-objective fitness |
| SIM-12 | Elo / TrueSkill Rating | Skill estimate updated after matches | `rating_id`, `agent_id`, `mu`, `sigma`, `games_played`, `ranking_position` | N:1 AGT-02; N:1 SIM-08 | Elo/TrueSkill; matchmaking |
| SIM-13 | Novelty Archive (MAP-Elites) | Archive of behaviourally diverse elites | `archive_id`, `feature_dimensions`, `cell_count`, `elite_count`, `selector_policy` | 1:N Population; N:1 SIM-11 | MAP-Elites; behavioural diversity |
| SIM-14 | Environment Fixture / Reset | Deterministic state snapshot + reset procedure | `fixture_id`, `env_id`, `state_snapshot`, `reset_script`, `hash_sha256`, `reuse_count` | N:1 SIM-02 | Reproducible sim baselines |
| SIM-15 | Sim-to-Real Transfer Record | Documents transfer of simulated gains to production | `record_id`, `sim_run_id`, `production_agent_id`, `transfer_delta`, `fidelity_score`, `gap_notes` | N:1 Simulation Run; N:1 AGT-02 | Sim-to-real gap validation |
| SIM-16 | Simulation Fidelity Score | Quantitative realism of sim vs production | `score_id`, `env_id`, `comparison_metric`, `fidelity_value`, `threshold_met`, `assessed_at` | N:1 SIM-02 | Fidelity benchmark; gate input |
| SIM-17 | Simulation Safety Boundary | Hard limits on sim content and agent actions | `boundary_id`, `env_id`, `max_steps`, `blocked_actions`, `content_filters`, `breach_log` | N:1 SIM-02 | Contained execution; breach telemetry |

---

## D24. Self-Improvement Loop & Candidate Engineering (IMP) — 18 entities

| ID | Data Model | Purpose | Core Fields | Key Relationships | Innovations / Notes |
|---|---|---|---|---|---|
| IMP-01 | Improvement Hypothesis | Proposed capability change tied to a gap | `hypothesis_id`, `gap_id`, `hypothesis_text`, `success_metric`, `owner_team`, `status` | N:1 Capability Gap; 1:N Candidate Variant | Hypothesis-driven improvement |
| IMP-02 | Capability Gap | Measured shortfall vs required capability | `gap_id`, `capability_name`, `current_value`, `target_value`, `evidence_ref`, `severity` | 1:N IMP-01; N:1 IMP-07 | Drift/regression trigger |
| IMP-03 | Candidate Variant | Engineered agent/prompt/config under test | `variant_id`, `hypothesis_id`, `base_version`, `diff_artifact`, `deployment_spec`, `status` | N:1 IMP-01; 1:N Candidate Scorecard | Atomic promotable unit |
| IMP-04 | Mutation / Crossover Operator | Recombination rule producing variants | `operator_id`, `operator_type`, `parameter_schema`, `applicability`, `success_rate`, `version` | 1:N IMP-03; N:1 SIM-09 | Evolutionary operators |
| IMP-05 | Prompt / Config Genome | Serializable prompt+config DNA of a variant | `genome_id`, `variant_id`, `prompt_template_ref`, `config_hash`, `seed_values` | N:1 IMP-03; N:1 SIM-10 | Prompt genome; heredity |
| IMP-06 | Search Run | Evolutionary/bandit search over operators | `run_id`, `strategy_type`, `operator_ids`, `budget_trials`, `best_variant_id`, `status` | 1:N IMP-03; N:1 ASM-01 | Bandit + evolutionary search |
| IMP-07 | Evaluation Battery | Fixed held-out suite run in isolation | `battery_id`, `name`, `sealed_flag`, `test_case_ids`, `evaluator_model_id`, `pass_threshold` | 1:N IMP-12; N:1 Judge Panel | Sealed evals; contamination-resistant |
| IMP-08 | Judge Panel | Judge models scoring variants — never the production model | `panel_id`, `judge_model_ids`, `voting_rule`, `agreement_threshold`, `recusal_policy` | 1:N IMP-07; 1:N IMP-12 | Different-model judging; LLM-as-judge |
| IMP-09 | Generator–Judge Separation Record | Proof that generator and judge use different models | `record_id`, `generator_model_id`, `judge_model_ids`, `isolation_control`, `attestation_ts`, `auditor` | 1:1 IMP-07; 1:1 IMP-08 | Enforced isolation; anti-self-preference |
| IMP-10 | Self-Preference Bias Check | Tests whether judges favour the generator's output | `check_id`, `battery_id`, `panel_id`, `bias_metric`, `threshold`, `result` | N:1 IMP-07; N:1 IMP-08 | Judge calibration; leakage control |
| IMP-11 | Reward-Hacking Detector | Flags proxy-objective exploitation | `detector_id`, `battery_id`, `hack_signal`, `severity`, `variant_ids`, `mitigation` | 1:N IMP-07; N:1 IMP-03 | Reward hacking; NIST AI RMF |
| IMP-12 | Candidate Scorecard | Aggregated scores, bias flags, risks per variant | `scorecard_id`, `variant_id`, `battery_id`, `overall_score`, `bias_flags`, `gate_decision` | N:1 IMP-03; 1:N IMP-13 | Multi-judge aggregation |
| IMP-13 | Promotion Gate | Promote / canary / reject decision | `gate_id`, `scorecard_id`, `policy_ref`, `approver`, `decision`, `conditions` | N:1 IMP-12; 1:N IMP-14 | Regression gates; OBS-12 |
| IMP-14 | Canary Rollout | Limited-production rollout with rollback armed | `rollout_id`, `variant_id`, `gate_id`, `traffic_pct`, `target_envs`, `start_ts` | N:1 IMP-13; 1:N IMP-15 | Gradual rollout; auto-abort |
| IMP-15 | Rollback Record | Incident log when a canary is reverted | `record_id`, `rollout_id`, `trigger_metric`, `rollback_ts`, `reverted_to`, `root_cause` | N:1 IMP-14 | Blast-radius containment |
| IMP-16 | Improvement Ledger | Immutable log of all loop decisions/outcomes | `ledger_id`, `entry_type`, `ref_id`, `decision`, `outcome`, `actor`, `entry_ts` | 1:N IMP-13; 1:N IMP-14 | Append-only; hash-chained |
| IMP-17 | Credit Assignment Record | Attributes gain to its dream/sim origin | `record_id`, `improvement_id`, `source_domain`, `source_entity`, `contribution_pct`, `method` | N:1 IMP-16 | Attribution across DRM/SIM |
| IMP-18 | Improvement Safety Case | Documented argument that a promotion is safe | `case_id`, `variant_id`, `risk_assessment`, `safety_envelope`, `approver`, `approved_at` | N:1 IMP-03; 1:N IMP-13 | ISO/IEC 42001 alignment |

---

## D25. Improvement Plan & Framework Assessment (ASM) — 58 entities (44 here, ASM-45…58 in EA-TRL-001 Part E)

Split into three pipelines sharing one prefix.

### 25A — PRISMA 2020 Evidence Pipeline (ASM-01…14)

| ID | Data Model | Purpose | Core Fields | Key Relationships | Innovations / Notes |
|---|---|---|---|---|---|
| ASM-01 | Search Strategy | Registered query + sources for evidence review | `strategy_id`, `protocol_id`, `query_terms`, `source_databases`, `date_range`, `inclusion_criteria` | N:1 Review Protocol; 1:N Search Execution | PRISMA 2020; reproducible search |
| ASM-02 | Search Execution | Recorded run of a strategy with raw results | `execution_id`, `strategy_id`, `executed_at`, `raw_result_count`, `search_log_uri` | N:1 ASM-01; 1:N Record Identification | PRISMA flow stage 1 |
| ASM-03 | Record Identification | One identified record | `record_id`, `execution_id`, `source`, `title`, `authors`, `year`, `doi` | N:1 ASM-02; 1:N Deduplication | Bibliographic intake |
| ASM-04 | Deduplication | Removes duplicate records by id/hash | `dedup_id`, `execution_id`, `input_count`, `output_count`, `method`, `duplicates_removed` | N:1 ASM-02; 1:N Screening Decision | PRISMA flow stage 2 |
| ASM-05 | Screening Decision | Title/abstract include-exclude | `decision_id`, `record_id`, `screener_id`, `decision`, `reason`, `screened_at` | N:1 ASM-03; 1:N Eligibility Assessment | Dual-screener option |
| ASM-06 | Eligibility Assessment | Full-text check against criteria | `assessment_id`, `record_id`, `assessor_id`, `eligible_flag`, `criteria_met` | N:1 ASM-05; 1:N Risk-of-Bias | PRISMA flow stage 4 |
| ASM-07 | Risk-of-Bias Assessment | Bias rating per included study | `assessment_id`, `record_id`, `bias_domain`, `risk_level`, `justification` | N:1 ASM-06; 1:N Data Extraction Item | RoB-2 style |
| ASM-08 | Data Extraction Item | One extracted evidence field | `extraction_id`, `assessment_id`, `field_name`, `field_value`, `extractor_id` | N:1 ASM-07; 1:N Evidence Table | Structured extraction |
| ASM-09 | Evidence Table | Aggregated items for one review question | `table_id`, `review_id`, `domain`, `extraction_ids`, `row_count` | N:1 ASM-14; 1:N Synthesis Result | Evidence synthesis input |
| ASM-10 | Synthesis Result | Pooled or narrative synthesis | `synthesis_id`, `review_id`, `method`, `result_summary`, `certainty_level` | N:1 ASM-09; 1:N ASM-14 | Meta-analysis or narrative |
| ASM-11 | PRISMA Flow Count | Counts at each flow stage | `flow_id`, `review_id`, `stage`, `count`, `recorded_at` | N:1 ASM-14 | Auditable flow diagram |
| ASM-12 | Review Protocol | Pre-registered methods and scope | `protocol_id`, `review_title`, `registration_uri`, `preregistered_at`, `methods_ref` | 1:N ASM-01; 1:N ASM-14 | PROSPERO-style preregistration |
| ASM-13 | Certainty / GRADE Rating | Certainty of evidence per outcome | `rating_id`, `synthesis_id`, `outcome`, `grade_level`, `downgrade_reasons` | N:1 ASM-10 | GRADE |
| ASM-14 | Review Report | Final systematic review output | `report_id`, `protocol_id`, `flow_count_id`, `synthesis_ids`, `conclusion`, `published_at` | N:1 ASM-12; N:1 ASM-11 | Feeds ASM-18 Gap Analysis |

### 25B — TOGAF 10 ADM Change Pipeline (ASM-15…30, 38…41)

| ID | Data Model | Purpose | Core Fields | Key Relationships | Innovations / Notes |
|---|---|---|---|---|---|
| ASM-15 | Architecture Vision | Goals and stakeholder concerns for a change | `vision_id`, `initiative_id`, `stakeholder_concerns`, `goals`, `business_case_ref`, `status` | 1:N ASM-16; 1:N ASM-18 | TOGAF Phase A |
| ASM-16 | Baseline Architecture | Current-state architecture of the framework | `baseline_id`, `framework_version`, `component_inventory`, `documented_at`, `status` | 1:N ASM-18; N:1 ASM-17 | TOGAF Phase B/C baseline |
| ASM-17 | Target Architecture | Desired future-state architecture | `target_id`, `baseline_id`, `vision_id`, `target_components`, `principles`, `target_date` | N:1 ASM-16; 1:N ASM-18 | TOGAF Phase B/C target |
| ASM-18 | Gap Analysis | Delta between baseline and target | `gap_id`, `baseline_id`, `target_id`, `gap_description`, `impact`, `priority` | N:1 ASM-16; N:1 ASM-17 | Consumes ASM-14 findings |
| ASM-19 | Architecture Requirements Spec | Requirements from gaps and vision | `req_spec_id`, `gap_ids`, `requirement_ids`, `stakeholder_refs`, `version`, `approved_at` | N:1 ASM-18; 1:N ASM-20 | TOGAF Phase B–D |
| ASM-20 | Architecture Roadmap | Sequenced work packages to target | `roadmap_id`, `target_id`, `work_package_ids`, `milestones`, `target_date` | N:1 ASM-17; 1:N Work Package | TOGAF Phase E/F |
| ASM-21 | Transition Architecture | Intermediate state between milestones | `transition_id`, `roadmap_id`, `from_state`, `to_state`, `transition_plan`, `effective_date` | N:1 ASM-20 | TOGAF Phase E |
| ASM-22 | Work Package | Executable unit of architecture change | `package_id`, `roadmap_id`, `owner_team`, `effort_estimate`, `start_date`, `due_date` | N:1 ASM-20; 1:N ASM-23 | TOGAF Phase F |
| ASM-23 | Architecture Contract | Signed agreement for a work package | `contract_id`, `package_id`, `signatory`, `terms`, `signed_at`, `status` | N:1 ASM-22 | TOGAF Phase G |
| ASM-24 | Compliance Review | Checks change against standards/governance | `review_id`, `package_id`, `standard_refs`, `compliant_flag`, `findings` | N:1 ASM-22; N:1 ASM-30 | TOGAF Phase G; EU AI Act |
| ASM-25 | Architecture Change Request | Formal request to change the framework | `request_id`, `requester`, `change_type`, `description`, `impact_assessment`, `status` | 1:N ASM-22; N:1 ASM-30 | TOGAF Requirements Mgmt |
| ASM-26 | Architecture Governance Log | Append-only governance decisions | `log_id`, `entry_type`, `ref_id`, `decision`, `actor`, `entry_ts` | 1:N ASM-30 | Audit-grade governance |
| ASM-27 | Capability Assessment | Scored maturity of framework capabilities | `assessment_id`, `cycle_id`, `capability_name`, `level`, `criteria_ids`, `evidence_ids` | N:1 ASM-31; 1:N ASM-32 | CMMI/TOGAF capability scoring |
| ASM-28 | Architecture Repository Entry | Versioned artifact in the repository | `entry_id`, `artifact_type`, `artifact_uri`, `version`, `phase`, `stored_at` | 1:N ASM-30 | TOGAF Repository; SLSA provenance |
| ASM-29 | Requirements Impact Assessment | Effect of a change on requirements | `assessment_id`, `change_request_id`, `requirement_ids`, `impact_level`, `effort_impact` | N:1 ASM-25 | TOGAF requirements impact |
| ASM-30 | Architecture Board Decision | Board ruling on a change request | `decision_id`, `request_id`, `board_id`, `decision`, `rationale`, `decided_at` | N:1 ASM-25; 1:N ASM-26 | TOGAF Phase H |
| ASM-38 | Improvement Initiative | Funded programme of framework improvements | `initiative_id`, `action_ids`, `business_case_ref`, `sponsor`, `start_date`, `status` | N:1 ASM-37; 1:N ASM-39 | Portfolio-level planning |
| ASM-39 | Business Case | Cost-benefit justification | `case_id`, `initiative_id`, `cost_estimate`, `benefit_estimate`, `roi`, `approver` | N:1 ASM-38; 1:N ASM-40 | Investment gate |
| ASM-40 | Benefit Realization Record | Measured benefit after completion | `record_id`, `initiative_id`, `kpi_ids`, `baseline`, `realized_value`, `verified_by` | N:1 ASM-38; 1:N ASM-41 | Value verification |
| ASM-41 | KPI Definition | Metric with target and data source | `kpi_id`, `name`, `formula`, `target_value`, `data_source`, `review_cycle` | 1:N ASM-40 | Metric contract |

### 25C — Framework Assessment & Meta-Evaluation (ASM-31…37, 42…44)

| ID | Data Model | Purpose | Core Fields | Key Relationships | Innovations / Notes |
|---|---|---|---|---|---|
| ASM-31 | Framework Assessment Cycle | Recurring meta-assessment of the framework itself | `cycle_id`, `cadence`, `scope`, `start_date`, `end_date`, `status`, `owner_team` | 1:N ASM-27; 1:N ASM-36 | Self-assessment cadence |
| ASM-32 | Maturity Model Definition | Reference levels used to score capabilities | `level_id`, `model_type`, `level_value`, `descriptor`, `criteria`, `version` | 1:N ASM-27 | CMMI/TOGAF level descriptors |
| ASM-33 | Assessment Criterion | Weighted criterion used to score capabilities | `criterion_id`, `domain`, `criterion_text`, `weight`, `rubric_ref`, `version` | 1:N ASM-27; 1:N ASM-35 | Weighted rubric |
| ASM-34 | Evidence Item | Artifact supporting a criterion or finding | `item_id`, `criterion_id`, `artifact_uri`, `hash_sha256`, `collector`, `access_policy` | N:1 ASM-33; 1:N ASM-36 | Hash-integrity; OTel-linked |
| ASM-35 | Scorecard | Aggregated results for one cycle | `scorecard_id`, `cycle_id`, `overall_score`, `criterion_scores`, `published_at` | N:1 ASM-31; 1:N ASM-36 | Assessment roll-up |
| ASM-36 | Finding | Identified gap or risk from assessment | `finding_id`, `scorecard_id`, `severity`, `description`, `evidence_ids`, `status` | N:1 ASM-35; 1:N ASM-37 | Feeds ASM-18 / IMP-01 |
| ASM-37 | Corrective Action | Remediation task for one finding | `action_id`, `finding_id`, `owner_team`, `due_date`, `status`, `verification_ref` | N:1 ASM-36; 1:N ASM-38 | Closure with verification |
| ASM-42 | Meta-Evaluation Record | Assessment of the assessment process | `record_id`, `cycle_id`, `assessor_id`, `independence_flag`, `quality_score`, `findings` | N:1 ASM-31 | "Assess the assessor" |
| ASM-43 | Assessment Independence Control | Enforces assessor separation from assessed | `control_id`, `cycle_id`, `assessor_team`, `audited_team`, `separation_method`, `evidence_ref` | N:1 ASM-31 | Separation of duties |
| ASM-44 | Benchmark Registry Entry | Registered benchmark usable in assessments | `entry_id`, `benchmark_name`, `version`, `suite_ref`, `seal_status`, `owner_team` | 1:N ASM-27 | Sealed, versioned benchmarks |

---

## Integration

### Amended Domain Index

| Domain | Prefix | Entities | Tier | Purpose |
|---|---|---|---|---|
| D1 Identity, Tenancy & Access | IDN | 14 | P0 | Identity, tenancy, access control |
| D2 Agent Definition & Registry | AGT | 12 | P0 | Agent specs, versions, registry |
| D3 Model, Provider & Inference | MDL | 13 | P0 | Models, endpoints, inference |
| D4 Prompt, Context & Instruction | PRM | 10 | P0 | Prompts, context assembly |
| D5 Memory & Knowledge | MEM | 16 | P0 | Memory tiers, retrieval, knowledge |
| D6 Tools, Functions & MCP | TOL | 16 | P0 | Tools, MCP, invocations |
| D7 Skills, Plugins & Extensions | SKL | 8 | P1 | Skills, plugins, extensions |
| D8 Orchestration & Planning | ORC | 17 | P0 | Workflows, plans, delegation |
| D9 Session & Conversation | SES | 12 | P0 | Sessions, turns, messages |
| D10 Runtime & Sandbox | RUN | 12 | P0 | Runtime, isolation, execution |
| D11 State, Checkpoint & Durability | STA | 9 | P0 | State, checkpoints, resume |
| D12 Events & Streaming | EVT | 10 | P0 | Events, streams, signals |
| D13 Observability & Evaluation | OBS | 14 | P0 | Traces, evals, gates |
| D14 Guardrails & Safety | SAF | 11 | P0 | Rails, policy, incidents |
| D15 Human-in-the-Loop | HIT | 8 | P1 | Approvals, escalation |
| D16 Cost, Quota & Commercial | COM | 10 | P1 | Cost, budgets, payments |
| D17 Artifacts & Content | ART | 9 | P0 | Outputs, provenance |
| D18 Governance, Lineage & Compliance | GOV | 14 | P1 | Lineage, compliance, audit |
| D19 Interop & Federation | INT | 8 | P1 | Protocols, federation |
| D20 Supply Chain & Marketplace | SCM | 8 | P2 | Packages, trust, marketplace |
| D21 Testing & Learning | TST | 11 | P1 | Tests, sims, fine-tuning |
| D22 Dreaming & Offline Consolidation | DRM | 16 | P2 | Replay, generative dreaming, sleep-time consolidation |
| D23 Simulation & Self-Play | SIM | 17 | P2 | World models, tournaments, population evolution |
| D24 Self-Improvement Loop | IMP | 18 | P1 | Isolated candidate engineering and promotion gating |
| D25 Improvement Plan & Framework Assessment | ASM | 58 | P1 | PRISMA evidence + TOGAF ADM + framework maturity |

**Total: 351 entities** (242 original + 109 new).

### Attachment Points to Existing Domains

| New domain | Hooks into | Contract |
|---|---|---|
| DRM | MEM-06 Consolidation, OBS-01 Trace, ART-04 Provenance | Dreams read traces, write only through consolidation |
| SIM | RUN-02 Sandbox, TST-02 Personas, AGT-02 Versions | All simulation runs inside an ephemeral sandbox |
| IMP | OBS-07/12 Eval+Gate, STA-06 Idempotency, HIT-01 Approval | Promotion reuses the existing gate + approval path |
| ASM | GOV-09/10/11 Attestation/Controls/Risk, COM-03 Budget | Assessment evidence is governed data, not free text |

### Cross-Domain Wiring

| From | To | Flow |
|---|---|---|
| DRM-01 Dream Cycle | DRM-03 Replay Buffer | Cycle deposits/samples experience |
| DRM-05 Generative Replay | DRM-13 Synthetic Experience Set | Job emits provenance-tagged batch |
| DRM-10 Hypothesis Record | IMP-01 Improvement Hypothesis | Dream ideas enter the loop |
| IMP-01 Hypothesis | ASM-14 Review Report | PRISMA review gathers evidence |
| ASM-14 Review Report | ASM-18 Gap Analysis | Findings frame architecture gaps |
| ASM-18 Gap | ASM-25 Change Request | Gap becomes formal change |
| ASM-25 Change Request | ASM-22 Work Package | Approved change is planned |
| ASM-22 Work Package | IMP-03 Candidate Variant | Work engineers a candidate |
| IMP-03 Variant | IMP-07 Evaluation Battery | Sealed held-out eval |
| IMP-07 Battery | IMP-08 Judge Panel | Independent judge models |
| IMP-08 Panel | IMP-10 Bias Check / IMP-09 Separation | Verify no self-preference |
| IMP-12 Scorecard | IMP-13 Promotion Gate | Promote / canary / reject |
| IMP-13 Gate | IMP-14 Canary → IMP-15 Rollback | Gradual rollout or revert |
| SIM-01 World Model | DRM-06 Counterfactual Rollout | Model powers imagination |
| SIM-08 Self-Play Match | SIM-12 Elo/TrueSkill | Match updates skill |
| SIM-15 Sim-to-Real | IMP-16 Improvement Ledger | Sim gains logged |
| ASM-36 Finding | ASM-37 Corrective Action | Finding spawns remediation |
| ASM-40 Benefit Realization | ASM-41 KPI Definition | Benefit measured vs KPI |

### The Self-Improvement Operating Loop

1. **Observe** — ASM-34 Evidence Item · ASM-36 Finding
2. **Assess** — ASM-31 Assessment Cycle · ASM-35 Scorecard
3. **Hypothesize** — DRM-10 Hypothesis Record · IMP-01 Improvement Hypothesis
4. **Review evidence (PRISMA)** — ASM-02 → ASM-09 → ASM-14
5. **Architect change (TOGAF ADM)** — ASM-17 Target · ASM-25 Change Request · ASM-22 Work Package
6. **Dream/Simulate in isolation, different model** — DRM-01 Dream Cycle · SIM-01 World Model · IMP-09 Separation Record
7. **Evaluate** — IMP-07 Battery · IMP-08 Judge Panel
8. **Gate** — IMP-13 Promotion Gate · ASM-24 Compliance Review
9. **Canary** — IMP-14 Canary Rollout
10. **Promote / roll back** — IMP-13 · IMP-15 Rollback Record
11. **Realize benefit** — ASM-40 Benefit Realization · ASM-41 KPI
12. **Feed back** — IMP-16 Improvement Ledger → step 1

The isolation requirement is modelled explicitly, not just operationally: `IMP-09 Generator–Judge Separation Record` forces the generator model and the judge model to differ, `IMP-10` tests for self-preference bias, and `ASM-43 Assessment Independence Control` keeps the assessor separate from the assessed team.

### Standards & Method Alignment

| Concern | Standard / Method | Models |
|---|---|---|
| Systematic evidence review | PRISMA 2020 | ASM-01…ASM-14 |
| Enterprise architecture change | TOGAF 10 ADM | ASM-15…ASM-30 |
| AI management system | ISO/IEC 42001 | IMP-18, ASM-42, DRM-12 |
| AI risk management | NIST AI RMF | IMP-11, SIM-17, ASM-24 |
| High-risk AI conformity | EU AI Act | ASM-24, ASM-25, IMP-18 |
| GenAI observability | OTel GenAI conventions | ASM-34, DRM-04, IMP-07 |
| Tool/agent interop | MCP | SIM-02 allowlist, D6, DRM-03 |
| Supply-chain integrity | SLSA / in-toto | ASM-28, IMP-14 artifacts |
| Generator–judge isolation | Internal control (different model) | IMP-08, IMP-09, IMP-10 |

### Build Order Addendum

| Domain | Tier | Phase | Rationale |
|---|---|---|---|
| D24 IMP | P1 | Phase 1 | Without isolated eval + judge separation + gating, no self-improvement is safe |
| D25 ASM | P1 | Phase 1 | PRISMA/TOGAF governance plans the loop and consumes D24 output |
| D22 DRM | P2 | Phase 2 | Compute-heavy; only useful once candidates can be gated |
| D23 SIM | P2 | Phase 2 | Amplifies candidate generation after the gate exists |

**Build rule:** P1 lands first; P2 ships only when D24/D25 can consume and gate its candidates.
