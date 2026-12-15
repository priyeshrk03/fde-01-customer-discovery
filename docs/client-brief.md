# Client Brief: Dispute Document Processing Prototype

> **ILLUSTRATIVE.** This brief is for a fictional client ("DriveSub"). It's the hand-off from
> discovery (this repo) to the rapid-prototyping project:
> https://github.com/priyeshrk03/fde-02-doc-processing-prototype

## Background
DriveSub's dispute analysts retype fields from chargeback documents and match them by hand to
transactions spread across payment, billing, ticketing and comms systems. Customers appear under
different identifiers in each system, so disputes are sometimes pinned to the wrong transaction.
See `problem-statement.md`.

## Objective
Build, in about a week, a working prototype that shows AI-assisted intake of dispute documents with
a human in the loop. It should cut retyping and surface attribution problems at intake, without
taking any irreversible action automatically.

## Users
Dispute analysts (primary) and the dispute ops lead (reviews queue and audit trail).

## Prototype scope (Must / Should)

| Req | What the prototype must show |
|---|---|
| FR-01 | Upload PDF or text (images optional) via a simple web UI and a REST API |
| FR-02 | Extract transaction ID, case ID/ARN, amount, currency, dates, customer identifiers, reason code, network, merchant |
| FR-03 | Classify the document type |
| FR-04 | Flag missing and inconsistent fields |
| FR-05 | Human review view: source text and editable fields, approve/reject |
| FR-06 | Audit trail of edits and decisions |
| FR-07 | Cross-check against a sample transaction ledger |
| FR-08 | Cross-check identifiers against a sample identity directory and flag conflicts |
| FR-09 | Document list sorted by response due date |
| NFR-01 | Runs with no paid keys: local deterministic extractor by default; Claude, Gemini and OpenAI adapters selectable through `LLM_PROVIDER` |
| NFR-02 | No secrets in the repo; API keys only from environment variables |
| NFR-03 | Each flag explains itself and names the field |
| NFR-05 | Automated tests plus CI |
| NFR-06 | Reason codes and rules held as data |

## Out of scope for the prototype
FR-10 (candidate suggestions), FR-11 (refund check), FR-12 (outcome capture), FR-13 (network
submission, Won't), NFR-04 (latency is to be *measured*, not optimized), real system integrations,
authentication and persistent storage.

## Inputs provided
Illustrative sample documents (chargeback notices, a retrieval request, a customer complaint), a
sample ledger and a sample identity directory. All of it is synthetic.

## Acceptance criteria
1. A sample chargeback PDF uploads, and its key fields appear correctly in the review view.
2. A document whose amount differs from the ledger gets an amount-mismatch flag.
3. A document whose email and card belong to different customers gets an identity-conflict flag.
4. A complaint email is classified as a customer complaint, with its missing fields flagged.
5. Reviewer edits and the approve/reject decision are visible in the audit trail.
6. `pytest` passes locally and in CI with no API keys set.

## Success measures
The prototype is the first step toward the metrics in `success-metrics.md` (M-02, M-03, M-04).
It should **instrument** them (timestamps, edits, flags) rather than claim any improvement.
