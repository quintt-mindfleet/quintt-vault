---
title: "Academy Cross-Domain Walkthrough — Paid FQP, deliberate initiation and leap anniversary"
version: "0.1"
status: draft
---

# Paid FQP, deliberate initiation and leap anniversary

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Illustrative design walkthrough, not an executed test.** Names, dates and events are synthetic assumptions, not real users or transactions. Sources: [[academy-lifecycle-programme-clocks-v0.1]]; [[academy-lifecycle-assessment-qualification-v0.1]]; [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]] approves source-family drafts at working scope only. Existing controlled decisions prevail.

**Fictional setup:** A learner purchases an eligible paid FQP. Required eligibility is confirmed before the learner deliberately starts on 29 February 2028 at 14:15 UTC. The specific FQP and faculty, assessor or combined role pathway are recorded for the example.

| Step | Expected result under existing rules | Evidence / boundary |
|---|---|---|
| Purchase and eligibility | Payment and confirmed eligibility are recorded separately. | Paid purchase alone is not the FQP start; AG and experienced-entry FDE eligibility are distinct. |
| Start | The deliberate eligible initiation anchors the paid year at 29 February 2028 14:15 UTC. | Record actor, source and trusted event; this rule applies to direct and sponsored paid FQP. |
| Anniversary | The same-time non-leap anniversary is 28 February 2029 at 14:15 UTC. | Exact stored time and correction rules remain to be designed. |
| Removal and credit | If a formal removal produces eligible credit, it is restricted to the same FQP and original role pathway, retaining the original programme expiry. | Do not infer credit band without evidence of completed weighted units; pre-start FQP expiry remains open. |

**Design questions:** complimentary timing, proof of deliberate start and role-specific eligibility evidence remain open. **Affected tasks:** DT-07, DT-11, DT-13, DT-14.

## Boundary

This selected example does not establish full-scope or atomic-clause coverage, approve open decisions, choose technology or authorise data ingestion, development, test execution or release. Actual test fixtures, expected outcomes, ownership and evidence must be separately completed and approved.
