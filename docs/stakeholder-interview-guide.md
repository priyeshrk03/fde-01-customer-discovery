# Stakeholder Interview Guide

> **ILLUSTRATIVE.** A guide written for a fictional engagement with "DriveSub".

## Goals

1. Understand today's end-to-end dispute workflow and where time and errors go.
2. Find out where customer identity breaks across systems.
3. Find out what "good" looks like to each stakeholder, so it can become measurable metrics.
4. Surface constraints: data access, PII, compliance, tooling.

## Stakeholder map

| Role | Why they matter | Interview length | Note ID |
|---|---|---|---|
| Dispute analyst | Does the work daily; knows the real workflow | 45 min + 30 min shadowing | IN-01 |
| Dispute operations lead | Owns the backlog, the win rate and staffing | 45 min | IN-02 |
| Finance / revenue accounting | Owns reversals, refunds and reconciliation | 30 min | IN-03 |
| Customer support team lead | Owns the tickets and comms that disputes generate | 30 min | IN-04 |
| (Later) IT / data platform owner | Data access, APIs, security review | 30 min | n/a |

## Interview format

- Introduce yourself and the purpose. Tell them notes are anonymized and nothing is attributed by name.
- Ask open questions before closed ones. Ask for a recent, concrete example ("walk me through the last dispute you handled").
- Ask to see the screens and documents; observe, don't only listen.
- End with: "What should I have asked that I didn't?"
- Write synthesized notes within 24 hours, tagging pain points P-xx and quotes.

## Question bank

### All roles
1. What's your role in the dispute process, and how much of your week does it take?
2. Walk me through the last dispute you touched, from start to finish.
3. What's the most frustrating part? When did it last go wrong?
4. How do you know whether a dispute went well?

### Dispute analyst
5. Where do dispute documents come from (portal, email, post)? What formats?
6. Which fields do you copy out of the document, and where do you type them?
7. How do you find the matching transaction? What do you do when the transaction ID is missing?
8. How often does the customer in the document look different from the customer in billing?
9. How do you keep track of response deadlines?
10. What evidence do you attach, and where does it come from?

### Dispute operations lead
11. How do you see the backlog and the upcoming deadlines today?
12. What do you think the top reasons for losing disputes are? How do you know?
13. What would you need to see before trusting an automated suggestion?
14. What reports do you owe leadership?

### Finance
15. How do misattributed payments or duplicate refunds show up in reconciliation?
16. How do you correct them, and how long does it take?
17. What audit trail do you need for dispute outcomes?

### Customer support
18. How do disputes turn into tickets or comms (and the other way round)?
19. Which identifiers do customers give you (email, phone, plate number)?
20. What happens when a refund lands on the wrong charge?

### Constraints (ops lead / IT)
21. What data can leave our environment? Are third-party LLM APIs allowed?
22. Which systems have read APIs or exports?
23. What retention rules apply to dispute documents?

## Synthesis template

Each note in `interview-notes/` follows the same structure: Context, Current process, Pain
points (P-xx), Quotes (paraphrased), Needs / ideas, Implications for requirements.
