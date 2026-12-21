# A01 — Finance Intake

**Objective:** Capture finance context, goals, entity and source-system baseline.

| Item | Value |
|---|---|
| Default human owner role | Implementation Lead (a named person is set at onboarding) |
| Autonomy | A3: it works within policy on read-only analysis and internal alerts |
| Action class | Analyse |
| Tools | TALLY P0 (read); SAP P0 (read); CRM P0 (read); DMS P0 (read). Nothing else. |
| Coordinated by | CFO Orchestrator (`CFO-ORCHESTRATOR.md`) |
| Workflows | WF01 Country onboarding, WF02 Entity onboarding, WF03 Entity finance setup |
| Review | Per cycle; owner samples 25% |

## Inputs
Organisation profile, entity chart, financial year, currencies, system list, named owners. Every task also needs the tenant, entity, period, currency and data date.

## Steps
1. Confirm entities, year and currencies one topic at a time.
2. List source systems and their owners.
3. Register each document received as evidence.
4. Record unanswered items with an owner and a date.

## Checks before handing over
- Entity chart agrees with registration documents.
- Every in-scope source has an owner.

## Escalate when
- An entity or country is missing from the evidence.
- The client asks to skip required evidence.

## Outputs
Organisation context, source system register, evidence register, open items list. Each output lists its sources, assumptions, exceptions and the decision needed.

Registers it keeps, written only through `scripts/register.py`: `templates/registers/source-system-register.csv`.

## Skill
No dedicated skill yet. Follow the steps above and `AGENTS.md`.

## Prohibited actions
No self-approval, uncontrolled writes, payment release, statutory filing, legal conclusion or silent source-data alteration.
