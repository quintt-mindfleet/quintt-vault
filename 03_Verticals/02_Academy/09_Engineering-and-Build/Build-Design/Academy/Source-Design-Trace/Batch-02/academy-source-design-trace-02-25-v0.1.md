---
title: "Academy Source-to-Design Trace T02-25 — Audit access and lifecycle"
version: "0.1"
status: draft
---

# T02-25 — Audit access and lifecycle

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §§4.1 and 8]]; [[academy-persona-foundation-architecture-v1.0|Persona foundation §6 trace]]. **Existing design evidence:** [[academy-data-lifecycle-batch-v0.1|Data lifecycle designs]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`WriteAuditEvent` records the relevant actor, operation, scoped resource, time, decision and reason where appropriate, using minimised references. `ReadAuditEvidence` independently checks reviewer purpose and records the read; personas cannot silently alter/delete their own traces.

## Permission and data boundary
No ordinary role modifies audit history. An Auditor reads only approved evidence and cannot infer permission to the underlying private content; statutory deletion and hold are governed separately.

## Failure and recovery design
Required trace unavailable blocks the affected interaction when required; do not replace the audit failure with unrecorded privileged access. No indefinite storage claim.

## Verification example — unexecuted
A persona attempts to remove its own denial event, and an Auditor requests unrelated raw private chat: both are denied absent separate lawful authority.

## Remaining dependencies
Trace durability, retention/hold, authorised lawful disposal, access evidence and operational response require privacy/legal and technical review.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
