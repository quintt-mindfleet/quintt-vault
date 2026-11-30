---
title: "Academy Detailed Build Design — 2. Organisation, seat and invitation operations"
version: "0.1"
status: draft
---

# 2. Organisation, seat and invitation operations

> **Working detailed design, not implementation authority.** Source requirements and controlled decisions take precedence. Candidate records, operations and checks are not final physical schema, approved technical protocols or executed tests; genuine open choices remain open.

**Source inputs:** [[academy-organisation-seat-invitation-lifecycle-v1.5]], [[academy-contract-design-organisation-payment-v1.6]], [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0]].

### Design records and authorities
Organisation owns relationship, authorised assignment of existing roles, invitation and seat reservation. Candidate records: organisation verification decision and evidence; member/account relationship; seat capacity and allocation; invitation identity, address reference, selected programmes, issue/queue timestamp, expiry, state and reservation reference. Payment approval and selected programme access are independently checked. Do not create a blanket employee-manager access hierarchy or a new coordinator role beyond existing permitted delegation.

### Operation and state table
| Operation | Preconditions | Local effect / output |
|---|---|---|
| Submit verification | Authenticated registrant, applicable evidence | Pending verification; 24-working-hour target uses approved calendar once defined; never auto-verified on timeout. |
| Issue invitation | Verified org and representative; owner/admin or specifically delegated coordinator; eligible address, applicable payment approval, seat and entitlements | Within one protected local transaction claim a seat and record issuance/queue at trusted instant; expiry = issue + 168 elapsed hours; record notification intent separately. |
| Accept invitation | Eligible invited learner, valid separate B2B account; current instant strictly before expiry | Conditional transition from eligible pending state to accepted and allocation; record sponsored AG acceptance anchor. No B2C history transfer. |
| Cancel/expire | Authorised cancellation or trusted expiry time | Conditional pending → cancelled/expired; release unaccepted reservation once. A delivery failure doesn't reset or extend time. |
| Issue new invitation | Actor and current conditions rechecked | New invitation, new issue timestamp and reservation subject to existing rules; do not silently reset the old invitation. |

Acceptance competes with expiry/cancellation and last-seat allocation under a transaction/lock or equivalent invariant; each event remains traceable. Email dispatch, payment and data transactions are not atomic together. Candidate checks: exact 167:59:59.999 versus 168h, concurrent acceptance/expiry, two last-seat issues, expired retry, queued but undelivered email, unverified organisation and duplicate requests. Unexecuted. Open: safe early replacement/cancellation specifics, email and verification evidence, calendars, precise UI and notification channels.

## Delivery handoff

Complete operation-to-record, policy, error, test and authorised human trace in the Tech PMO; resolve open choices before the affected approved build step. Apply change control to an approved decision or sequence. No code, environment, test, production data or release is authorised here.
