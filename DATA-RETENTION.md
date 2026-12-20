# Data Retention and Deletion

Retention is jurisdiction-, record- and contract-specific. Do not apply a single global retention duration.

For each record class configure: legal basis/purpose, jurisdiction, record owner, retention start event, minimum/maximum retention, legal hold, deletion approval, deletion method, backup expiry and audit evidence.

Classes include corporate records, accounting books, invoices, tax records, payroll, bank data, customer/vendor data, contracts, approvals, audit evidence, model inputs/outputs, prompts and operational logs.

Deletion workflow: request → identity/authority check → legal-hold check → scope discovery → approval → primary-store deletion or anonymisation → derived-store propagation → backup expiry tracking → completion evidence. Where law requires preservation, suspend deletion and record the basis.
