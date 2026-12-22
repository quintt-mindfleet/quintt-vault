---
title: "Academy Calculation Specification — Invitation expiry and competing outcomes"
version: "0.1"
status: draft
---

# Invitation expiry and competing outcomes

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Working calculation/operation specification.** Controlled sources: [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0]]; [[academy-founder-clock-credit-and-exception-decisions-v1.0]]. Later controlled amendments prevail. Examples are synthetic and unexecuted; this document does not settle marked open decisions, select technology, authorise implementation or define frontend interactions.

## Rule and calculation
The expiry instant is the trusted Academy issue/queue instant plus exactly 168 elapsed hours. An invitation is within time only when the decision instant is **strictly before** expiry; at or after expiry it is expired. The email provider's send/delivery time is not the anchor and delivery failure does not reset or extend the invitation.

## Contract and race handling
`Issue` requires the authorised representative, verified organisation, relevant payment/entitlement and capacity checks. Commit the distinct invitation, capacity reservation, issue/queue instant and notification intent together within the owning module. `Accept` must use a trusted decision time, eligible invited account and current conditions. Acceptance, cancellation and expiry compete for the same pending state; a proposed conditional transition and capacity update commit only one outcome. A replay returns the prior factual outcome. A new invitation requires a new identity and fresh checks; early replacement still requires an applicable cancellation/other rule, not assumed here.

## Synthetic specification — unexecuted
Given issue `2028-02-22 15:00 UTC`, expiry is `2028-02-29 15:00 UTC`. An eligible acceptance at `14:59:59 UTC` on expiry date is before expiry; at `15:00:00` it is not. The one-second distance is an example, not selected system precision. If acceptance and expiry race, verify one coherent invitation state, at most one allocation or release, and consistent sponsor clock evidence. Simulated delivery failure leaves the original expiry unchanged. UTC here is a test display, not a decision of programme timezone. Open: trusted clock and timestamp precision, early cancellation/replacement and safe notification recovery.
