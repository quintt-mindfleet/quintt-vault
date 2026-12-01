---
title: "Academy Logical Record and Operation Contract — Organisation, seat and invitation facts"
version: "0.1"
status: draft
---

# Organisation, seat and invitation facts

**Items:** BD-M05, BD-F01. Source: [[academy-logical-record-organisation-v0.1]], related controlled authorities and later amendments. These are candidate logical data/operation requirements, not physical schema, wire protocol, access grants or development authority. Retention, nullability, field types and exact representations remain open.

## Record families and invariants

| Fact | Minimum logical information | Owner / rule |
|---|---|---|
| Organisation verification | organisation, submitted evidence reference, reviewer/decision/time when known | Organisations; pending is not verified and 24 working hours is a target, not automatic approval. |
| Seat capacity | organisation, programme/seat entitlement reference, eligible capacity and version | Organisations; payment and programme scope independently verified. |
| Reservation/allocation | seat or capacity unit, invitation, state, learner account if allocated | Organisations; a seat may include multiple programme entitlements; do not assume one programme per seat. |
| Invitation | unique invitation, recipient reference, scope, reservation reference, issue/queue time, expiry and status | Organisations; expiry is issue/queue plus 168 elapsed hours. |
| Acceptance | invitation, eligible account, decision time and resulting allocation reference | Organisations; sponsored prepaid AG start consumes this acceptance evidence. |

## Operations and recovery

**Issue.** Authorised verified representative requests recipient and eligible programme selection. In one local transaction check current verification, payment/capacity and permission, claim capacity, create an invitation and persist notification intent with the same trusted issue/queue instant. Email dispatch happens separately. Cancellation or expiry releases only an unaccepted reservation; a new invitation is a new record and fresh checks.

**Accept.** Recheck recipient, separate B2B account, current conditions and trusted time. Use a conditional pending-state transition to accepted only strictly before the expiry; competing expiry/cancellation cannot also succeed. Persist allocation and an event/outbox reference in the same owner transaction. A replay yields the recorded outcome; an event consumer independently verifies source and handles duplicate delivery. Organisation authority does not expose private learner data. Unexecuted: 168-hour boundary, competing acceptance/expiry, last capacity race, email bounce and reissue. Open: early replacement, seat adjustment, trusted time precision and reservation model.
