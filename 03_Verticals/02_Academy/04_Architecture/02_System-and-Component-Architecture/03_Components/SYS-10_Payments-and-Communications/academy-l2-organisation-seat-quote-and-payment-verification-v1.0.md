---
title: "Academy Level 2 — Organisation seat quote and payment verification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-organisation-seat-quote-and-payment-verification-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-product-scope-and-first-release-boundary-v0.4]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.3]]", "[[academy-l2-organisation-seats-and-entitlements-v1.0]]", "[[academy-l2-payment-status-and-learner-communications-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-10_Payments-and-Communications/academy-l2-organisation-seat-quote-and-payment-verification-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Organisation seat quote and payment verification

> **Founder-approved at stated scope (D-489).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-authorization-architecture-v1.2|Authorization Foundation]] §5.1–5.2 makes the 25-seat threshold per new verified-organisation request and separates applicable payment approval from invitation. [[academy-l2-organisation-seats-and-entitlements-v1.0|Seat architecture]] states the threshold; [[academy-l2-payment-status-and-learner-communications-v1.0|payment architecture]] requires trusted confirmation but does not connect custom-quote acceptance, invoice verification and subsequent invitation checks. Approved [[academy-product-scope-and-first-release-boundary-v0.4|product scope]] §5.1 and [[academy-organisation-programme-entitlement-detailed-specification-v1.3|entitlement specification]] OE-12 specify the missing handoff. No price, provider integration or actual financial action is authorised.

## Request and payment path

| Transition | Responsibility | Boundary |
|---|---|---|
| Establish request | SYS-03/01 check current organisation verification, representative authority and scope; SYS-04 identifies the newly requested number of learner seats and programme entitlements. | Count learner seats, not entitlements: 15 learners each with AG and FDE count as 15 seats. Prior requests do not accumulate into the new request threshold. Programme prices and valid credit application remain open. |
| Route the commercial request | For a verified organisation, up to and including 25 new seats follow the standard Razorpay-rate direction; more than 25 require a custom Quintuple quote. | A quote is not a guaranteed discount, confirmed purchase or available seat; actual rates and discount terms are undecided. Do not infer entitlement or learner records from an enquiry. |
| Accept custom quote | CMP-22/04 relate the proposed quote to the correct organisation and request; an authorised organisation user reviews and accepts it under a later approved process. | The current scope does not select the quote format, contract, expiry, representative delegation or exception policy. A quotation or client-side acceptance claim alone is not verified payment. |
| Verify payment | By default, for invoice-basis custom quotes, Quintuple manually verifies payment receipt before approving invitations; CMP-22 supplies that verified fact or a separately authorised reconciliation decision to SYS-03/04. | Do not treat an invoice, payment initiation or untrusted assertion as receipt; credit terms and exceptions require separate approval. Razorpay direction is not a deployed provider or authority to call it. |
| Invite or reconcile | SYS-03/04 independently recheck applicable payment approval, verified organisation, actor/delegation, available seat, selected entitlement and email eligibility before reservation/invitation. | No duplicate financial or access effect; uncertain payment remains pending for authorised investigation, not an automatic repeat charge or grant. A quote/payment is not AG completion, FQP qualification or an assessor assignment. |

## Candidate checks

Not executed: 25 versus 26 new seats; prior 20 plus 10 counted as 10; one seat with two entitlements; unauthorised quote acceptance; invoice without verified receipt; duplicate confirmation and unresolved payment; post-verification invitation checks. Pricing, accounting, credit terms, legal terms, integration and delivery remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-489); open decisions and unexecuted checks remain. |
