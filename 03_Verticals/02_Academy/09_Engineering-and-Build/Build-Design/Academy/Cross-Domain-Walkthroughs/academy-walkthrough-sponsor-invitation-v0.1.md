---
title: "Academy Cross-Domain Walkthrough — Sponsored purchase and an expiring invitation"
version: "0.1"
status: draft
---

# Sponsored purchase and an expiring invitation

**Illustrative design walkthrough, not an executed test.** Names, dates and events are synthetic assumptions, not real users or transactions. Sources: [[academy-lifecycle-payment-invitation-v0.1]]; [[academy-persona-source-commerce-entitlement-v0.1]]; [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]] approves source-family drafts at working scope only. Existing controlled decisions prevail.

**Fictional setup:** A verified organisation representative purchases one sponsored AG seat. An authenticated payment is verified. An Academy invitation is queued at 09:00 UTC on 1 March 2027; the email arrives much later. The learner has not accepted it yet.

| Step | Expected result under existing rules | Evidence / boundary |
|---|---|---|
| Queue | The clock starts at the evidenced Academy queue/issue event, not email delivery. | Capture actor, organisation, programme, seat, invitation ID and trusted issue/queue time; delivery remains a separate event. |
| Before expiry | At 08:59 UTC on 8 March, acceptance is within 168 elapsed hours, subject to current identity, eligibility and seat checks. | On valid sponsored prepaid AG acceptance the learner’s AG year starts; actual acceptance and its time need verified evidence. |
| At expiry | At 09:00 UTC on 8 March, the invitation is expired, so acceptance must not succeed. | A new invitation requires fresh applicable checks and a new evidenced issue/queue event; do not silently reset the original. |
| Uncertainty | If delivery fails or payment outcome is unknown, neither implies a new invitation clock or a second charge. | Reconcile verified payment/provider outcomes and explain uncertainty. |

**Design questions:** authoritative queue evidence, seat-accept/expire atomicity and notification templates remain open. **Affected tasks:** DT-05, DT-06, DT-07, DT-08, DT-16.

## Boundary

This selected example does not establish full-scope or atomic-clause coverage, approve open decisions, choose technology or authorise data ingestion, development, test execution or release. Actual test fixtures, expected outcomes, ownership and evidence must be separately completed and approved.
