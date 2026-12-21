# Canonical Contracts
Schemas are provider-neutral and should be versioned. Use backward-compatible additions where possible. Breaking changes require a new major schema version, migration plan, contract tests and consumer sign-off. Never place secrets or unnecessary personal data in task/event payloads.

AI governance contracts (0.2.0): `ai_pair_covenant` (ASM-54/55), `pair_task_ledger_entry` (ASM-56), `audit_response` (ASM-47/48), `readiness_score` (ASM-50/51), `maturity_finding` (ASM-36/37) and `improvement_change` (IMP-01…15, ASM-25/30/40).

## Payment 3.0.0 (21 December 2026)
Salil Mishra approved this breaking change on 21 December 2026. `amount` is now positive decimal text, such as `"11800.00"`, like the other finance records, so amounts are never rounded. `currency` must be three capital letters.

To convert older records, write the amount as text with its exact decimals, for example `11800` becomes `"11800.00"`. Never convert through a floating-point number. No system used version 2.0.0, so no stored data needs converting.

## Core finance records (1.0.0, 21 December 2026)
`journal`, `invoice`, `bank_transaction`, `customer` and `vendor`. Each needs tenant, entity, source system and source record ID. Amounts are decimal text, such as `"11800.00"`, so they are never rounded. The checker also tests that journals balance in each currency and that invoice totals equal net plus tax. A valid example of each contract is in `contracts/examples/`.

## Version 2.0.0 (21 December 2026)
Salil Mishra approved these breaking changes on 20 December 2026. No system used the earlier versions, so no data needs converting.

| Contract | Change | If you have older records |
|---|---|---|
| `payment` | `tenant_id` is required. From APPROVED onwards, `approval_version` and `payload_hash` are required. | Add the tenant. Return an approved record to approval if its approved version cannot be proved. |
| `obligation` | `tenant_id` and `entity_id` are required. | Add both from the entity register. |
| `improvement_change` | The generator model cannot also be a judge. A `separation` record is required from GATED onwards. | Repeat the evaluation with a different judge model. |

Check a record with `py scripts/validate_record.py <contract> <record.json>`. The judge rule compares two fields, which JSON Schema cannot do, so use this script rather than a schema library alone.
