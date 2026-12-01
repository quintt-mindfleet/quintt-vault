---
title: "Academy Communications Event Detail — Invitation Seats"
version: "0.1"
status: draft
---

# Invitation Seats

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Logical event owner(s):** Organisations / Entitlements / Communications. Source: [[academy-communications-business-event-review-bulk-v1.0|D-551 approved business-event requirements]]; [[academy-exception-handling-batch-approval-v1.0|D-575]] approves prior exception designs at working scope. This pack expands the approved rows for design; it does not approve copy, a provider, a channel, a new recipient grant or legal basis. Later controlled decisions override older source text.

## Source-linked event requirements

The rows below reproduce the original business-event source so its original scope remains inspectable. **Later approved decisions prevail where copied open language is superseded**, especially D-551 weights, D-552 half-credit validity and D-553 paid FQP start and same-pathway restriction.

| Candidate message / trigger | Draft recipient and content | Draft boundary and open detail |
|---|---|---|
| CM-I01 Invitation created | Intended invited address receives the sponsoring organisation, selected pathway and appropriate acceptance route when issuance is actually confirmed. | One invitation reserves one learner seat, possibly multiple entitlements; 168-hour expiry from Academy issue/queue; acceptance before expiry only. Invitation is not acceptance or permission to study. |
| CM-I02 Invitation expired/cancelled | Authorised organisation representative sees factual state and reservation release when confirmed; expired learner is directed to representative. | Resend is a new invitation and reservation with fresh checks. Notification scheduling and exact time boundary are open. |
| CM-I03 Acceptance confirmed | Authorised representative and sponsored learner see their permitted status. | Do not disclose direct learner history or private personal information; acceptance does not start programme access by itself. |
| CM-I04 Suspension/removal | Affected authorised users see scope and factual action/status, including approved impact. | Suspension is not removal and alone does not create credit or pause validity. No unauthorised sponsor access to private notes. |
| CM-I05 Programme credit | For authorised organisation actor show programme and eligible full/half/none outcome when verified using approved programme-weighted paid-content progress. | ≤20% full; >20–50% half; >50% none. For started programmes, unused credit generally expires at the original same-programme expiry (D-549), subject to the specified [[academy-prestart-sponsored-credit-decision-v1.0|D-604 pre-start exception]]. [[academy-four-programme-credit-weight-proposals-v1.2|D-551]] establishes equal-unit weights, [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0|D-552]] preserves each eligible half’s expiry, and [[academy-credit-redemption-boundary-decision-v1.0|D-605]] requires validity strictly before expiry at redemption commit. Rounding and financial value remain open. Do not promise cash. |

**Current clock clarification:** For sponsored prepaid AG, the AG year starts at valid invitation acceptance; the copied CM-I03 sentence must not be read as negating that approved start. Study access still requires applicable eligibility and permissions.

## Design handoff

- **Business fact and source:** Reference the Academy issue/queue event and 168 elapsed hours, acceptance, confirmed capacity and formal removal/credit facts separately.
- **Recipient and disclosure check:** Deliver only to intended learner and permitted representative; no personal purchase history or private learning notes.
- **Delivery boundary:** record business event, permitted recipient and communication intent separately from provider attempt, acceptance and confirmed delivery. Recheck recipient permission before dispatch; treat an unconfirmed remote outcome as unknown and reconcile before unsafe retry. The exact identity/deduplication, lawful basis, templates, channel and provider are open.
- **Synthetic design review (not executed):** A provider message arrives late; at the 168-hour boundary an invite cannot be accepted, and reissue needs fresh checks.
- **Human experience and accessibility:** use only factual authorised status and safe next steps; exact copy, timing not fixed by existing decisions, response capacity, accessible presentation and screens require Founder-led product and operational design. Do not introduce a service-level promise.

## Completion boundary

The accountable human role, exact fields, retention, source contract, evidence location and candidate test criteria must be decided in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. No event has been sent by this draft and no check has run. Existing statutory duties and independent human assessment remain.
