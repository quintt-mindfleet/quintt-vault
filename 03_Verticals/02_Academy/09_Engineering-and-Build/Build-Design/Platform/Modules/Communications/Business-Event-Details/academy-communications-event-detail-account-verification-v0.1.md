---
title: "Academy Communications Event Detail — Account Verification"
version: "0.1"
status: draft
---

# Account Verification

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Logical event owner(s):** Identity / account verification. Source: [[academy-communications-business-event-review-bulk-v1.0|D-551 approved business-event requirements]]; [[academy-exception-handling-batch-approval-v1.0|D-575]] approves prior exception designs at working scope. This pack expands the approved rows for design; it does not approve copy, a provider, a channel, a new recipient grant or legal basis. Later controlled decisions override older source text.

## Source-linked event requirements

The rows below reproduce the original business-event source so its original scope remains inspectable. **Later approved decisions prevail where copied open language is superseded**, especially D-551 weights, D-552 half-credit validity and D-553 paid FQP start and same-pathway restriction.

| Candidate message / trigger | Draft recipient and content | Draft boundary and open detail |
|---|---|---|
| CM-A01 Initial email verification | Claimed account/address receives only a verification-purpose message; do not grant Academy information or free lessons before actual verification. | Proof method, lifetime, retry and external account-existence wording remain open. Sending is not verification. |
| CM-A02 Add secondary B | Verify active A first; only then initiate B and send B's own verification. B2B approval applies where required. | Never disclose whether a submitted address belongs elsewhere; no more than two associated addresses. |
| CM-A03 Secondary nearing expiry | Source requires an in-app reminder five days before secondary verification expiry, retained until re-verification. | Verify eligibility at display; timezone and exact expiry boundary remain open. |
| CM-A04 Secondary expired | At expiry display notice and email current active address A; eligible B can receive direct renewal verification within approved 15-day post-expiry period. | After that period verify via A first; expired B cannot recover until reverified. Exact window boundary remains open. |
| CM-A05 Recovery / withdrawal | Explain the factual recovery/withdrawal state only to independently authorised account/recipient; notify B2B learner of authorised secondary withdrawal. | If A inaccessible and no eligible verified B, route to email provider/organisation; no support bypass. Active/only-address withdrawal remains unresolved. |

## Design handoff

- **Business fact and source:** Confirm verification or renewal state against current identity and address authority. CM-A03 requires a five-day in-app reminder; CM-A04 has the approved 15-day post-expiry direction, with exact edge open.
- **Recipient and disclosure check:** Never disclose whether a submitted address belongs to another person; A/B verification and B2B approvals remain separate from delivery.
- **Delivery boundary:** record business event, permitted recipient and communication intent separately from provider attempt, acceptance and confirmed delivery. Recheck recipient permission before dispatch; treat an unconfirmed remote outcome as unknown and reconcile before unsafe retry. The exact identity/deduplication, lawful basis, templates, channel and provider are open.
- **Synthetic design review (not executed):** A code/message was sent but verification was not completed; an expired secondary address tries to recover without an eligible route.
- **Human experience and accessibility:** use only factual authorised status and safe next steps; exact copy, timing not fixed by existing decisions, response capacity, accessible presentation and screens require Founder-led product and operational design. Do not introduce a service-level promise.

## Completion boundary

The accountable human role, exact fields, retention, source contract, evidence location and candidate test criteria must be decided in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. No event has been sent by this draft and no check has run. Existing statutory duties and independent human assessment remain.
