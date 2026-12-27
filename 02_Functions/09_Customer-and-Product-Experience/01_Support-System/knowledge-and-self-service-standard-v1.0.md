---
title: "Knowledge and Self-Service Standard"
type: standard
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 90d
review_owner: supportpod
last_reviewed: 2026-12-26
review_triggers: [launch, kb-gap-pattern, policy-change]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [supportpod, masterpod]
related:
  - "[[orbi-support-envelope-v1.0]]"
  - "[[human-review-and-qa-loop-v1.0]]"
  - "[[issue-taxonomy-v1.0]]"
cadence: "articles reviewed quarterly; gaps closed weekly"
measure: "KB answers that were wrong or missing, per week"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/01_Support-System/knowledge-and-self-service-standard-v1.0.md"
tags: [cx, knowledge, kb, self-service, orbi]
---

# Knowledge and Self-Service Standard

**The KB is Orbi's memory, and it is the whole reason one operator can serve a hundred learners.** An agent with a thin KB does not fail politely — it invents, confidently.

This is the governance document for that memory. **Nothing in the KB is true unless a human put it there from an approved source.**

## Operating Card

| | |
|---|---|
| **Owner** | supportpod |
| **Trigger** | Any review finding a wrong or missing answer; any policy, price or curriculum change |
| **Inputs** | Review outcomes, escalation reasons, unclassified conversations, approved policy |
| **Output** | Articles, macros, and a KB that answers correctly the first time |
| **Cadence** | Gaps closed weekly; every article reviewed quarterly |
| **Measure** | Answers that were wrong or missing, per week — falling |

---

## 1. The hierarchy of truth

| Source | Authority | May the KB copy it |
|---|---|---|
| **A register or ratified document** (price, policy, cap table, decisions) | Canonical | Yes, verbatim |
| **The Academy curriculum and programme pages** | Canonical for content | Yes |
| **An approved policy in 08** | Canonical for legal position | Yes, but the article must not interpret it |
| **A support article** | Derived | It is what Orbi says — it is never itself the source |
| **A conversation, a guess, a memory, another company's FAQ** | None | **Never** |

**1.1 The rule that prevents the worst failure:** if the answer is not in a canonical source, the agent does not answer it — it escalates and an article is written. **A confident wrong answer costs more than an escalation.**

## 2. Article shape

Every article, one page maximum:

| Field | Requirement |
|---|---|
| **Title** | The learner's words, not ours — "I paid but can't open Module 3", not "Entitlement provisioning exception" |
| **Answer first** | The answer in the first two sentences; context afterwards |
| **Steps** | Numbered, each a single action |
| **If that didn't work** | The escalation route, with the clock |
| **Source** | The canonical document this was derived from |
| **Owner and review date** | A named person and a date |

**2.1 No article without a source and an owner.** An orphan article is a rumour with formatting.

## 3. The macro library

**The twenty intents that will cover most of the volume.** Macros are the agent's prepared answers, written once and reviewed like articles.

| Group | Intents |
|---|---|
| **Access** | Cannot log in · password reset · invitation not received · module locked · wrong cohort |
| **Payment** | Payment failed · paid twice · receipt needed · refund status · GST invoice |
| **Content** | Lesson not loading · resource missing · which version am I on |
| **Assessment** | Submission failed · result not published · rubric question · certificate not issued |
| **Policy** | Refund eligibility · transfer request · cooling-off · age rule |

**3.1 Reviewed monthly against actual volume.** An intent that never occurs is deleted; a new intent that appears twenty times gets a macro that week.

## 4. Freshness

| Age | Action |
|---|---|
| Under 90 days | Healthy |
| 90–180 days | Review due |
| **Over 180 days unreviewed** | **Flagged stale, and Orbi must not cite it without checking** — a stale article is worse than a missing one, because it is confidently wrong |
| After any policy or price change | **Every affected article updated the same day**, before the change goes live |

**4.1 The change-day rule.** A price change with a stale FAQ is a refund dispute waiting. Policy changes and their articles ship together, or the policy does not ship.

## 5. Self-service surfaces

| Surface | What it is | Owner |
|---|---|---|
| **Orbi** | Conversational answers, the primary surface | Academy, governed by this document |
| **Help pages on the site** | The top twenty articles, public and indexable | supportpod |
| **In-product help** | Contextual, next to the thing it explains | 03 |
| **Email templates** | Transactional, plain, no marketing | supportpod |

**5.1 Public help pages are also marketing.** Someone deciding whether to buy reads the refund FAQ before the sales page. Write them for that reader.

## 6. Deflection, correctly understood

**6.1 Deflection is not a target.** Chasing it produces agents that wear people down until they give up — and a metric that looks excellent while the customer leaves.

**6.2 The measure is:** answers that were wrong or missing, per week. An agent that answers everything, correctly, and escalates the genuinely hard cases is doing the job.

**6.3 The gap signal:** ten escalations with the same reason in a month is not an escalation problem — it is a missing article, and it is closed in the same week it is noticed.

## 7. What never goes in the KB

1. **Personal data of any learner** — not names, not emails, not examples that could identify someone.
2. **Unapproved policy or draft pricing.**
3. **Legal interpretations.** Article states the policy; 08 owns what it means.
4. **Internal cost, margin or cap-table information.**
5. **Promises about outcomes** — placement, salary, employment.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created. Hierarchy of truth, article shape, twenty-intent macro library, the 180-day staleness rule, the change-day rule, and deflection explicitly refused as a target. |
