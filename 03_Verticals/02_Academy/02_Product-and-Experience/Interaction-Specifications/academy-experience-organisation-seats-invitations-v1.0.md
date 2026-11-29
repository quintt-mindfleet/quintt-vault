---
title: "Academy — Organisation seats, credit and invitations"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-experience-organisation-seats-invitations-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-experience-interaction-batch-v1.0]]", "[[academy-user-experience-and-journeys-v0.3]]", "[[academy-component-spec-invitations-seats-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-organisation-seats-invitations-v1.0.md"
tags: [academy, product-experience, interaction-specification, locked]
---

# Organisation seats, credit and invitations

> **Founder-approved interaction requirements at stated scope (D-468).** Source documents prevail. These are not approved UI, visual designs, exact fields, technical stack, implemented screens, tests or permission to build. Outstanding decisions are not silently selected.

**User:** independently authorised representative of a verified organisation. **Sources:** [[academy-component-spec-invitations-seats-v1.0]]; [[academy-product-scope-and-first-release-boundary-v0.4]] §5–6.

| State | Required interaction | Boundary / exception |
|---|---|---|
| Seat request | Show selected learner-seat count and programme entitlements; state permitted quote/payment pathway and current verification. | Up to 25 learners standard, above 25 quote; one seat may carry AG and FDE. Quote is not approval or guaranteed discount. |
| Create invitation | Show selected entitlement, seat reservation and expiry information only after authorised checks. | Seven days; invitation reserves one seat but is not acceptance or qualification. Exact expiry precision and time handling remain open. |
| Pending, expired or cancelled | Show factual reservation state and relevant authorised actions; notify learner/representative appropriately. | Expiry/cancellation before acceptance releases reservation; resend is a new invitation with fresh checks. Acceptance/expiry races must not double allocate. |
| Suspend or formally remove | Distinguish temporary suspension from formal programme removal and show authorised credit outcome only when calculated from approved weights. | Suspension alone does not trigger credit. ≤20% paid-content progress gives full programme credit; >20–50% half; >50% none. Other programme entitlement may remain. |
| Credit uncertain | Explain calculation is pending and route for review; do not promise amount or expiry. | Weights, credit valuation, rounding/expiry and financial treatment remain open; credits per programme. |

**Candidate checks:** final-seat concurrent invitations; expired link; 20%/50% boundaries; remove AG while FDE entitlement remains; unauthorised admin cannot change seats. Unexecuted. **Open:** progress weights, exact clock, bulk/resend UI and accessible notices.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded interaction states and unexecuted acceptance examples. |
| v1.0 | 2026-11-23 | Founder approved this selected interaction authoring at stated scope (D-468); open choices and checks remain. |
