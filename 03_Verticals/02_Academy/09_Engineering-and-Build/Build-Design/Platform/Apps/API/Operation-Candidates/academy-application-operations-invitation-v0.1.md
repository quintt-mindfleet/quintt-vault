---
title: "Academy Application Operation Candidates — Organisation and invitation operations"
version: "0.1"
status: draft
---

# Organisation and invitation operations

**Logical owner(s):** Organisations / Entitlements. Sources: [[academy-logical-record-organisation-v0.1]]; [[academy-transaction-invitation-seat-v0.1]]; [[academy-logical-record-models-batch-approval-v1.0|D-581]] approves record models at working scope. Controlled source decisions and prior contract packs prevail.

| Candidate operation | Request facts (not a wire schema) | Trusted owner checks | Factual outcome / evidence | Important boundary |
|---|---|---|---|---|
| Check representative and seat capacity | Requested organisation and programme/seat selection; actor resolved independently. | Current verified organisation, representative authority, applicable payment/entitlements and available capacity. | Return permitted capacity/eligibility facts or a scoped pending/denied/unavailable outcome. | Pending verification is not verified; do not leak another organisation’s capacity or learner data. |
| Issue or queue invitation | Intended address, authorised organisation, programme selection and request reference. | Recheck issuing authority, verification, payment and seat reservation under the eventual concurrency design. | Record a distinct invitation and Academy issue/queue event; return factual issue status, not delivery confirmation. | The 168-hour clock starts at evidenced issue/queue; exact event source and early replacement remain open. |
| Accept invitation | Invitation reference and learner’s authenticated request; identity derived from trusted context. | Recipient/eligibility, current invitation, trusted decision time and seat; resolve accept/expire/cancel contention. | On valid acceptance record the seat outcome and applicable sponsored prepaid AG start; otherwise return the appropriate safe non-success. | Acceptance must be strictly before 168 elapsed hours; duplicate request cannot double allocate or restart a clock. |
| Cancel or reissue invitation | Invitation reference and action requested by a properly authorised representative. | Current organisation scope, invitation/reservation state and fresh checks for any new invitation. | Record factual cancellation/reservation outcome or create a separately evidenced new invitation after checks. | Failed email cannot silently reset an existing clock; exact early-replacement policy remains open. |

**Design boundary:** This is a logical application operation catalogue, not approved endpoint paths, HTTP verbs, field types, database schema or an access grant. Actor, resource, purpose and current policy must be independently enforced. Exact protocol, errors, operation ownership, idempotency, retention and evidence are open. Examples are unexecuted; no development, real data access or release is authorised.
