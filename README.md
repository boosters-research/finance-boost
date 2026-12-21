# Corporate Finance Agentic Framework
**Platform-agnostic, India-first, globally expandable reference implementation**

This repository is the implementation starter pack for an agentic operating framework covering corporate finance, FP&A, accounting, treasury, revenue assurance, receivables, payables, tax, compliance, audit, risk and executive reporting.

## What this repository contains
- Governance, architecture, deployment, security and retention standards.
- Initiator, CFO and role-orchestrator prompts.
- Agent catalogue A01–A53 and role-to-agent mappings.
- Skill specifications with inputs, outputs, controls, evidence and acceptance tests.
- Tool and integration contracts for Tally, SAP, banking, CRM, HRMS, tax portals, document stores and BI.
- Canonical event, task and finance data contracts.
- Data ingestion pipelines and validation scripts.
- Policy-as-code examples for autonomy, approvals, segregation of duties and data access.
- Templates, operating procedures, reporting definitions, dashboards and runbooks.
- Discovery gates for greenfield and brownfield implementations.
- Evaluation and test harness scaffolding.
- AI governance (0.2.0): EA-TRL maturity instrument and scoring engine, AI-pair covenants, self-improvement loop policy, decision model and canvases.

## Quick start
Download a release from the repository's Releases page: the framework zip plus the `fb` executable for your system (`fb.exe` on Windows, no Python needed). Every tool below also runs as `fb <tool>`, for example `fb register check`; `fb help` lists them. See [docs/RELEASE_PROCESS.md](docs/RELEASE_PROCESS.md).

1. Copy `config/org.example.yaml` to a tenant-specific configuration file.
2. Complete Gate 0 intake and record the evidence register.
3. Select deployment mode in `config/runtime.example.yaml`.
4. Configure model providers and secrets through a secret manager; never commit credentials.
5. Configure source systems and storage in `integrations/`.
6. Run `python scripts/validate_repository.py`.
7. Run `python scripts/validate_config.py config/org.example.yaml config/roles.example.yaml config/runtime.example.yaml` (install `scripts/requirements-dev.txt` first for full checks).
8. Open `docs/REGISTER_CANVAS.html` to preview and proof every register and document (rebuild with `python scripts/build_register_canvas.py`).
9. Run `python tests/run_tests.py` and `python scripts/build_maturity_instrument.py --check`.
10. Copy the registers into the client workspace with `python scripts/register.py init customers/<client>`, and write to them only through `register.py append` and `register.py correct`, which refuse duplicates and invalid rows.
11. Review all policies with the customer's CFO, Controller, Tax/Compliance lead, Security and Internal Audit before enabling any execution tools.

## Important implementation boundary
This is a complete framework scaffold and reference pack, not a production-certified finance application. Connectors, legal applicability rules, accounting mappings, thresholds, model credentials and customer-specific approvals must be configured and tested for each deployment. Agents must not autonomously approve material transactions, alter formal records, release payments or file statutory returns without an authorised human approval and a controlled execution path.

## Simulation
Run `python simulation/run_simulation.py` for 100 test cases on three fictional companies. See [simulation/REPORT.md](simulation/REPORT.md).

## Documentation
Use [docs/USER_GUIDE.md](docs/USER_GUIDE.md) to onboard a client and work day to day. See [docs/FRAMEWORK_GUIDE.md](docs/FRAMEWORK_GUIDE.md) for a detailed walkthrough, and [docs/IMPROVEMENT_IMPLEMENTATION.md](docs/IMPROVEMENT_IMPLEMENTATION.md) for the AI governance additions.

Releases, versions, binaries and the release checklist: [docs/RELEASE_PROCESS.md](docs/RELEASE_PROCESS.md).

## Repository map
See [docs/REPOSITORY_MAP.md](docs/REPOSITORY_MAP.md), [ARCHITECTURE.md](ARCHITECTURE.md), [GOVERNANCE.md](GOVERNANCE.md) and [DEPLOYMENT.md](DEPLOYMENT.md).
