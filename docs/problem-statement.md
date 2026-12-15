# Problem Statement: Payment-Dispute (Chargeback) Resolution

> **ILLUSTRATIVE.** "DriveSub" is a fictional car-subscription merchant. All figures, systems and
> people are examples for a learning portfolio. No metric in this document was measured.

## 1. Context

DriveSub rents cars on a monthly subscription. Customers pay a recurring card charge, plus one-off
charges for tolls, damage, excess mileage and late returns. That gives each customer many
transactions a month, at different amounts. Each of them can be disputed through the card networks
(chargebacks).

The dispute operations team works across four systems that don't share a customer key:

| System | How it identifies a customer (illustrative) |
|---|---|
| Payment processor | Processor customer ID, card fingerprint, card last 4, ARN per transaction |
| Billing / subscription platform | Billing customer ID, account email, vehicle/contract number |
| Support ticketing | Requester email (often a personal address that differs from the billing email) |
| Comms (SMS / email) | Phone number, and sometimes a second household member's phone |

## 2. Problem

When a chargeback notification arrives (as an acquirer portal PDF, an email, or a retrieval
request), an analyst has to:

1. read the document and pull out the transaction ID / ARN, amount, currency, dates, reason code
   and customer identifiers
2. find the matching transaction and customer across the four systems
3. gather evidence (contract, usage logs, comms history) and respond before the network deadline

Step 2 is manual and error-prone. One person can appear as four "different" customers, and
recurring charges with the same amount look alike. So disputes are sometimes **pinned to the wrong
transaction or the wrong customer**. When that happens, the evidence pack is wrong, the dispute is
lost, or a refund is issued against the wrong charge (and sometimes the customer ends up refunded
twice).

## 3. Problem statement

> Dispute analysts at a multi-system subscription merchant **cannot reliably link an incoming
> dispute document to the correct transaction and customer**, because customer identity is split
> across payment, billing, ticketing and comms systems and extraction is manual. This leads to
> misattributed payments, avoidable dispute losses and missed response deadlines.

## 4. Who is affected

- **Dispute analysts.** They spend their time on data entry and lookups instead of evidence quality.
- **Dispute ops lead.** Has no reliable view of the backlog, deadlines or the root causes of losses.
- **Finance / revenue accounting.** Has to reverse misattributed payments and duplicate refunds.
- **Customer support.** Gets repeat contacts when a refund lands on the wrong charge.
- **End customers.** Get confusing outcomes and slow resolutions.

## 5. In scope (this engagement)

- Intake of dispute documents and structured field extraction
- Validation of extracted fields, and flagging of missing or inconsistent data
- Candidate matching of a dispute to a transaction and customer, with a human review step
- Deadline visibility

## 6. Out of scope (for now)

- Automatically submitting responses to the card networks
- Changing the merchant's systems of record (we read, we don't write back)
- Fraud scoring and chargeback prevention (for example pre-dispute alerts)

## 7. Assumptions (to validate)

- Dispute documents carry at least one of: transaction ID, ARN, or amount plus date plus card last 4.
- Read-only exports or APIs exist for the processor, billing and ticketing systems.
- Analysts will accept AI-suggested fields if every suggestion can be reviewed and edited.

## 8. Risks

| Risk | Mitigation |
|---|---|
| Extraction errors create *new* misattributions | Human review before anything is committed (see requirements FR-05, FR-06) |
| Customer PII leaves the merchant's boundary through an LLM API | Provider choice is configurable; a local/mock mode is available; PII handling is covered in the requirements (NFR-02) |
| Card-network rules change | Reason-code tables are configuration, not code |
