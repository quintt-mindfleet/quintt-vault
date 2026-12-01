---
title: "Academy Source-to-Design Trace T02-05 — Duplicate invitation address privacy"
version: "0.1"
status: draft
---

# T02-05 — Duplicate invitation address privacy

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §5 item 2]]. **Existing design evidence:** [[academy-application-operations-invitation-v0.1|Invitation operations]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
Before issuing, Organisations checks the intended address against associated Academy addresses and active invitation reservations using an internally trusted identity query, then conditionally reserves capacity and creates the invite.

## Permission and data boundary
Reject an address already associated with an Academy account, including inactive verified or expired-but-still-associated secondary addresses, and prevent duplicate pending invitations. The issuer sees only safe need-for-a-new-email information.

## Failure and recovery design
Uncertain identity check means no invitation or seat reservation; do not disclose whether the existing account is personal, another organisation or an inactive secondary. Concurrent checks require a protected uniqueness mechanism.

## Verification example — unexecuted
An expired secondary remains associated with an account: a new invite for that address is rejected without identifying the account.

## Remaining dependencies
Exact pending/never-verified address reservation, release, and physical uniqueness strategy remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
