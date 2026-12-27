---
title: "Service Operations Model"
type: standard
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 90d
review_owner: supportpod
last_reviewed: 2026-12-26
review_triggers: [first-customer, incident, channel-change]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [supportpod, masterpod]
related:
  - "[[Customer-and-Product-Experience-Blueprint-v2.0]]"
  - "[[orbi-support-envelope-v1.0]]"
  - "[[incident-and-rca-runbook-v1.0]]"
cadence: "reviewed quarterly, and after any P1"
measure: "SLA attainment, published monthly"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/01_Support-System/service-operations-model-v1.0.md"
tags: [cx, support, sla, severity, standard]
---

# Service Operations Model

**What a customer can expect, by severity, in a clock they can hold us to.** This is the document a college's procurement team asks for first.

---

## Operating Card

| | |
|---|---|
| **Owner** | supportpod |
| **Trigger** | Every customer contact, and every channel change |
| **Inputs** | The conversation, the severity, the account state |
| **Output** | A response inside its severity clock, and a log entry |
| **Cadence** | Continuous; reviewed quarterly and after any P1 |
| **Measure** | SLA attainment, published monthly |

## 1. Channels

| Channel | Who it serves | Who answers | Hours |
|---|---|---|---|
| **In-app / on-site chat** | Learners, institutional coordinators | **Orbi** | 24×7 |
| **Email** (`support@`) | Anyone | Orbi first, human review on escalation | 24×7 in, human hours out |
| **Institutional contact** | Named coordinator at a college or organisation | Human, named | Business hours, with a named backup |
| **Phone** | **Not offered at launch.** A phone line nobody answers is worse than no phone line | — | — |

**1.1 One queue.** Every channel lands in the same queue with the same taxonomy. Separate inboxes are how the same issue gets counted twice and solved never.

**1.2 No channel without an owner.** If a channel is added — WhatsApp, social, a partner inbox — it gets an owner and a clock the same day.

## 2. Severity

| Sev | Definition | First response | Resolution target | Who owns it |
|---|---|---|---|---|
| **P1** | A learner cannot access what they paid for, or data is exposed, or the platform is down for many | **1 hour** | 4 hours | Founder informed immediately |
| **P2** | A learner's progress, certificate or payment is wrong | 4 hours | 1 business day | supportpod |
| **P3** | A single feature is broken but the learner can continue | 1 business day | 3 business days | supportpod |
| **P4** | Question, request, feedback | Same day (Orbi, instantly) | 3 business days | Orbi, reviewed by sample |

**2.1 Severity is the customer's, not ours.** A single learner locked out of a paid module is a P1 even if only one person is affected — the rule is *what it costs them*, not *how many are shouting*.

**2.2 Two clocks, not one.** First response is what the customer feels; resolution is what fixes it. Reporting only one hides the failure mode where we reply fast and do nothing.

## 3. Escalation matrix

| From | To | When | Clock |
|---|---|---|---|
| Orbi | Human reviewer | Envelope exhausted: policy question, ambiguity, anger, or a request outside authority | Immediate |
| Human reviewer | Founder | Money back, legal exposure, data incident, a public statement | Within 1 hour |
| Founder | External | Regulator, institution's leadership, insurer | As the situation requires |

**3.2 Named, not role-only.** The matrix names roles; the rota names people. Both are required — a matrix of roles is what a buyer reads, and a rota of names is what makes it real.

| Slot | Person | Backup | State |
|---|---|---|---|
| Support review | *to be named at hire* | Founder | Vacant — Orbi covers until then |
| Technical escalation | *to be named* | Founder | Vacant |
| Founder escalation | Anand Ganesan | — | Named |
| Institutional contact | Anand Ganesan | *to be named* | Named, no backup |

**3.1 Escalation is not failure.** A rising escalation rate with a falling overturn rate means the agent is correctly declining the cases it should not decide. A *falling* escalation rate with a *rising* overturn rate means it is guessing.

## 4. Hours and out-of-hours

**4.1 Orbi is 24×7; humans are not.** The published expectation says so plainly: instant answer from the assistant at any hour, human response inside business hours, P1 escalation to a named person inside one hour **including weekends during a live cohort**.

**4.2 Cohort weeks are not normal weeks.** During a cohort start, a module release or an assessment window, coverage extends and the on-call named person is published internally.

## 5. What "resolved" means

A ticket is resolved when **one of three is true**:

1. The customer confirms the outcome.
2. The thing they needed was delivered and confirmed by the system (access restored, certificate issued, refund initiated).
3. The customer was told plainly that we will not do it, why, and how to escalate.

**Silence is not resolution.** An auto-closed ticket is a reopened ticket with a delay attached.

## 6. Published commitments

What appears on the site, in the terms and in an institutional questionnaire:

| Commitment | Where |
|---|---|
| Assistant answers at any hour; human response in business hours | Support page |
| P1 acknowledged within 1 hour during a live cohort | Support page, and the college MoU schedule |
| Refund response clocks | Refund policy (08) |
| Data request clocks | Privacy notice (08) |

**6.1 Never publish a number we have not measured for a month.** An SLA that has never been tested is an aspiration, and the first institutional buyer who asks for evidence will find that out.

## 7. Review

Quarterly, and after any P1. Owned by supportpod; the Founder reads the SLA attainment line.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created. Four severities, two clocks, one queue, one published commitment set. |
