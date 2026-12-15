# Success Metrics

> **ILLUSTRATIVE.** **No baseline below has been measured.** Every baseline is "To be measured"
> during a pilot. Every target is a **proposed target** to agree with the client once baselines
> exist. None of these numbers are results.

Each metric links to the requirement(s) it evaluates.

## North-star metric

### M-01: Correctly attributed disputes
- **Definition:** Share of closed disputes whose final matched transaction and customer were not later corrected by finance or ops within 60 days of closing. Numerator: closed disputes with no attribution correction. Denominator: all closed disputes in the period.
- **Baseline:** To be measured (needs structured outcome capture, FR-12, and finance correction logs)
- **Proposed target:** At or above 98% after a 3-month pilot (proposed, to be agreed)
- **Requirements:** FR-07, FR-08, FR-12

## Input metrics

### M-02: Analyst handling time per dispute (intake to evidence-ready)
- **Definition:** Median minutes from document upload to the analyst approving the reviewed fields, from audit-trail timestamps.
- **Baseline:** To be measured (time-and-motion study of the current process)
- **Proposed target:** 50% reduction from the measured baseline (proposed)
- **Requirements:** FR-01, FR-02, FR-05, FR-06

### M-03: Field extraction accuracy
- **Definition:** Share of extracted fields the reviewer accepted unchanged, out of all fields present in the document, computed per field from audit-trail edits.
- **Baseline:** To be measured on a labelled sample of past documents
- **Proposed target:** At or above 95% for transaction ID, amount, currency and reason code (proposed)
- **Requirements:** FR-02, FR-03, FR-06

### M-04: Mismatches caught at intake
- **Definition:** Share of attribution errors (amount, currency or identity mismatches) that were flagged at intake, out of all such errors found by intake plus month-end reconciliation.
- **Baseline:** To be measured (today this is effectively all at month-end, but that hasn't been quantified)
- **Proposed target:** At or above 80% flagged at intake (proposed)
- **Requirements:** FR-04, FR-07, FR-08, FR-11

### M-05: Disputes responded to before the deadline
- **Definition:** Share of disputes with a response submitted before the network due date.
- **Baseline:** To be measured from acquirer portal history
- **Proposed target:** At or above 99% (proposed)
- **Requirements:** FR-09

## Guardrail metrics

### M-06: Reviewer override rate on flags
- **Definition:** Share of raised flags the reviewer dismissed as false positives. Too high means alert fatigue.
- **Baseline:** To be measured once the prototype is in use
- **Proposed target:** Under 20% (proposed); review rules if exceeded
- **Requirements:** NFR-03, NFR-06

### M-07: PII leaving the merchant boundary
- **Definition:** Number of documents sent to a third-party LLM API without an approved data-processing agreement for that provider.
- **Baseline:** To be measured (not applicable before rollout)
- **Proposed target:** 0 (proposed, hard requirement)
- **Requirements:** NFR-01, NFR-02

### M-08: Processing latency
- **Definition:** p95 seconds from upload to extraction result for documents of 10 pages or fewer.
- **Baseline:** To be measured in the prototype
- **Proposed target:** Under 5 s with the local extractor (proposed)
- **Requirements:** NFR-04

### M-09: Automated test health
- **Definition:** Share of CI runs on main that pass.
- **Baseline:** To be measured from CI history
- **Proposed target:** 100% of main-branch runs green (proposed)
- **Requirements:** NFR-05
