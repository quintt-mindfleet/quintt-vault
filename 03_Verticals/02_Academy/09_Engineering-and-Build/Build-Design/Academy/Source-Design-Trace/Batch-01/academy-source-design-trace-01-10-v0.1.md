---
title: "Academy Source-to-Design Trace T01-10 — Invitation acceptance at 168 hours"
version: "0.1"
status: draft
---

# T01-10 — Invitation acceptance at 168 hours

**Controlled source:** [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549 invitation acceptance boundary]]. **Existing design evidence:** [[academy-calculation-invitation-v0.1|Invitation calculation]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`AcceptInvitation` compares the trusted decision instant with the Academy issue/queue instant plus exactly 168 elapsed hours and conditionally transitions a still-pending invitation and reservation.

## Permission and data boundary
Only the eligible invited learner with independently valid organisation/account and programme context can accept. Acceptance before, not at, expiry is valid.

## Failure and recovery design
Acceptance, expiry and cancellation contend for one invitation; return the committed result on permitted replay. At or after expiry do not allocate or start sponsored AG.

## Verification example — unexecuted
Issue 1 May 10:00 UTC: expiry 8 May 10:00 UTC; acceptance one second before may succeed if otherwise eligible, exactly at expiry cannot.

## Remaining dependencies
Trusted clock precision, cancellation semantics and provider failure operations require design.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
