---
title: "Academy Data Design — 02 — Organisation, seat and invitation"
version: "0.1"
status: draft
---

# 02 — Organisation, seat and invitation: record and integrity design

> **Working logical design, not DDL or implementation approval.** Builds on [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] and authoritative sources. Record names/fields are candidate concepts; R means required for the stated record or state, C means conditional—not a database nullability decision. No tests have been executed.

**Source inputs:** [[academy-data-design-entitlement-payment-v1.5]], [[academy-build-contract-organisation-invitation-v0.1]], [[academy-organisation-seat-invitation-lifecycle-v1.5]].

| Candidate record | Minimum logical facts | Scope and integrity |
|---|---|---|
| Organisation verification | organisation_ref R; evidence_ref C; requester_ref R; reviewer_ref C; state R; decision_at C | Only authorised verification decision establishes verified status; 24-working-hour target does not automatically approve; calendar remains open. |
| Seat capacity and allocation | organisation_ref R; seat_ref R; allocation_state R; subject_ref C | One learner seat may contain selected programme entitlements; scope actor to organisation and preserve other active entitlement when one programme ends. |
| Invitation | invitation_ref R; organisation_ref R; address_ref R; programme_selection R; issue_queue_at R once issued; expiry_at R once issued; state R | Expiry is issue/queue +168 elapsed hours and acceptance is invalid at or after expiry. If issue event is not verified, do not fabricate a timestamp. |
| Reservation and communication intent | reservation_ref R; invitation_ref R; seat_ref R; event_ref R; delivery_evidence_ref C | Issued invitation and local reservation must not oversubscribe capacity. Dispatch intent is not provider delivery; delivery failure cannot silently reset the clock. |

## Transaction, policy and lifecycle

At issuance verify current representative authority, organisation verification, applicable payment approval, selected entitlements and available seat. Use conditional state transition or suitable lock so accept, expiry and cancellation cannot all win, and release a pending reservation at most once. Delivery is an external boundary. A new invitation requires fresh checks; pre-expiry replacement specifics remain open.

## Candidate checks and decisions

Test simultaneous last-seat issue, accept exactly at 168h, accept/expire race, duplicate release, undelivered mail and wrong organisation. Unexecuted. Open: trustworthy queue event source, early replacement, exact database constraints and retention.

Apply the [[academy-build-postgres-ownership-enforcement-v0.1|cross-domain PostgreSQL ownership and enforcement draft]] and [[academy-build-policy-resource-boundary-matrix-v0.1|policy matrix]] with locked sources. Specific types, key design, SQL/RLS, physical isolation, deployment and release require separately approved design and verification.
