# Requirements

> **ILLUSTRATIVE.** These requirements come from fictional, synthesized interviews (IN-01 to IN-04).
> Priorities use **MoSCoW** (Must / Should / Could / Won't for this phase).

## Functional requirements

| ID | Requirement | Priority | Source notes | Pain points |
|---|---|---|---|---|
| FR-01 | Accept dispute documents as PDF and plain text (images if feasible) through an upload UI and an API | Must | IN-01 | P-03 |
| FR-02 | Extract structured fields: transaction ID, ARN/case ID, amount, currency, transaction date, response due date, customer identifiers (name, email, phone, card last 4, customer ID), reason code, card network, merchant | Must | IN-01, IN-02 | P-03 |
| FR-03 | Classify the document type (chargeback notification, retrieval request, pre-arbitration, customer complaint, unknown) | Must | IN-04 | P-11 |
| FR-04 | Flag missing required fields per document type and inconsistent values (invalid currency, non-positive amount, bad dates, reason code not valid for network) | Must | IN-01, IN-03 | P-03, P-10 |
| FR-05 | Provide a human review view where an analyst can see the source text, edit every extracted field, and approve or reject | Must | IN-01, IN-02 | P-07 |
| FR-06 | Record an audit trail of extraction output, reviewer edits and decisions | Must | IN-02, IN-03 | P-07, P-08 |
| FR-07 | Cross-check extracted data against the transaction ledger (amount, currency, customer) and flag mismatches | Should | IN-01, IN-03 | P-02, P-08, P-10 |
| FR-08 | Resolve customer identity across systems (email, phone, card last 4, customer ID) and flag conflicting identities | Should | IN-01, IN-04 | P-01, P-12 |
| FR-09 | Show a queue of documents sorted by response due date, with review status | Should | IN-01, IN-02 | P-04, P-05 |
| FR-10 | Suggest candidate transactions with match reasons when the transaction ID is missing | Could | IN-01, IN-04 | P-02, P-11 |
| FR-11 | Flag when a refund already exists for the disputed transaction | Could | IN-03 | P-09 |
| FR-12 | Capture structured outcome and loss reason for closed disputes | Could | IN-02 | P-06 |
| FR-13 | Automatically submit dispute responses to card networks | Won't | IN-02 | P-07 |

## Non-functional requirements

| ID | Requirement | Priority | Source notes | Pain points |
|---|---|---|---|---|
| NFR-01 | Runs with no paid API keys: a deterministic local extractor is the default, and LLM providers (Claude, Gemini, OpenAI) are pluggable through configuration | Must | IN-02 | P-07 |
| NFR-02 | PII handling: no secrets in code, provider choice configurable so documents can stay local, no PII in logs | Must | IN-04 | P-12 |
| NFR-03 | Explainability: every flag carries a human-readable message and the field it relates to | Must | IN-02 | P-07 |
| NFR-04 | Processing one document of up to 10 pages should feel interactive (proposed: under 5 s with the local extractor; not yet measured) | Should | IN-01 | P-04 |
| NFR-05 | Automated tests and CI for extraction, validation and the API | Must | IN-02 | P-07 |
| NFR-06 | Reason-code and validation rules are configuration and data, not hard-coded logic spread across modules | Should | IN-02 | P-06 |

## Traceability summary

| Note | Requirements |
|---|---|
| IN-01 Dispute analyst | FR-01, FR-02, FR-04, FR-05, FR-07, FR-08, FR-09, FR-10, NFR-04 |
| IN-02 Dispute ops lead | FR-02, FR-05, FR-06, FR-09, FR-12, FR-13, NFR-01, NFR-03, NFR-05, NFR-06 |
| IN-03 Finance | FR-04, FR-06, FR-07, FR-11 |
| IN-04 Support lead | FR-03, FR-08, FR-10, NFR-02 |
