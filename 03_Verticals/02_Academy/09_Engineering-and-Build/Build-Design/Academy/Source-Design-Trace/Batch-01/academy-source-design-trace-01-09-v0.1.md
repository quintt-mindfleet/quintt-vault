---
title: "Academy Source-to-Design Trace T01-09 — Invitation issue and capacity reservation"
version: "0.1"
status: draft
---

# T01-09 — Invitation issue and capacity reservation

**Controlled source:** [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547 invitation rule]]; [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549 invitation clauses]]. **Existing design evidence:** [[academy-calculation-invitation-v0.1|Invitation calculation]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`IssueInvitation` verifies authorised issuer, verified organisation, relevant payment/entitlement, recipient and available capacity; in one conditional owner transaction reserve one seat, record a new invitation, Academy issue/queue instant and notice intent.

## Permission and data boundary
Organisation scope and current authority are required; one reservation may carry multiple eligible programme entitlements but is not itself study access.

## Failure and recovery design
On concurrent last-seat issues only a valid winning reservation commits. Provider failure neither proves delivery nor resets expiry; new invitation needs fresh checks.

## Verification example — unexecuted
With one remaining seat, two concurrent issue requests commit at most one reservation; a delivery timeout leaves its original 168-hour clock unchanged.

## Remaining dependencies
Early cancellation/replacement, notification provider and precise concurrency implementation remain open.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
