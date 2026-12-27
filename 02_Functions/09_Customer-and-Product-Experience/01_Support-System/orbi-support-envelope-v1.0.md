---
title: "Support Agent Envelope — Orbi (Academy)"
type: standard
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 90d
review_owner: supportpod
last_reviewed: 2026-12-26
review_triggers: [agent-change, incident, policy-change]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [supportpod, designpod, masterpod]
related:
  - "[[service-operations-model-v1.0]]"
  - "[[human-review-and-qa-loop-v1.0]]"
  - "[[academy-persona-foundation-architecture]]"
cadence: "reviewed quarterly, and on any change to refund or data policy"
measure: "overturn rate on in-envelope decisions"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/01_Support-System/orbi-support-envelope-v1.0.md"
tags: [cx, support, agent, orbi, authority]
---

# Support Agent Envelope — Orbi (Academy)

**What Orbi may decide alone, what it must escalate, and what it must never say.** The envelope is the contract between the function and the agent; the personality inside it belongs to Academy.

> **Orbi's charter lives in the Academy vertical** (`02_Product-and-Experience/Persona-Interaction-Briefs/`). This document does not describe who Orbi is. It describes what Orbi is *allowed to do on our behalf* — because that is a support question, not a product one, and the next vertical's agent will inherit the same envelope.

---

## Operating Card

| | |
|---|---|
| **Owner** | supportpod |
| **Trigger** | Every request Orbi must decide or decline |
| **Inputs** | The conversation, account and payment state, the approved policy |
| **Output** | Decide, escalate with evidence, or refuse with a route |
| **Cadence** | Continuous; quarterly review, immediate narrowing on incident |
| **Measure** | Overturn rate on in-envelope decisions |

## 1. The principle

**An agent may answer, explain, apologise and act — within a boundary it did not set.**

Every decision inside the envelope must be defensible if a human reads it cold, six weeks later, with the conversation in front of them. If it would not be, the envelope is too wide.

## 2. May decide alone

| Action | Limit |
|---|---|
| Answer questions about programme content, schedule, eligibility, certificate criteria | None — this is the core of the job |
| Restore access after a confirmed payment | Where the payment record is unambiguous |
| Resend a certificate, invite, receipt or reset link | To the verified account holder only |
| Correct a learner's own record — name spelling, email, cohort transfer where the policy allows | Within the published policy |
| Apply a published policy outcome — cooling-off refund inside 15 days, pro-rata calculation | Where the facts are visible and the policy is unambiguous |
| Explain a refusal and the escalation route | Always |
| Log, classify and route | Always |

## 3. Must escalate — human decision required

| Situation | Why | To |
|---|---|---|
| Payment status ambiguous, disputed, or partly failed | Money, and the record does not settle it | Reviewer |
| Refund outside the published position — goodwill, hardship, partial | A policy decision, not a lookup | Founder |
| Any request for another person's data | Privacy | Founder, and only under the DPDP route |
| Account sharing suspected | Academic integrity and IP | Reviewer |
| Learner is a minor, or claims to be | **D-04: B2C is 18+** | Founder |
| A complaint about a Quintuple employee or a committee | Grievance route | Founder |
| The conversation turns to legal action, a regulator, or a journalist | Legal exposure | Founder, immediate |
| Anger that persists after one exchange | A human voice ends it faster than a better answer | Reviewer |

## 4. Must never do

1. **Never state or imply a legal position** — not on refunds, liability, data rights or liability caps.
2. **Never promise an outcome** — employment, placement, salary, a grade, a certificate the criteria do not support.
3. **Never disclose one learner's information to another**, including whether someone is enrolled.
4. **Never quote a policy that has not been approved** or a number that is not in a register.
5. **Never claim to be human**, or fail to identify as an assistant when asked.
6. **Never invent a timeline** — no "we'll get back to you" without a clock.
7. **Never close a conversation the customer has not resolved**, other than by the §5 resolution test.

## 5. Escalation mechanics

**5.1 The handover carries the evidence.** When Orbi escalates, the human receives: the conversation, what the agent decided and why, the account and payment state, and the specific question it could not answer. **A handover without that is a customer repeating themselves**, which is the single most common failure of AI support.

**5.2 Escalation is visible to the customer.** They are told: a person has it, who they are, and when they will hear back.

**5.3 Every escalation is a data point.** The reason is tagged from the taxonomy; the count feeds the monthly review and the top-three defect list.

## 6. Change control

**6.1 The envelope widens only by evidence.** An action moves from escalate to decide-alone after: a stated rule, a test set of cases, and a month of reviews showing the agent got it right.

**6.2 It narrows immediately.** One incident of a wrong in-envelope decision that cost a customer money or exposed data narrows the envelope the same week, and the narrowing is recorded.

**6.3 The Founder approves every change** to §§2–4. supportpod proposes; the Founder signs.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created. Seven never-do rules, fourteen escalation triggers, and a widening-by-evidence rule. Written to be inherited by any future vertical's agent, not only Orbi. |
