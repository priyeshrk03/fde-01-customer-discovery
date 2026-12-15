# Workflow Maps: Current vs Future State

> **ILLUSTRATIVE.** These maps are based on fictional, synthesized interviews (IN-01 to IN-04).

## Current state

```mermaid
flowchart TD
    A[Acquirer portal PDF / forwarded email / customer complaint] --> B[Analyst downloads document]
    B --> C[Manually retype fields into spreadsheet]
    C --> D{Transaction ID present?}
    D -- Yes --> E[Search processor by ID]
    D -- No --> F[Search processor by amount + date, eyeball card last 4]
    F --> G{Several identical charges?}
    G -- Yes --> H[Guess the most likely charge]
    G -- No --> E
    E --> I[Search billing for customer]
    H --> I
    I --> J[Search ticketing by email]
    J --> K[Search comms by phone]
    K --> L{Same person in all systems?}
    L -- Unsure --> M[Evidence pack may be incomplete or for the wrong customer]
    L -- Yes --> N[Build evidence pack]
    M --> O[Respond in acquirer portal]
    N --> O
    O --> P[Deadline tracked in spreadsheet column]
    P --> Q[Month-end: finance finds misattributed chargebacks]
```

### Pain points in the current state

| Step | Pain point | Note |
|---|---|---|
| Retype fields | Typos in ARN or amount break lookups (P-03) | IN-01 |
| Match without transaction ID | Identical recurring charges lead to the wrong month being picked (P-02, P-11) | IN-01, IN-04 |
| Customer lookup | Different email/phone per system splits the customer's history (P-01, P-12) | IN-01, IN-04 |
| Deadlines | Spreadsheet tracking; nothing shows what's due soon (P-04, P-05) | IN-01, IN-02 |
| Month-end | Misattribution only found at reconciliation; duplicate refunds (P-08, P-09) | IN-03 |
| Automation trust | Fear of black-box suggestions (P-07) | IN-02 |

## Future state (target for the prototype and beyond)

```mermaid
flowchart TD
    A[Dispute document uploaded via UI or API<br/>FR-01] --> B[Text extraction: PDF / text / OCR]
    B --> C[Pluggable extractor: local mock by default or Claude / Gemini / OpenAI<br/>FR-02, NFR-01]
    C --> D[Classify document type<br/>FR-03]
    D --> E[Validate fields and rules<br/>FR-04, NFR-06]
    E --> F[Cross-check ledger and identity directory<br/>FR-07, FR-08]
    F --> G[Flags with explanations<br/>NFR-03]
    G --> H[Review queue sorted by due date<br/>FR-09]
    H --> I[Human review: edit fields, approve or reject<br/>FR-05]
    I --> J[Audit trail stored<br/>FR-06]
    J --> K[Analyst builds evidence pack and responds in acquirer portal]
    F -.later phase.-> L[Candidate transactions with match reasons<br/>FR-10]
    F -.later phase.-> M[Existing-refund check<br/>FR-11]
    K -.later phase.-> N[Structured outcome and loss reason<br/>FR-12]
```

### What changes

- Retyping is replaced by extraction plus review. The analyst still confirms every field (FR-05).
- Mismatches surface **at intake**, not at month-end (FR-07, FR-08).
- Deadlines are sorted and visible (FR-09).
- Response submission stays manual on purpose (FR-13 is a Won't), so a human stays accountable.
- Documents can be processed fully locally (NFR-02), and every behaviour is covered by tests in CI (NFR-05).
- Interactive speed is a proposed goal to measure in the prototype (NFR-04).
