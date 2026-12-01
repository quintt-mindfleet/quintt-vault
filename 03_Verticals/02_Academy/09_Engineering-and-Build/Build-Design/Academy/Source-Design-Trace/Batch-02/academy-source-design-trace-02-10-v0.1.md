---
title: "Academy Source-to-Design Trace T02-10 — Case-specific programme extension"
version: "0.1"
status: draft
---

# T02-10 — Case-specific programme extension

**Controlled source:** [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549 exceptional access extension]]. **Existing design evidence:** [[academy-communication-delivery-learning-v0.1|Extension notice handoff]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`DecideExtension` records affected account/programme, request, decision, authorised actor, reason and any verified new access expiry; it leaves the original expiry available for the original credit rule.

## Permission and data boundary
Only Founder or Platform Super Admin may approve a special access extension individually. A request, persona recommendation or routine credit does not grant an extension.

## Failure and recovery design
A missing approval or uncertain expiry remains pending; no automatic renewal, charge or other programme extension. Disclosure to sponsor/support requires independent authority.

## Verification example — unexecuted
Operations Admin attempts to approve an extension: deny. Approved FDE-only extension does not move AG expiry or automatically extend the original credit expiry.

## Remaining dependencies
Duration, approved conditions, notification and technical implementation remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
