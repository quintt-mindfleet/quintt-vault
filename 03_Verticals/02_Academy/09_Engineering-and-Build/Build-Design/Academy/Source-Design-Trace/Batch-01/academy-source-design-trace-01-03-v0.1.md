---
title: "Academy Source-to-Design Trace T01-03 — Add and verify a secondary address"
version: "0.1"
status: draft
---

# T01-03 — Add and verify a secondary address

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2.3–2.4 item 1]]. **Existing design evidence:** [[academy-communication-delivery-account-v0.1|Account notice handoff]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`BeginSecondaryAddition` requires proof sent to active A; after valid A proof, create a pending B association and send B its own verification. For B2B, record the applicable organisation approval separately. B becomes verified only after its own valid proof.

## Permission and data boundary
Authenticated account and proof scopes are distinct; organisation approval is checked when applicable. A submitted email, successful dispatch or client assertion alone grants no access.

## Failure and recovery design
Reject exceeding two addresses or another account’s address without exposing ownership; missing A proof, B proof or B2B approval leaves B inactive/unverified.

## Verification example — unexecuted
Attempt B verification with B’s code but absent A proof, then replay a used proof: neither creates an unapproved association.

## Remaining dependencies
Reservation for pending/never-verified addresses, proof lifetime, provider and exact evidence retention remain open.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
