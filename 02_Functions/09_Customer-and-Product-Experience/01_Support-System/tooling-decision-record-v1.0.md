---
title: "Tooling Decision Record — Support"
type: decision-record
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 180d
review_owner: supportpod
last_reviewed: 2026-12-26
review_triggers: [volume-threshold, first-institutional-client, tooling-cost]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [supportpod, cfopod, masterpod]
related:
  - "[[service-operations-model-v1.0]]"
  - "[[metrics-instrument-v1.0]]"
cadence: "reviewed when a trigger fires"
measure: "no tool is bought before its trigger"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/01_Support-System/tooling-decision-record-v1.0.md"
tags: [cx, tooling, decision, cost]
---

# Tooling Decision Record — Support

**The decision: buy nothing at launch.** Everything in this function runs on a shared queue, a spreadsheet and a page on the site. Enterprise CX is a discipline, not a purchase — and the discipline is what an institutional buyer is actually testing.

## Operating Card

| | |
|---|---|
| **Owner** | supportpod, with the Founder on any spend |
| **Trigger** | A volume, cost or contract threshold in §3 is crossed |
| **Inputs** | Conversations per week, hours spent on administration, client requirements |
| **Output** | A buy decision, or a documented decision to keep the manual path |
| **Cadence** | Reviewed whenever a trigger fires |
| **Measure** | No tool is bought before its trigger |

---

## 1. What we run on today

| Need | Today | Adequate until |
|---|---|---|
| **Queue** | One shared inbox, one thread per conversation, tagged from the taxonomy | ~150 conversations a week |
| **Knowledge** | Articles in the vault, published to the site and to Orbi | ~50 articles |
| **Metrics** | The table in [[metrics-instrument-v1.0]], filled by hand | Two hours a month of administration |
| **Status page** | A plain page on the site, updated by hand | First institutional contract |
| **Comms** | Email templates | Volume makes them unmanageable |

**1.1 This is honest, not aspirational.** A five-person company that buys a service desk before it has a customer is buying the appearance of a function.

## 2. What would change the decision

| Driver | Threshold |
|---|---|
| **Volume** | Over 150 conversations a week, or two people needing the same inbox without collisions |
| **Administration** | Filling the metrics table takes over two hours a month |
| **Institutional contract** | A college requires a ticket reference, an audit trail, or a named portal — this is contractual, not a preference |
| **Compliance** | A DPDP or audit requirement for retention and access logs |
| **Agent integration** | Orbi's queue and the human queue drift apart and conversations get lost between them |

## 3. Selection criteria, fixed in advance

Any tool considered must meet all six, in this order:

1. **One queue** — human and agent conversations in the same place, or the taxonomy breaks.
2. **Data residency acceptable under DPDP** — where learner data sits is a published fact, not a vendor footnote.
3. **Cost under ₹2,000 a month at launch scale**, reviewed annually. Above that, the case must name the contract that pays for it.
4. **Exportable** — every conversation and every metric leaves with us, in a usable format.
5. **No feature we would have to staff** — if it needs an administrator, it is a headcount decision disguised as software.
6. **Reversible in a month** — migration back to the manual path must be possible without losing history.

**3.1 Criterion 5 is the one that fails most small companies.** Enterprise tools are priced for teams that have the people to run them.

## 4. What we will not buy

| Not bought | Why |
|---|---|
| **Enterprise service suites** | Priced and shaped for a support organisation we do not have |
| **Per-seat heavy platforms** | Cost scales with exactly the thing that should not be the constraint |
| **AI support vendors** | **Orbi is the AI support layer.** Buying another is paying twice to dilute one standard |
| **Survey platforms** | One question, sent by email, is a survey. We do not need a platform to ask it |
| **Anything requiring a consultant to set up** | A tool that needs a project to install will not survive a busy month |

## 5. Revisit triggers, in plain language

The decision is revisited when **any** of these is true:

- 150 conversations a week, for four consecutive weeks.
- A signed institutional contract requires a portal or audit trail.
- The manual table takes more than two hours a month.
- The agent and human queues lose a conversation — that is a defect in the manual path, and it is the strongest signal of all.

**5.1 If none is true, the answer is no**, and the review records that it was asked and answered.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created. Buy-nothing default, five triggers, six selection criteria in priority order, and five categories explicitly refused. |
