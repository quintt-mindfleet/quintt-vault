---
title: "Academy Source-to-Design Trace T02-09 — Suspension and restoration without clock pause"
version: "0.1"
status: draft
---

# T02-09 — Suspension and restoration without clock pause

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §5 item 5]]. **Existing design evidence:** [[academy-calculation-removal-v0.1|Removal calculation]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`SuspendAccess` and `RestoreAccess` record actor, programme scope, reason and effective state under the applicable organisation or Quintuple support route; Entitlements continues using the existing programme expiry unless separately approved extension exists.

## Permission and data boundary
Only the authorised organisation owner/admin or Quintuple through controlled support may restore within scope. Suspension alone is not formal removal, credit calculation or automatic expiry pause.

## Failure and recovery design
Unknown actor or competing revocation prevents restoration until resolved; do not silently reset the year or grant credit merely because suspension started.

## Verification example — unexecuted
A learner suspended for ten days and restored still has the original programme expiry, absent a separately approved extension; no credit is issued for suspension.

## Remaining dependencies
Exact suspension reason/appeal, exception notice and transactional implementation remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
