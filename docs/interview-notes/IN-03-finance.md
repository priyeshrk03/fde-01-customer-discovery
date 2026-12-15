# IN-03: Finance / Revenue Accounting (synthesized notes)

> **ILLUSTRATIVE.** These are synthesized, fictional notes for a learning portfolio. No real person
> was interviewed, and no figures here are measurements.

- **Role:** Revenue accountant responsible for monthly reconciliation of refunds and chargebacks.

## Current process
- Reconciles processor payouts against billing each month.
- Finds misattributed chargebacks when a debit doesn't line up with the invoice it was logged against.

## Pain points
- **P-08** Chargebacks logged against the wrong invoice lead to manual journal corrections.
- **P-09** Occasionally a customer gets a goodwill refund *and* wins the chargeback, so they're refunded twice.
- **P-10** Amounts in foreign currencies (cross-border renters) don't match the ledger because of FX.

## Quotes (paraphrased)
- "The money is right in total but wrong per customer, and that's what auditors ask about."

## Needs / ideas
- Check the disputed amount and currency against the original transaction.
- Flag when a refund already exists for the disputed transaction.
- Keep an immutable record of the final matched transaction for audit.

## Implications for requirements
Amount/currency consistency checks, duplicate-refund flags, and an auditable final match.
