# IN-01: Dispute Analyst (synthesized notes)

> **ILLUSTRATIVE.** These are synthesized, fictional notes for a learning portfolio. No real person
> was interviewed, and any counts or durations below are invented examples, not measurements.

- **Role:** Dispute analyst, about 2 years in the role
- **Format:** 45-minute interview plus shadowing of 3 live disputes (illustrative)

## Current process
1. Downloads chargeback PDFs from the acquirer portal each morning. Some arrive as forwarded emails.
2. Copies the case ID, ARN, transaction ID, amount, currency, reason code and dates into a shared spreadsheet.
3. Searches the payment processor by transaction ID. If there's no ID, searches by amount and date and
   eyeballs card last 4.
4. Searches billing for the customer, then ticketing by email, then comms by phone, to build an evidence pack.
5. Uploads the evidence to the acquirer portal before the due date.

## Pain points
- **P-01** The same customer has a different email in billing and in ticketing, so evidence gets missed.
- **P-02** Monthly subscription charges share the same amount; matching by amount + date picks the wrong month.
- **P-03** Manual retyping of fields; typos in the ARN or amount cause lookups to fail.
- **P-04** Deadlines live in a spreadsheet column; easy to miss when the queue spikes.

## Quotes (paraphrased)
- "Half my time is finding the customer, not fighting the dispute."
- "When there's no transaction ID, I'm basically guessing between three identical charges."

## Needs / ideas
- Pull the fields out of the PDF automatically, but let me check them.
- Show me *candidate* transactions with the reason for the match, not just one answer.
- Warn me when the document's details disagree with what we have on file.

## Implications for requirements
Automatic extraction, a review step, candidate matching with explanations, mismatch flags, and deadline visibility.
