---
title: "Academy Source-to-Design Trace T01-05 — Recovery via verified secondary"
version: "0.1"
status: draft
---

# T01-05 — Recovery via verified secondary

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2.5]]. **Existing design evidence:** [[academy-auth-detail-recovery-v0.1|Recovery detail]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
When A is inaccessible, `RecoverViaSecondary` sends a recovery code only to an already verified and unexpired associated B; after proof, establish a secure session and activate B. Additional B verification is required to remove A; adding C follows normal rules.

## Permission and data boundary
Recovery is bound to the independently proven account and B; support/persona cannot waive proof or obtain access from claimed identity.

## Failure and recovery design
No eligible accessible verified email: direct to the relevant email provider or organisation; do not introduce a support override or disclose whether an address is registered.

## Verification example — unexecuted
Verified B can receive a recovery challenge; expired B or dispatch without proof cannot create a session.

## Remaining dependencies
Proof mechanism, lifetime, secure session and address-release retention are unselected.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
