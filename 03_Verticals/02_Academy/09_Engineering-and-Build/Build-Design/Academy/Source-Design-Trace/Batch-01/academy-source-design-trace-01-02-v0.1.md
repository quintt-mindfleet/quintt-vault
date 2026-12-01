---
title: "Academy Source-to-Design Trace T01-02 — Two addresses and active delivery"
version: "0.1"
status: draft
---

# T01-02 — Two addresses and active delivery

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2.3]]. **Existing design evidence:** [[academy-auth-detail-batch-v0.1|Auth detail]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`SwitchActiveAddress` verifies a secure current account session and a currently verified associated address, then changes exactly one active address; retain at most two associations. Ordinary Academy messages resolve the current active address at send time.

## Permission and data boundary
Only the account holder with the required secure session may toggle verified associated addresses; an organisation’s B2B approval and existing address restrictions continue to apply.

## Failure and recovery design
Do not toggle to an unverified or expired address, or infer a new verification code is needed for each ordinary verified switch. A delayed message rechecks recipient and purpose.

## Verification example — unexecuted
Two simultaneous switches leave one active address; after a switch a queued ordinary notice does not blindly target the former active address.

## Remaining dependencies
Session assurance, race/transaction method and precise inactivity timing remain open.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
