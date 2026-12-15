# FDE-01 · Customer Discovery: Payment-Dispute Resolution

> Part of **Priyesh Singh's Forward Deployed Engineer (FDE) learning portfolio**, project **1 of 7**.
> Portfolio index: https://github.com/priyeshrk03/fde-portfolio
>
> Scoped from the course: FULL Business Analyst Training Course (https://www.youtube.com/watch?v=8y_nrf2g76c)
> by Stefano, The Agile Business Analyst.
>
> I used the course only to scope the work. No course material or code is copied here.

A customer-discovery package of the kind a Forward Deployed Engineer puts together before writing
any code. It covers a business problem, a stakeholder interview plan, synthesized interview notes,
traceable requirements, current-state and future-state workflow maps, success metrics, and a client brief.
That brief is the input to [project 2 (doc-processing prototype)](https://github.com/priyeshrk03/fde-02-doc-processing-prototype).

> **Everything here is ILLUSTRATIVE.** The merchant ("DriveSub", a fictional car-subscription
> company), the personas, the interview notes and all example figures are made up for learning.
> No real customer was interviewed. Baselines are marked **"To be measured"**, and all numbers in
> `success-metrics.md` are **proposed targets, not results**.

## The problem (summary)

A subscription merchant handles card chargebacks across disconnected systems: the payment
processor, the billing platform, the support-ticketing tool and the SMS/email comms tool. The same
customer shows up under different identifiers in each system (card fingerprint, billing customer
ID, ticket email, comms phone number). When a dispute notice arrives, analysts match it to a
transaction by hand. Sometimes the payment gets pinned to the **wrong transaction or the wrong customer**.
That can mean a lost dispute, a duplicate refund or a missed response deadline. Full detail is in
[docs/problem-statement.md](docs/problem-statement.md).

## Package contents

| Document | Purpose |
|---|---|
| [docs/problem-statement.md](docs/problem-statement.md) | Business problem, scope, assumptions, risks |
| [docs/stakeholder-interview-guide.md](docs/stakeholder-interview-guide.md) | Who to interview, and the question bank by role |
| [docs/interview-notes/](docs/interview-notes/) | 4 illustrative synthesized interview notes (IN-01 to IN-04) |
| [docs/requirements.md](docs/requirements.md) | Functional and non-functional requirements, MoSCoW, traceability to notes |
| [docs/workflows.md](docs/workflows.md) | Current-state vs future-state workflow maps (mermaid), pain points |
| [docs/success-metrics.md](docs/success-metrics.md) | North-star, input and guardrail metrics: definition, baseline, proposed target |
| [docs/client-brief.md](docs/client-brief.md) | Brief handed to project 2 (rapid prototype) |
| [tools/validate_discovery.py](tools/validate_discovery.py) | Consistency checker for the package |

## Discovery workflow

```mermaid
flowchart LR
    A[Problem hypothesis] --> B[Stakeholder map and interview guide]
    B --> C[Interviews IN-01..IN-04]
    C --> D[Synthesis: pain points and themes]
    D --> E[Requirements FR/NFR with MoSCoW]
    E --> F[Current vs future workflow maps]
    E --> G[Success metrics: north-star, input, guardrail]
    F --> H[Client brief]
    G --> H
    H --> I[Project 2: doc-processing prototype]
    V[[validate_discovery.py]] -.checks.-> E
    V -.checks.-> G
    V -.checks.-> C
```

## How to run the validator

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
python tools/validate_discovery.py      # exits 0 when the package is consistent
pytest -q                               # tests for the validator
ruff check .
```

The validator uses only the Python standard library. It checks that:

- every required document exists, and there are 3 to 4 interview notes, each marked ILLUSTRATIVE
- requirement IDs (`FR-xx`, `NFR-xx`) are unique, each has a MoSCoW priority, and each traces to
  an interview note that exists
- every requirement is referenced at least once outside `requirements.md`, and no other document
  references a requirement that doesn't exist
- every metric has a definition, a baseline marked "To be measured", a proposed target and a
  linked requirement

CI (`.github/workflows/ci.yml`) runs lint, the validator and the tests on every push.

## Design decisions

- **Plain Markdown and mermaid.** These render on GitHub and diff cleanly in PRs, and a stakeholder
  can review them without special tools.
- **Stable IDs everywhere** (`IN-xx`, `FR-xx`, `NFR-xx`, `M-xx`). They make traceability
  something a machine can check instead of a promise in a document.
- **Validator in CI.** Discovery docs drift as they're edited. A cheap automated check catches
  orphaned requirements and metrics without baselines before they reach a client.
- **Baselines are "To be measured".** I have no real data, so I don't pretend to. Targets are
  labelled as proposals, to be agreed with the client once baselines exist.

## Limitations

- The interviews are synthesized from my understanding of the chargeback domain. They aren't real
  conversations, so priorities would change after real discovery.
- Card-network rules, reason codes and deadlines are simplified. Check them against current
  Visa/Mastercard/Amex documentation before any real use.
- The validator checks structure and cross-references, not whether the content is good.
- The package doesn't cover cost/benefit or commercial sizing.
