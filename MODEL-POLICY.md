# Model and Provider Policy

## Provider adapter requirements
Every provider adapter must support canonical task input/output, structured response validation, timeout, retry classification, token/cost telemetry, model/version recording, safety settings and data residency controls where available.

## Routing
- Route by task sensitivity, capability, latency, cost and approved provider list.
- Do not send restricted data to a provider without contractual, privacy and security approval.
- Use deterministic code for arithmetic, accounting calculations and threshold decisions; LLMs may explain or orchestrate but must not be the sole calculator.
- Pin model versions for validated production workflows where possible.
- Fallback provider changes must pass schema and regression tests.

## Provider-neutral contract
`task_id`, `tenant_id`, `entity_id`, `skill_id`, `input_schema_version`, `inputs`, `policy_context`, `allowed_tools`, `output_schema_version`, `deadline`, `trace_id`.

## Evaluation
Measure factuality, schema validity, calculation reproducibility, source attribution, false positives/negatives, forecast error, calibration, bias, refusal/abstention quality, tool-call correctness and cost per completed task.
