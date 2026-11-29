---
title: "Academy — Catalogue, purchase and payment"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-experience-catalogue-purchase-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-experience-interaction-batch-v1.0]]", "[[academy-user-experience-and-journeys-v0.3]]", "[[academy-component-spec-payments-operations-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-catalogue-purchase-v1.0.md"
tags: [academy, product-experience, interaction-specification, locked]
---

# Catalogue, purchase and payment

> **Founder-approved interaction requirements at stated scope (D-468).** Source documents prevail. These are not approved UI, visual designs, exact fields, technical stack, implemented screens, tests or permission to build. Outstanding decisions are not silently selected.

**Users:** verified direct learners and authorised organisation representatives. **Sources:** [[academy-user-experience-and-journeys-v0.3]] §3–4; [[academy-component-spec-payments-operations-v1.0]]; [[academy-product-scope-and-first-release-boundary-v0.4]].

| State | Interaction and truthful result | Boundary / exception |
|---|---|---|
| Explore | Show permitted Academy/programme descriptions and eligible routes after required email verification. | Programme metadata does not itself grant lesson files or paid access. |
| Select direct offering | Show AG as a separate option and the AG + FDE learner bundle, with actual approved terms only. | No standalone FDE learner sale; no prices, discounts or renewal conditions invented. Buying does not require free lessons or verify AG completion. |
| Organisation request | Show standard-rate route for a new request up to 25 learner seats; above 25 route to custom quote. | Count learners, not entitlements; do not aggregate prior purchases or promise a discount. Organisation paid actions require verification. |
| Payment pending / uncertain | Show the confirmed factual status, not a client-only success message; offer support. | Do not activate from an untrusted callback, retry a charge blindly or ask to pay again solely because access is delayed. |
| Verified / access pending | Distinguish paid fact, enrolment start, entitlement and actual access. | FDE beyond preview needs verified full AG completion including formal gates; certificate may be pending. |

**Candidate checks:** 25 versus 26 seats; duplicate payment callback; payment verified but entitlement pending; bundle purchased without AG completion; no price appears as approved until decided. Unexecuted. **Open:** payment journey and provider mechanics, tax/price, quote acceptance details and edge-case wording.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded interaction states and unexecuted acceptance examples. |
| v1.0 | 2026-11-23 | Founder approved this selected interaction authoring at stated scope (D-468); open choices and checks remain. |
