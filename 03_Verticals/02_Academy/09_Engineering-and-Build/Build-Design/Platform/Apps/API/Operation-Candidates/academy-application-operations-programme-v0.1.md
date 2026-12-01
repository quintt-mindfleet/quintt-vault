---
title: "Academy Application Operation Candidates — Eligibility and programme-clock operations"
version: "0.1"
status: draft
---

# Eligibility and programme-clock operations

**Logical owner(s):** Entitlements / Assessment. Sources: [[academy-logical-record-programme-v0.1]]; [[academy-handoff-completion-eligibility-v0.1]]; [[academy-logical-record-models-batch-approval-v1.0|D-581]] approves record models at working scope. Controlled source decisions and prior contract packs prevail.

| Candidate operation | Request facts (not a wire schema) | Trusted owner checks | Factual outcome / evidence | Important boundary |
|---|---|---|---|---|
| Evaluate programme eligibility | Authenticated learner, active account/programme context and requested route. | Authoritative prerequisites, verified purchase/sponsorship and relevant completion or FQP evidence. | Return eligible, prerequisite incomplete, evidence pending or unavailable as supported by the owner. | Do not default allow when AG completion source is unavailable; FDE experienced-entry FQP remains a distinct route. |
| Record automatic AG start | Verified direct AG purchase or valid sponsored prepaid AG acceptance with source time and learner. | Confirm event identity, correct route and no existing conflicting clock. | Record the applicable AG start with source evidence and independent expiry. | Bundle purchase starts direct AG but not bundled FDE; duplicate source events do not restart validity. |
| Start eligible FDE or paid FQP | Deliberate learner initiation for the selected programme after required eligibility is confirmed. | Current learner authority, verified prerequisites and absence of an already established conflicting start. | Record deliberate start and one-year anniversary with source/time; return current factual status. | FDE bundle requires full verified AG completion; complimentary FQP start timing remains open. |
| Request or record exceptional extension | Scoped learner/programme and authorised request or decision reference. | Founder or Platform Super Admin decision for the individual case, plus current policy and evidence. | Return pending, approved or declined as actually recorded; if approved record verified new expiry. | No automatic extension or silent change to another programme; duration and conditions remain open. |

**Design boundary:** This is a logical application operation catalogue, not approved endpoint paths, HTTP verbs, field types, database schema or an access grant. Actor, resource, purpose and current policy must be independently enforced. Exact protocol, errors, operation ownership, idempotency, retention and evidence are open. Examples are unexecuted; no development, real data access or release is authorised.
