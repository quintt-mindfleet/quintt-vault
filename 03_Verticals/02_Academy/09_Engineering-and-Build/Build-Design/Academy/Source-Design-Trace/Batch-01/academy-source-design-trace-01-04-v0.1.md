---
title: "Academy Source-to-Design Trace T01-04 — Secondary expiration and renewal"
version: "0.1"
status: draft
---

# T01-04 — Secondary expiration and renewal

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2.4 items 2–4]]. **Existing design evidence:** [[academy-communication-delivery-account-v0.1|Account notice handoff]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
Track qualifying use and verification status of inactive secondary B; apply 30-day unused direction, an in-app reminder five days before expiry retained until re-verification, and expiry notice to active A. Within the approved 15-day post-expiry period B can receive direct renewal verification; afterward use A first.

## Permission and data boundary
A direct message to B is limited to the approved renewal purpose and eligibility; the grace period does not make expired B verified or eligible for recovery.

## Failure and recovery design
If time evidence or eligibility is unknown, hold renewal; no verification merely because a notification was sent. Do not quietly extend the 30-day period.

## Verification example — unexecuted
At an unambiguous point within the 15-day renewal period, B may receive a renewal challenge but cannot recover until actually reverified.

## Remaining dependencies
Exact qualifying events, time boundary, clock, reminder implementation and notification capacity require design/approval.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
