---
title: "Academy Source-to-Design Trace T01-25 — Delivery state is not business state"
version: "0.1"
status: draft
---

# T01-25 — Delivery state is not business state

**Controlled source:** [[academy-communications-business-event-review-bulk-v1.0|D-551 communications business-event requirements]]; [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549 invitation-delivery rule]]. **Existing design evidence:** [[academy-communication-delivery-contract-v0.1|Delivery contract]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
Commit a minimal domain event and intent, independently select permitted recipient and recheck state/authority before dispatch. Track intent, attempt, provider acceptance, confirmed delivery/failure and unknown outcome separately.

## Permission and data boundary
Communications cannot grant entitlement, verify payment, approve review or reset an invitation; recipient access is scoped to the specific purpose and current policy.

## Failure and recovery design
A crash after provider acceptance but before local confirmation is unknown: reconcile before an unsafe repeat, rather than promising exactly-once delivery or inventing delivery.

## Verification example — unexecuted
The provider accepts an invitation message but callback is lost; no clock restart or second invitation is created merely by retrying the notice.

## Remaining dependencies
Provider idempotency/terms, channel, templates, retention and operations remain unselected.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
