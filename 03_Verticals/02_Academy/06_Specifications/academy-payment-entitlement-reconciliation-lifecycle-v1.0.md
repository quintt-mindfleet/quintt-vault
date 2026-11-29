---
title: "Academy — Payment and Entitlement Reconciliation Lifecycle"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-payment-entitlement-reconciliation-lifecycle-draft-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-payments-communications-detailed-specification-v1.1]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.3]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-logical-data-lifecycle-specification-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-payment-entitlement-reconciliation-lifecycle-v1.0.md"
tags: [academy, a12, payment, logical-contract, locked]
---

# Academy — Payment and Entitlement Reconciliation Lifecycle

> **Founder-approved initial logical authoring (D-444), not an amendment to other locked sources, API, schema or implementation.** Existing approved requirements govern. Steps describe obligations and candidate transitions, not a selected technical design or claims of a working system. Synthetic scenarios are unexecuted. Independent privacy/security/accessibility review, development and release remain separate.
## Scope and governing sources

[[academy-payments-communications-detailed-specification-v1.1|Payments v1.1]] PC-01–07/12/13, [[academy-organisation-programme-entitlement-detailed-specification-v1.3|Organisation v1.3]] OE-08–12 and [[academy-cross-system-service-contracts-v1.2|Contracts v1.2]] SC-05/06 set the direction. Payment confirmation, entitlement, programme start, prerequisite, qualification and assignment are different facts; this is not a payment integration or new financial policy.

| Transition | Trusted input / responsibility | Outcome and safe exception |
|---|---|---|
| Establish purchase path | Selected programme, account, authorised payer and approved offer; AG learner may be separate, FDE learner purchase is AG + FDE bundle. | Present applicable terms, not invented prices or discounts. FDE experienced-entry FQP is a different route. |
| Confirm payment | Trusted provider confirmation or authorised human verification for applicable invoice-basis custom quote, not a client success claim. | Record known verification outcome without equating it to entitlement activation. Razorpay is the selected direction, not proof of integration. |
| Request activation | Independently check account, payment, purchase, seat/organisation and selected entitlements as applicable. | Apply the authorised result at most once; unclear completion remains honestly pending, with investigation instead of demanding repeat payment. Define the actual reconciliation contract. |
| Start study | Verify account, entitlement, start action and programme-specific prerequisites at the relevant use. | Free first two AG/FDE lessons follow verified-email text/prepared-audio rules with no teaching Tutor. FDE beyond preview requires verified full Quintuple AG completion including formal requirements; pending certificate alone is not a blocker. |
| Record status and communication | Link only necessary payment and entitlement facts; scope notices to authorised account and current active address subject to approved narrow exceptions. | Report confirmed, pending or failed outcomes honestly. Do not reveal another account's details or claim delivery from a queued status. |
| Exception and correction | Separately authorised human investigates duplicate, missing or disputed facts. | Prevent repeated financial/access effects, preserve traceable correction and explain next step. Refunds, tax, disputes, credit value/expiry and service guarantees remain unresolved. |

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
