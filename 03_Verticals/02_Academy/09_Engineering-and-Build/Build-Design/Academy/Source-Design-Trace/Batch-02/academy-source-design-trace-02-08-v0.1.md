---
title: "Academy Source-to-Design Trace T02-08 — Remove one programme versus final seat"
version: "0.1"
status: draft
---

# T02-08 — Remove one programme versus final seat

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §5 item 3]]. **Existing design evidence:** [[academy-lifecycle-removal-credit-v0.1|Removal lifecycle]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`RemoveProgrammeEntitlement` identifies organisation, learner seat and exact programme, validates formal removal, records scoped removal and hands the relevant progress snapshot to Entitlements. Seat allocation ends when its last entitlement is removed.

## Permission and data boundary
Owner/admin authority and programme scope are independently checked; AG-only removal assesses AG credit while FDE remains active as stated by the source. A remaining entitlement is not transferred to another learner automatically.

## Failure and recovery design
Duplicate or competing removal must not release the seat twice or issue duplicate credit. If snapshot unavailable, preserve removal and credit determination status separately without fabricating a result.

## Verification example — unexecuted
For a seat with AG and FDE, removing AG assesses AG credit and retains the seat with FDE; removing the last entitlement later releases the allocation.

## Remaining dependencies
Concurrency, progress cutoff/corrections, entitlement transitions and applicable legal/contract effects remain to be implemented and reviewed.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
