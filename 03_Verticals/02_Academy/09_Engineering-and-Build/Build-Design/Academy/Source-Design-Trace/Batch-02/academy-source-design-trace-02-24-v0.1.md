---
title: "Academy Source-to-Design Trace T02-24 — Sensitive human support exception"
version: "0.1"
status: draft
---

# T02-24 — Sensitive human support exception

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §§4.2 and 8 sensitive support]]. **Existing design evidence:** [[academy-enforcement-support-audit-v0.1|Support and audit enforcement]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`RequestSensitiveSupportAccess` identifies specific learner/case, purpose, data scope, requesting human, approved basis, reason, bounded duration and required audit evidence. Resolve the existing learner-approval default or a separately controlled exceptional ground before access.

## Permission and data boundary
Specifically authorised Quintuple approval and minimum necessary access are required. Support ticket, administrator status or a human exception does not create a persona grant or access to other organisations.

## Failure and recovery design
Missing approval, basis, notice/exception condition or trace keeps protected access unavailable and routes to an authorised human; no fallback to bulk private-chat access.

## Verification example — unexecuted
Support has a ticket but no learner approval or authorised exception: no private tutor conversation is disclosed.

## Remaining dependencies
Precise exception grounds, notice, lawful basis, retention and emergency workflow need qualified policy/legal review.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
