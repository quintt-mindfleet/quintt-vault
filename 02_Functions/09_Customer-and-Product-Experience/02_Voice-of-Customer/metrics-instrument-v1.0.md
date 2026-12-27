---
title: "Metrics Instrument"
type: standard
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 90d
review_owner: supportpod
last_reviewed: 2026-12-26
review_triggers: [first-customer, quarter-end, launch]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [supportpod, masterpod, cfopod]
related:
  - "[[human-review-and-qa-loop-v1.0]]"
  - "[[service-operations-model-v1.0]]"
  - "[[voice-of-customer-loop-v1.0]]"
cadence: "monthly"
measure: "the table is filled, dated and read — every month"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/02_Voice-of-Customer/metrics-instrument-v1.0.md"
tags: [cx, metrics, support, dashboard]
---

# Metrics Instrument

**Eight numbers, one table, once a month.** A dashboard nobody reads is worse than no dashboard: it creates the impression of management.

---

## Operating Card

| | |
|---|---|
| **Owner** | supportpod |
| **Trigger** | Month end |
| **Inputs** | The queue extract and the completed reviews |
| **Output** | One dated row in the table |
| **Cadence** | Monthly, 30 minutes with the Founder |
| **Measure** | The table is filled, dated and read — every month |

## 1. The table

*Filled monthly, dated, and kept in this file. Empty cells say `not yet measured` — never zero, because zero is a measurement and empty is not.*

| Month | Overturn | Containment | CSAT | First response | Resolution | SLA attained | Reopened | Closed loop |
|---|---|---|---|---|---|---|---|---|
| *launch* | — | — | — | — | — | — | — | — |

## 2. Definitions

| Metric | Definition | Good |
|---|---|---|
| **Overturn rate** | Reviewed conversations where a human reversed the agent ÷ reviewed | Falling; below 5% eventually |
| **Containment** | Conversations resolved without human escalation ÷ total | 60–80% — higher is not automatically better |
| **CSAT** | Mean of the one-question post-resolution score (1–5) | Above 4.2 |
| **First response** | Median time to the first substantive reply | Instant for the agent; inside SLA for humans |
| **Resolution** | Median time to a confirmed resolution, by severity | Inside the SLA table |
| **SLA attainment** | Tickets inside their severity clock ÷ tickets with a clock | Above 95% on P1 |
| **Reopened rate** | Tickets reopened within 7 days ÷ resolved | Below 5% |
| **Closed loop** | Themes reaching a decision ÷ themes raised | 100% — this one has no acceptable shortfall |
| **Effort (CES)** | Mean of "how easy was this?" (1–5), asked alongside CSAT | Above 4.0 |

**2.1 Two scores from one question set.** The post-resolution message asks "was this sorted?" and "how easy was it?" — CSAT and CES at the cost of one extra line, which is why effort is included and NPS is not.

## 3. The two that matter

**3.1 Overturn rate** is the agent's quality. Everything else can look healthy while the agent quietly gives wrong answers nobody checks.

**3.2 Closed loop** is the function's honesty. A theme raised and never decided teaches customers that feedback goes nowhere, and they stop giving it.

**3.3 The rest are operational.** Useful, but they measure speed rather than whether anyone was helped.

## 4. What is deliberately not measured

| Not measured | Why |
|---|---|
| **Conversations handled** | Volume is what an agent is for. It is not an achievement |
| **Deflection rate as a target** | Chasing deflection pushes customers away and calls it efficiency |
| **Average handle time** | Rewards ending conversations fast, which is the opposite of support |
| **NPS at this scale** | With fewer than ~50 respondents, NPS is noise wearing a suit. Use CSAT until volume justifies it |

## 5. Reading it

**5.1 Monthly, 30 minutes, with the Founder.** Three questions:

1. What got worse?
2. What is the one thing we will fix this month?
3. Is the agent drifting — overturn up while containment is flat?

**5.2 Quarterly, one page to the board pack.** The trend, not the month.

**5.3 Annually, honest review.** Any metric that has never changed a decision is deleted. A metric that is never acted on is a ritual.

## 6. Instrumentation, honestly

At launch, this table is filled **by hand from the queue**, which is acceptable for the first three months and unworkable beyond it. The trigger for building something: **when filling the table takes more than two hours a month.**

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created. Eight metrics, two that matter, four deliberately excluded, and an honest instrumentation trigger. |
