# Data Retention and Deletion

Retention is jurisdiction-, record- and contract-specific. Do not apply a single global retention duration.

For each record class configure: legal basis/purpose, jurisdiction, record owner, retention start event, minimum/maximum retention, legal hold, deletion approval, deletion method, backup expiry and audit evidence.

Classes include corporate records, accounting books, invoices, tax records, payroll, bank data, customer/vendor data, contracts, approvals, audit evidence, model inputs/outputs, prompts and operational logs.

Registers kept by the framework (`templates/registers/registers.json`) are records under these classes. Append-only registers (approvals, evidence, pair task ledger, reassessment log, policy change log, register change log) are never edited; the register change log holds the old value of every correction and is kept as long as the longest-kept register it covers.

Deletion workflow: request → identity/authority check → legal-hold check → scope discovery → approval → primary-store deletion or anonymisation → derived-store propagation → backup expiry tracking → completion evidence. Where law requires preservation, suspend deletion and record the basis.
