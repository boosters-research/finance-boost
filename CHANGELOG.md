# Changelog

## 1.0.1 — Fix the standalone fb executable (21 December 2026)
Release notes approved by Salil Mishra, as Group CFO, on 21 December 2026, after the fixed Windows executable passed 47 checks on a machine without Python.

- Fixed: in the 1.0.0 executables, `fb test` failed because seven standard Python modules were not bundled (`platform`, `subprocess`, `traceback`, `zipfile`, `decimal`, `importlib`, `ast`). `fb` now imports them, and `tests/test_fb_bundle.py` fails if a script or test uses a module the executable lacks.
- Fixed: `fb ea-trl-score --summary` failed on a Windows console because its summary line used an arrow character. The line now uses `->`, and `fb` prints a `?` instead of stopping on any character a console cannot show.
- The release workflow now runs every main `fb` tool on each built executable, including `fb test` and `fb simulate`, before publishing.
- 1.0.0 is marked as a pre-release on GitHub with a warning; its tag is unchanged.

### Impact
- **Executable users:** replace `fb` 1.0.0 with 1.0.1. Nothing else changes.
- **Framework folders:** no change to registers, contracts, policies, agents or documents. Clients on 1.0.0 do not need to migrate data.
- **Tests:** 80 to 81. The simulation still has 100 cases.

## 1.0.0 — Tool allowlists, core finance contracts, full validation and UX part 1 (21 December 2026)
This is 1.0.0 because the payment contract change can break existing data, and the release process makes any such change a MAJOR version. It is the first published release. The framework is still a reference framework and is not certified for production use; see the README. Release notes approved by Salil Mishra, as Group CFO, on 21 December 2026.

- **G1:** every agent now lists the tools it may use and its highest permission on each (`agents/agent_registry.json` and each agent file). P3 is allowed only on BANK and TAX for the two switched-off execution tasks. A test keeps each allowlist within the agent's action class and the tool's mode.
- **G6:** new contracts for journals, invoices, bank transactions, customers and vendors, with exact decimal amounts and approval gates. The checker now tests that journals balance in each currency and that invoice totals add up. Every contract has a valid example in `contracts/examples/`.
- **G7:** wrote UX handoff pack part 1 (`Finance Boost 1.txt`), which was missing: principles, roles and views, navigation, context bar, search, notifications, eight cross-module journeys, global screens UX-16 to UX-28 and an index of all screens. Approved by Salil Mishra on 21 December 2026.
- Made screen numbers unique across the pack, as approved: part 4's screens are now UX-C36 to UX-C46C, and part 2's register screens are now UX-15D to UX-15G. Parts 3 and 5 both keep UX-47, as decided.
- **Breaking, approved by Salil Mishra on 21 December 2026:** `payment` moves to 3.0.0. `amount` is now exact positive decimal text, like the new finance records. See `contracts/README.md`.
- **G5:** dev tools (PyYAML, jsonschema, pytest) install into `.venv`. `scripts/validate_config.py` now checks configs against `config/schema/` and cross-checks entities, financial years and policy files. `scripts/validate_record.py` uses jsonschema, including date formats, when it is installed.

### Impact
- **Payment records (breaking):** `amount` must be decimal text, such as `"11800.00"`, and `currency` three capital letters. A payment stored with a numeric amount is now rejected. Convert each amount to text with its exact decimals, never through a floating-point number. See `contracts/README.md`.
- **New contracts:** journals, invoices, bank transactions, customers and vendors (1.0.0). Nothing existing changes, but records exchanged with these systems can now be checked with `fb validate-record`.
- **Agent permissions:** each agent now has a tool allowlist. A deployment that gave agents wider tool access must narrow it to the list in `agents/agent_registry.json`.
- **Configuration files:** `fb validate-config` now checks structure, real financial-year dates, entity countries and policy file paths. Run it on each client's `config/` copies; older files may now show errors they always had.
- **UX handoff pack:** part 1 is new. Part 4's screens are renamed UX-C36 to UX-C46C, and part 2's register screens UX-15D to UX-15G. Update any design file or ticket that uses the old numbers. UX-47 is used by both part 3 and part 5.
- **Registers, policies, autonomy limits and the simulation's 100 cases:** unchanged. Tests go from 67 to 80.
- **Dev tools:** optional. Install `scripts/requirements-dev.txt` into `.venv` for full YAML and schema checks.
- **Local copies:** update every working copy, including the copy on the release owner's PC, to the release tag.

## 0.6.0 — Registers kept by the framework, and the first binary release (21 December 2026)
- Added `templates/registers/registers.json`, at Salil Mishra's request. It describes all 20 registers: owner, agent, key, the business fields that must not repeat, required fields, types and allowed values (taken from the contracts where one exists).
- Added `scripts/register.py`: `init` copies every register into a client workspace, `check` validates them, `append` adds a row and refuses an invalid one or a duplicate, and `correct` replaces a row and records the old one in the new register change log. Append-only registers (approvals, evidence, ledger, reassessments, policy changes) cannot be corrected. The pair task ledger's hash chain is now built and verified.
- Duplicates are compared after trimming spaces and ignoring case.
- Agents now write to registers only through `register.py` (AGENTS.md rule 11).
- This is phase 1 of the register plan. Operating registers, India statutory registers and country packs follow.
- `config/policy_change_log.csv` is now written through `register.py`, so a policy change that would log a duplicate or an empty reason is refused before any policy file changes.
- Each agent that keeps a register names it in its spec; a test keeps this true.
- First release with binaries, approved by Salil Mishra on 21 December 2026: `fb`, one command for every tool, built as standalone executables for Windows, Linux and macOS; framework zip and tar.gz; `SHA256SUMS`. Built by `scripts/build_release.py` and `.github/workflows/release.yml` on each `v*` tag. The version is in `VERSION`.
- Added `docs/RELEASE_PROCESS.md`: version rules, roles, how a release is built, a 9-part release checklist and what to do if a release is wrong.
- The simulation report is now written with the same line endings on every OS, so a run on Windows and on Linux gives identical files.
- Updated README, user guide, framework guide, deployment plan, data retention, repository map, decisions (ADR-032, ADR-033), customer workspace and test strategy.

### Impact
- **Agents and scripts:** anything that wrote a register directly must now call `register.py append` or `correct`. In the framework, `policy_settings.py` was the only such writer, and it has been changed.
- **Existing client registers:** run `fb register check <name> <file>` on each one. Expect it to flag existing duplicates, empty required fields, dates not in `YYYY-MM-DD` form and values outside the allowed lists. Fix these with `correct` before the next close. Headers have not changed.
- **Existing pair task ledgers:** a ledger written before 0.6.0 has no hash chain and fails the check. Start a new ledger file for the period after upgrading and keep the old one read-only as evidence.
- **Append-only registers** (approvals, evidence, ledger, reassessments, policy changes, register changes) can no longer be corrected; add a new row instead.
- **Contracts, policies, agents' autonomy and the simulation's 100 cases:** unchanged. Tests go from 58 to 67.
- **Local copies:** any working copy made before this release, including the copy on the release owner's PC, must be updated to `v0.6.0`.

## 0.5.0 — One set of agent numbers (21 December 2026)
- Corrected the agent numbers in the master specification (now version 1.1), `Finance Boost.txt`, `Finance Boost 3.txt`, `Finance Boost 5.txt` and the Word document, at Salil Mishra's request. They now match the framework. Old numbers are listed in `docs/AGENT_NUMBER_MAP.md`.
- Added the seven agents that only the specification had: A47 Expense Forecast, A48 Workforce Forecast, A49 Accruals and Prepayments, A50 Revenue Recognition, A51 Valuation, A52 Fraud and Anomaly, A53 Internal Controls. There are now 53 agents and 55 tasks. Their risk factors are proposals.
- Draft size variants now have 22 agents (MSME), 46 (mid-market) and 53 (enterprise).
- Fixed doubled backticks in the input and output lists of 10 skill files, introduced in 0.4.0.

## 0.4.0 — Stricter contracts and deeper documentation (21 December 2026)
- **Breaking, approved by Salil Mishra on 20 December 2026:** `payment`, `obligation` and `improvement_change` contracts move to 2.0.0 (see `contracts/README.md`). This closes the last four simulation failures; all 100 cases pass.
- Added `scripts/validate_record.py`, which checks a record against a contract, including the rule that a model cannot judge its own change.
- Rewrote the 44 finance agents, 12 orchestrators and 10 finance skills with specific content, and fixed the skill headers.
- Expanded the workflow catalogue, incident and recovery runbooks and 8 integration guides.
- Added `docs/USER_GUIDE.md`, `processes/OPERATING_RUNBOOKS.md` and `docs/DOCUMENTATION_REVIEW.md`.

## 0.3.1 — Task owners at onboarding (21 December 2026)
- Salil Mishra confirmed A2 for drafts and A3 for monitoring and analysis.
- Task owners are now collected at client onboarding (Gate 1): `scripts/onboard_owners.py` creates and checks a form sized to the company. One person can own a whole sub-department (`config/variants/sub_departments.json`). Replaces the 30-row `pair_owner_directory.csv`.
- The check flags one person holding duties that must stay separate.

## 0.3.0 — Plan corrections, size variants and simulation (21 December 2026)
- Corrected the review findings in the Improvement Plan documents (RF-01 to RF-09, RF-11, RF-12; RF-10 was already closed) and regenerated the instrument.
- Added declared risks and planned controls for all 48 tasks (`maturity/seed/task_risk_declarations.csv`).
- Added first-draft variants for MSME, mid-market and enterprise (`config/variants/`).
- Added `simulation/`: 100 test cases on three fictional companies. First run: 94 passed, 6 failed. The scoring engine now rejects a role name or a list of people as a task owner, which fixed two. Four contract gaps remain open because fixing them is a breaking change (`simulation/REPORT.md`).
- Added logged reassessment of tasks above their risk ceiling: a human requests it, the CFO or the CFO's agent (A02) decides with a rationale, and the level 4 cap stays until a rescore covers the assigned autonomy. Decided cases are offered as precedents (`templates/registers/reassessment-log.csv`, `--reassessments`).

## 0.2.2 — Approvals, policy settings and task owners (21 December 2026)
- Recorded Salil Mishra's approval (20 December 2026) of `policies/ai_pair.yaml`, `policies/improvement_loop.yaml` and the finance overlay. The overlay's A2 limit for drafts and A3 limit for monitoring and analysis await confirmation, because the approval question described every action as A1 or lower.
- Added editable policy settings for advanced users: `config/policy_settings.json`, `scripts/policy_settings.py`, the change log `config/policy_change_log.csv`, the `policy_administrator` role and a Policies section in the canvas.
- Added the task owner directory (name, employee ID, email, mobile, primary AI pair): register template, a version prefilled with the 30 owner roles, `--owners` in the scoring engine and a fill button in the canvas. Each role has exactly one person.

## 0.2.1 — Register and info canvas (15 December 2026)
- Added `docs/REGISTER_CANVAS.html`: one page to preview and proof all 17 registers (15 templates, the proposed covenant inventory, the KPI dictionary) and 21 info documents. Shows each register's field template (required fields, allowed values from the linked contract), records as a table or record cards, flags empty required cells and disallowed values, and records row-level and register-level sign-off with reviewer, exportable as `proofing-log.csv`.
- Added `templates/canvas/register_canvas.template.html` and `scripts/build_register_canvas.py` (`--check` detects a stale canvas); one new test.

## 0.2.0 — AI governance from the Improvement Plan (15 December 2026)
- Added the EA-TRL maturity instrument (114 items, 12 dimensions) and intake form (122 fields), generated from `Improvement Suggestion/` with source hashes (`scripts/build_maturity_instrument.py`).
- Added the deterministic EA-TRL scoring engine (`scripts/ea_trl_scoring.py`): dimension scores, composite, band, criteria level, hard caps, pair coverage, autonomy ceilings, confidence, findings.
- Added the AI-pair covenant: `policies/ai_pair.yaml`, finance overlay mapping A0–A5 onto L0–L4, covenant and ledger contracts, registers and a proposed covenant inventory for agents A01–A46.
- Added the self-improvement loop policy (`policies/improvement_loop.yaml`): Phase 1 (IMP, ASM) enabled, Phase 2 (dreaming, simulation) disabled; generator–judge separation; promotion gate; canary.
- Added the Rational Decision Model toolkit (`scripts/decision_model.py`) and the missing `Improvement Suggestion/06_Canvases.html`.
- Added agents A45 AI Maturity Assessment and A46 Framework Improvement; skills `ea-trl-maturity-assessment`, `ai-pair-covenant-review`, `framework-improvement-cycle`; SOPs and workflows WF41, WF42.
- Added contracts: ai_pair_covenant, pair_task_ledger_entry, audit_response, readiness_score, maturity_finding, improvement_change.
- Extended segregation of duties for generator/judge, assessor/assessed, proposer/approver.
- Added `docs/FRAMEWORK_GUIDE.md` (detailed framework documentation) and `docs/IMPROVEMENT_IMPLEMENTATION.md` (implementation record and 12 review findings on the plan).
- Added `tests/run_tests.py` (stdlib runner) and 37 new tests; all 41 tests pass.

## 0.1.0 — Framework starter pack
- Initial platform-agnostic corporate finance agentic framework.
- Added governance, architecture, deployment, security and retention standards.
- Added initiator, CFO and role orchestrator prompts.
- Added agent catalogue A01–A44, skills, tool contracts, data contracts and policies.
- Added discovery gates, reporting model, templates, scripts, tests and runbooks.
