---
title: "Academy — Payment and Entitlement Reconciliation Lifecycle"
type: vertical-kb
status: locked
version: v1.2
supersedes: "Prior locked revision v1.1; removed from the Vault working tree after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-payments-communications-detailed-specification]]", "[[academy-organisation-programme-entitlement-detailed-specification]]", "[[academy-cross-system-service-contracts]]", "[[academy-logical-data-lifecycle-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Payments-and-Entitlements/academy-payment-entitlement-reconciliation-lifecycle.md"
tags: [academy, a12, payment, logical-contract, locked]
---

# Academy — Payment and Entitlement Reconciliation Lifecycle

> **D-549 controlled amendment:** Invitation acceptance is valid before the 168-hour expiry and expired at/after it; programme years use the approved anniversary rule; eligible unused programme credit expires at the removed learner’s original same-programme expiry; Founder or Platform Super Admin may approve a special programme-access extension individually. Details, limitations and unresolved cases: [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549]]. [[academy-founder-solo-stage-review-timing-decision-v1.0|D-550]] governs optional external-review timing without waiving mandatory obligations or substantive safeguards.

> **D-541 controlled clock update.** Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The seven-day invitation period begins when Academy issues/queues the invitation, not at confirmed delivery. Earlier clock statements in predecessor documents are historical. Details and separate gates: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]].


> **Founder-approved initial logical authoring (D-444), not an amendment to other locked sources, API, schema or implementation.** Existing approved requirements govern. Steps describe obligations and candidate transitions, not a selected technical design or claims of a working system. Synthetic scenarios are unexecuted. Independent privacy/security/accessibility review, development and release remain separate.
## Scope and governing sources

[[academy-payments-communications-detailed-specification|Payments v1.1]] PC-01–07/12/13, [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.3]] OE-08–12 and [[academy-cross-system-service-contracts|Contracts v1.2]] SC-05/06 set the direction. Payment confirmation, entitlement, programme validity anchor, prerequisite, qualification and assignment are different facts. D-541 changes the clock rules at stated scope; this is not a payment integration or new financial policy.

| Transition | Trusted input / responsibility | Outcome and safe exception |
|---|---|---|
| Establish purchase path | Selected programme, account, authorised payer and approved offer; AG learner may be separate, FDE learner purchase is AG + FDE bundle. | Present applicable terms, not invented prices or discounts. FDE experienced-entry FQP is a different route. |
| Confirm payment | Trusted provider confirmation or authorised human verification for applicable invoice-basis custom quote, not a client success claim. | Record known verification outcome without equating it to entitlement activation. Razorpay is the selected direction, not proof of integration. |
| Request activation | Independently check account, payment, purchase, seat/organisation and selected entitlements as applicable. | Apply the authorised result at most once; unclear completion remains honestly pending, with investigation instead of demanding repeat payment. D-549 anchors direct AG to actual purchase time supported by trustworthy evidence, not later confirmation time. Define the actual reconciliation contract. |
| Apply validity anchor / study access | Verify account, trusted purchase or sponsored acceptance, programme entitlement, FDE start where applicable and programme-specific prerequisites at relevant use. | Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. Free first two AG/FDE lessons follow verified-email text/prepared-audio rules without teaching Tutor; FDE beyond preview requires verified full AG completion and applicable access, and certificate may be pending. |
| Record status and communication | Link only necessary payment and entitlement facts; scope notices to authorised account and current active address subject to approved narrow exceptions. | Report confirmed, pending or failed outcomes honestly. Do not reveal another account's details or claim delivery from a queued status. |
| Exception and correction | Separately authorised human investigates duplicate, missing or disputed facts. | Prevent repeated financial/access effects, preserve traceable correction and explain next step. Refunds, tax, disputes, credit value, different-expiry half-credit handling and service guarantees remain unresolved; unused credit expires at the removed learner’s original same-programme expiry under D-549. |

## Candidate cases — not executed

1. A forged client success is not verification; two identical notifications must not grant twice. An unknown result is not silently counted as success.
2. Trusted payment succeeds but activation is delayed: give known status and route for investigation; do not request another payment merely because activation is delayed.
3. Full AG completion is verified while certificate is pending: do not block later FDE study solely for the pending certificate, subject to entitlement and other current checks. Purchase or an external certificate is not proof of AG completion.

Define signature verification, ordering/idempotency, financial reconciliation, delivery failures, retention and responsibility through separately approved design and qualified review. No provider access, charge, database action or release occurred.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected current-source authoring trace and open design dependencies; no operation or test performed. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact at stated scope (D-444); unresolved details, unexecuted checks and separate release authority remain. |
| v1.1 | 2026-11-23 | D-541 controlled programme/invitation clock clarification at stated scope; predecessor preserved. Access, review, test and release gates remain separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Apply Founder D-549 rules and D-550 review-timing scope; preserve predecessor, unresolved details and applicable safeguards. |


## Filename consolidation record

This canonical file retains the latest locked revision (v1.2) and its approved in-file version metadata. All earlier working-tree copies in this version family were deleted after comparison; they are not retained elsewhere in the Vault. This filename cleanup does not change the approved requirements or scope.
