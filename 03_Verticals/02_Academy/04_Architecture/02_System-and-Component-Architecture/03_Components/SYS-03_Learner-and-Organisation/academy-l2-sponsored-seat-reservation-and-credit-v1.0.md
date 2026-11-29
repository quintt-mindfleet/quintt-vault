---
title: "Academy Level 2 — Sponsored seat reservation and credit lifecycle"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-sponsored-seat-reservation-and-credit-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-organisation-seats-and-entitlements-v1.0]]", "[[academy-l2-organisation-authority-and-reporting-v1.0]]", "[[academy-sys-04-programme-entitlements-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-03_Learner-and-Organisation/academy-l2-sponsored-seat-reservation-and-credit-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Sponsored seat reservation and credit lifecycle

> **Founder-approved at stated scope (D-479).** Adds source-derived logical lifecycle and handoff details to existing components; does not amend locked sources, settle open decisions or authorise implementation. Candidate checks are not test results.

## Source and identified detail

[[academy-authorization-architecture-v1.2|Authorization]] §§4.3, 4.6 and 5 defines invitation, seat, multiple-entitlement and programme credit rules. The approved [[academy-l2-organisation-seats-and-entitlements-v1.0|organisation and entitlement architecture]] summarises them; this draft defines lifecycle handoffs among CMP-05, CMP-06/07, payment confirmation and reporting, especially release, removal and independent programme treatment. It does not settle commercial values, concurrency mechanics or new permissions.

## Logical lifecycle

| Transition | Handling | Boundary |
|---|---|---|
| Confirm organisation and allocation | SYS-03 checks verified organisation and authorised owner/admin or specifically delegated coordinator; SYS-04 checks available learner seat and valid selected programme entitlements/credits, and SYS-10 supplies applicable trusted payment confirmation. | Platform permissions and organisation permissions are separate. The actor's role does not itself establish seat availability or payment. FDE learner purchase is the AG+FDE bundle; price and credit value remain open. |
| Reserve by invitation | CMP-05 checks email eligibility and creates one reservation of one learner seat with selected programme entitlements. | An associated Academy address, including expired-but-associated secondary, is rejected without revealing private account details. Duplicate pending invitations are prevented. Exact never-verified/pending-address reservations and races remain open. |
| Accept | Within the permitted period, an eligible learner accepts through a separate B2B account and email; associate the reservation with that account and establish relevant programme entitlements through CMP-06. | No B2C or other organisation record transfer. Invitation, purchase and entitlement are distinct from completion or faculty qualification. Exact activation ordering remains open. |
| Cancel or expire | Cancellation or seven-day expiry before acceptance releases the reservation; after expiry a resend is a new invitation and reservation with fresh availability, entitlement and email checks. | Do not promise an exact concurrency implementation or expose another account's existence. |
| Pause and restore | An authorised owner/admin or Quintuple through controlled support may suspend and restore an affected learner within scope, with recorded action and appropriate status. | Suspension/restoration is not formal programme removal and does not itself trigger credit; one-year programme expiry does not automatically pause. An approved exception is separate. |
| Remove one programme | For an authorised formal removal, CMP-07 applies weights set for that programme's paid content before sale: ≤20% completed gives one full programme credit; >20–50% gives half; >50% gives none. Show programme, band and credit returned. | Distinguish content progress from assessment and mastery. AG can be removed and its credit assessed while the learner keeps the same seat and FDE remains active. Whether further FDE study is allowed still depends on the independent AG-completion gate. |
| Remove last entitlement / reassign | The last entitlement's removal ends that learner's allocation; assess the removed programme's credit and only reassign an available allocation with valid eligible entitlements/credits. | Two halves combine only in the same programme. An AG or FDE credit may contribute to the eligible bundle component; it does not itself grant the other component or standalone FDE learner purchase. Financial value, validity and fractional-credit sale are open. |
| Sponsorship ends | End B2B account access under source rules and applicable legal requirements; route earned certificate retention independently through SYS-07. | No transfer of organisation learning records to B2C or another organisation; certificate delivery and identity verification are open. |

## Dependencies and unexecuted cases

CMP-03 checks each actor/action/scope; CMP-20 records minimised reason/outcome; SYS-10 communicates authorised status. Candidate checks, **not executed**: invite expiry/resend, cancellation releases reservation, simultaneous invitations competing for last seat, exactly 20% and 50%, just above each band, AG-only removal leaving FDE allocation, last entitlement removal, no credit on suspension and cross-programme halves not combined. Required atomicity and race resolution are design questions, not an assertion of existing controls.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 lifecycle architecture from approved foundational sources; decisions and proposed checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-479); open decisions and unexecuted checks remain. |
