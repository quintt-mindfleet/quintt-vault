---
title: "Academy Lifecycle Flow — Sponsored purchase, invitation and seat"
version: "0.1"
status: draft
---

# Sponsored purchase, invitation and seat

**Working design, not an executable specification.** Sources: [[academy-decision-readiness-payment-reconciliation-v0.1]]; [[academy-candidate-execution-tests-invitation-v0.1]]; [[academy-decision-readiness-batch-approval-v1.0|D-567]] approves decision preparation only. Existing controlled decisions take precedence.

| Step | Intended transition and evidence | Exception, hold or boundary |
|---|---|---|
| 1. Verify organisation and authority | Confirm relevant organisational status, representative authority and intended programme/seats. | Pending verification is not verified; do not allocate a protected entitlement based on a mere claim. |
| 2. Confirm payment evidence | Record order and verified payment outcome separately from entitlement. | Timeout or unverified provider event is uncertain; reconcile before a potentially duplicative charge or fulfilment. |
| 3. Issue or queue invitation | After applicable capacity and eligibility checks, record the Academy issue/queue event as the clock anchor. | Delivery outcome is distinct; provider failure or late email does not silently reset the 168-hour period. |
| 4. Accept before boundary | An eligible learner accepts strictly before 168 elapsed hours, with current seat and scope checks. | At or after the boundary acceptance is expired; acceptance, cancellation and last-seat races need a later approved atomic design. |
| 5. Reissue or reconcile | A new invitation requires fresh applicable checks and an evidenced new issue/queue event. | Preserve old invitation and history; do not imply email delivery or recreate payment merely to reissue. |

## Experience implication

Explain pending verification, payment uncertainty, expiry and reissue honestly; channel and templates remain open.

## Open design and validation

Link final authority, evidence and exception decisions to the canonical task register before implementation. These flows are selected paths, not proof of exhaustive scope; candidate tests remain unexecuted. Physical schema, technology and operational procedures remain open. No development or release is authorised.
