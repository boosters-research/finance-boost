# Architecture Decision Records

| ID | Decision | Rationale / consequence |
|---|---|---|
| ADR-001 | Canonical task and data contracts | Prevent provider/runtime lock-in |
| ADR-002 | Provider adapters | Swap model providers without rewriting skills |
| ADR-003 | MCP-compatible tool boundary | Standardise tool discovery and invocation |
| ADR-004 | Immutable raw landing | Preserve provenance and enable replay |
| ADR-005 | Plan/Current/Forecast separation | Prevent actual/forecast contamination |
| ADR-006 | Human approval for material actions | Preserve accountability |
| ADR-007 | L0–L4 autonomy model | Explicitly bound agent authority |
| ADR-008 | P0–P3 tool permissions | Separate read, analyse, propose and execute |
| ADR-009 | Entity-scoped RBAC/ABAC | Enforce MNC entity boundaries |
| ADR-010 | Version-bound approvals | Material edits invalidate prior approvals |
| ADR-011 | Deterministic finance calculations | Reproducibility and auditability |
| ADR-012 | Evidence-linked outputs | Support audit and regulatory review |
| ADR-013 | Customer-owned storage option | Support data sovereignty |
| ADR-014 | Multiple deployment modes | Cloud, self-hosted and hybrid |
| ADR-015 | Tiered discovery gates | Match effort to organisation complexity |
| ADR-016 | Three reporting levels | Leadership, manager and executive actionability |
| ADR-017 | Event plus batch ingestion | Support real-time and legacy sources |
| ADR-018 | Idempotent write tools | Safe retries and duplicate prevention |
| ADR-019 | No hidden chain-of-thought logging | Store decisions/evidence, not private reasoning |
| ADR-020 | Country-specific compliance packs | Avoid false global legal generalisation |
| ADR-021 | EA-TRL readiness as min(band, criteria, caps) | A failed gate can never be averaged away; readiness is reproducible from inputs |
| ADR-022 | Instrument generated from the Improvement Plan with source hashes | The audit data cannot drift from the approved source; `--check` detects drift |
| ADR-023 | AI-pair covenant mandatory for every automated task | Every automation has a named, accountable human; orphans cap readiness |
| ADR-024 | Effective autonomy = stricter of EA-TRL risk ceiling and finance maximum | The generic A0–A5 scale can never loosen L0–L4 finance controls; execute ≤ A1, A5 prohibited |
| ADR-025 | Self-improvement Phase 1 before Phase 2 | No dreaming or simulation candidates until an isolated, gated promotion path exists |
| ADR-026 | Generator and judge must be different models; assessor independent of assessed | Prevents self-preference and self-certification |
| ADR-027 | Decision criteria carry an explicit direction | Prevents the double inversion found in the plan's worked example (RF-05) |
| ADR-028 | Policies added in 0.2.0 ship as "proposed" | Policy authority stays with the Finance AI Governance Committee |
| ADR-029 | Policy values editable by advanced users within approved limits | Supersedes the "proposed" status in ADR-028 for the 0.2.0 policies. Going above a limit still needs WF40; every change is logged |
| ADR-030 | One owner per role in a separate directory | Contact details stay in one file that is kept out of source control; tasks hold only a reference |
| ADR-031 | Task owners collected at onboarding, by sub-department | Small companies can give one person a whole sub-department; duties that must stay separate need a documented exception |
| ADR-032 | One register manifest and one writer (`register.py`) | Duplicate and field rules live in one place and cannot be bypassed by an agent; corrections are logged instead of adding a column to every template |
| ADR-033 | Releases are tags with archives, `fb` executables and checksums | Clients without Python can run the tools; a published file never changes, a fix is a new PATCH version |
