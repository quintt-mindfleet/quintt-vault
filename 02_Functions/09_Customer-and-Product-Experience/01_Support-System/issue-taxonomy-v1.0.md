---
title: "Issue Taxonomy"
type: standard
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 180d
review_owner: supportpod
last_reviewed: 2026-12-26
review_triggers: [volume-change, product-launch, incident]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [supportpod, masterpod]
related:
  - "[[metrics-instrument-v1.0]]"
  - "[[human-review-and-qa-loop-v1.0]]"
cadence: "reviewed half-yearly"
measure: "unclassified conversations below 5%"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/01_Support-System/issue-taxonomy-v1.0.md"
tags: [cx, support, taxonomy, ontology]
---

# Issue Taxonomy

**Nine categories, one page.** Without this, support produces anecdotes. With it, support produces the sentence that changes a product: *"42% of this month's conversations were assessment access, and that is a defect, not a support problem."*

---

## Operating Card

| | |
|---|---|
| **Owner** | supportpod |
| **Trigger** | Every conversation at close |
| **Inputs** | The conversation |
| **Output** | One primary category, plus secondary tags |
| **Cadence** | Continuous; reviewed half-yearly |
| **Measure** | Unclassified share below 5% |

## 1. The categories

Every conversation gets **exactly one primary** category and any number of secondary tags.

| # | Category | What it covers | Typical owner |
|---|---|---|---|
| **C1** | **Access and accounts** | Login, password, invitation, cohort assignment, locked module, shared-account suspicion | Engineering / Orbi |
| **C2** | **Payment and refunds** | Failed payment, duplicate charge, refund status, invoice, GST question | 05 / Founder |
| **C3** | **Content and curriculum** | Lesson unavailable, material unclear, wrong version, missing resource | Academy |
| **C4** | **Assessment and certification** | Submission, grading, rubric question, certificate not issued, verification | Academy |
| **C5** | **Platform defect** | Broken feature, error, slowness, something that used to work | Engineering |
| **C6** | **Policy and eligibility** | Refund eligibility, transfer, cooling-off, age rule, institutional scope | 08 / Founder |
| **C7** | **Data and privacy** | Access, correction, erasure, consent, a request under the DPDP route | 08 |
| **C8** | **Complaint and conduct** | A grievance about service, a person, or the committee | Founder |
| **C9** | **Feedback and suggestion** | Not a problem — an idea, a request, praise | Product / cmopod |

**1.1 Why nine and not fifty.** A taxonomy earns its keep by being used consistently. Fifty categories produce four that get 90% of the tags and forty-six that get guessed. **Widening it is a later decision, made on evidence of volume, not on imagination.**

## 2. Secondary tags

Applied on top of the primary: **severity** (P1–P4) · **channel** · **cohort or institutional client** · **first contact or follow-up** · **resolved by agent or human** · **escalated or not** · **overturned or not**.

## 3. Classification rules

1. **Classify what the customer needed, not what they said.** "I can't log in" that turns out to be a payment failure is **C2**.
2. **One primary only.** A conversation that spans two is classified by what blocked the customer.
3. **If nothing fits, tag `unclassified` and flag it.** A rising unclassified share means the taxonomy is wrong, not the customer.
4. **Never reclassify to make a report look better.** The taxonomy's value is that it is honest.

## 4. What the taxonomy produces

| Output | Cadence | Consumer |
|---|---|---|
| Volume by category | Monthly | Founder, Engineering |
| **Top three defects** | Monthly, with evidence | Engineering |
| Category growth | Quarterly | Product, Academy |
| Unclassified share | Monthly — a health check on the taxonomy itself | supportpod |

## 5. The sentence this exists to enable

A monthly report should be able to say, in one line, what hurt most this month — and what would have prevented it. If the taxonomy cannot produce that sentence, it is a labelling exercise, not a system.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created. Nine categories, one primary, secondary tags, and the rule that Volume Advisory beats taxonomy completeness. |
