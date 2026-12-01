---
title: "Academy Source-to-Design Trace T02-01 — Founder-only senior appointments"
version: "0.1"
status: draft
---

# T02-01 — Founder-only senior appointments

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.1]]. **Existing design evidence:** [[academy-enforcement-delegation-v0.1|Delegation design]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`AppointSeniorRole` or `RevokeSeniorRole` proposes an exact target, role, scope and reason. Auth checks trusted caller and strong-auth evidence, then records a versioned grant/revocation and its audit intent as one attributable local change.

## Permission and data boundary
Only Founder may appoint or revoke Platform Super Admin or appoint/revoke Auditor under the source matrix; an ordinary administrator may not self-grant. Audit access is independently scoped.

## Failure and recovery design
Reject or hold if Founder identity, strong authentication, target or required audit evidence is unavailable; replay must not create another grant. Do not make a human title alone a policy allow.

## Verification example — unexecuted
A Super Admin attempts to appoint a second Super Admin: deny without a new grant. Founder action with a missing required authentication check also cannot commit.

## Remaining dependencies
Strong-auth implementation, evidence retention, emergency recovery and audit durability remain unselected.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
