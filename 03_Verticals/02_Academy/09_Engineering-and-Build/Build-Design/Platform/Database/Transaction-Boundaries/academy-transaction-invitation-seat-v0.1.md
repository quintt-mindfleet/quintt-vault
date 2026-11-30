---
title: "Academy Logical Transaction Boundary — Invitation acceptance and seat contention"
version: "0.1"
status: draft
---

# Invitation acceptance and seat contention

**Scope:** selected logical design for DT-05, DT-07, DT-08; sources [[academy-walkthrough-sponsor-invitation-v0.1]]; [[academy-build-data-organisation-invitation-integrity-v0.1]] and [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]]. Controlled requirements prevail. This is not a physical schema, approved isolation strategy or executable instruction.

**Operation and authority:** an eligible learner accepts an issued invitation in the correct organisation/programme; the system resolves trusted identity, current invitation, seat, organisational eligibility and payment/entitlement evidence. The representative’s authority to issue and the learner’s authority to accept are different checks.

**Logical invariant:** one available seat cannot be assigned twice, and a specific invitation cannot be accepted twice. An invitation is expired at or after 168 elapsed hours from its evidenced Academy issue/queue time. Valid sponsored prepaid AG acceptance anchors that learner’s AG year. Email delivery time is not the anchor.

**Proposed local commit boundary:** if all current conditions are satisfied at the approved acceptance decision point, commit the invitation transition, seat assignment, relevant AG start evidence and audit/event intent together. If they cannot be committed coherently, no successful acceptance should be reported. Actual isolation/locking, trusted time and decision-point semantics must be selected later; no SQL or physical schema is specified.

**Race/recovery:** simultaneous acceptance versus cancellation, expiry, membership or last-seat change must resolve to one coherent outcome. Retrying the same accepted request must not create a second seat or restart the clock. A late/lost response should be resolved by reading the authorised recorded outcome, not by inventing a new invitation. Dispatch remains outside the local commit; delivery failure cannot reset the existing invitation.

**Candidate checks / open:** simulate last-seat concurrent claim, accept immediately before/at expiry, response loss, cancellation and clock-source unavailability. Determine transaction isolation, exact accept-time evaluation, release/reissue rules and whether independent event delivery is required; cases unexecuted.

## Common design boundary

No cross-repository, provider or file system effect is presumed atomic with PostgreSQL. Exact ownership, approved authority, schema, isolation/ordering, recovery, test criteria and ADR decisions must be finalised in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. Candidate checks have not run. No development, services or release is authorised.
