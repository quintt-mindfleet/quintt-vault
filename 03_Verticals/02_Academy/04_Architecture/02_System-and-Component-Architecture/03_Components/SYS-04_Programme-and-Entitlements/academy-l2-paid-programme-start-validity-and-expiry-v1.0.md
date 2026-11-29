---
title: "Academy Level 2 — Paid programme start, validity and expiry"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-paid-programme-start-validity-and-expiry-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-operating-architecture-v1.1]]", "[[academy-product-scope-and-first-release-boundary-v0.4]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.3]]", "[[academy-l2-governed-learner-journey-v1.0]]", "[[academy-l2-ag-completion-and-fde-study-gates-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-04_Programme-and-Entitlements/academy-l2-paid-programme-start-validity-and-expiry-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Paid programme start, validity and expiry

> **Founder-approved at stated scope (D-488).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-operating-architecture-v1.1|Operating Foundation]] §§3–4 distinguishes separate programme activation and access periods even when a seat carries multiple entitlements. [[academy-product-scope-and-first-release-boundary-v0.4|Approved product scope]] states one year starts when the learner starts enrolment in each specific paid programme, with sponsored invitation acceptance first. [[academy-l2-governed-learner-journey-v1.0|Learner journey]] summarises purchase and entry; [[academy-l2-ag-completion-and-fde-study-gates-v1.0|FDE study-gate architecture]] separates prerequisites, but neither lays out the paid-start-to-expiry transitions across SYS-04, entitlement, learning and assessment. The approved [[academy-organisation-programme-entitlement-detailed-specification-v1.3|entitlement specification]] OE-10/11 is corroborating later-layer evidence, not a replacement for Level 2. No clock implementation or new policy is selected here.

## Logical transitions

| Transition | Responsibility and outcome | Constraint |
|---|---|---|
| Explore and purchase | SYS-01/05 establish the eligible verified account and free preview; SYS-10 provides trusted payment confirmation or authorised reconciliation to SYS-04. | Free viewing does not start paid validity. AG can be purchased alone; FDE learner purchase is an AG+FDE bundle. Payment initiation or client assertion is not confirmed payment or start. |
| Sponsorship | SYS-03 relates a valid invitation, reservation and the accepting learner's separate B2B account; SYS-04 checks relevant paid entitlement. | A sponsored learner must first accept the invitation. Acceptance, purchase, programme start and AG completion are different facts; B2C learning is not imported. |
| Start a paid programme | CMP-06 associates the authorised start of the specific paid programme with its account, programme/version and applicable entitlement; CMP-03 independently checks current prerequisites before protected access. | One year begins when that programme starts, not merely at purchase, free viewing or invitation acceptance. A bundle has separate periods for AG and FDE. Exact start action, event order, time zone, expiry precision and handling simultaneous events remain open. |
| FDE study | CMP-08 obtains authorised verification of full AG completion, including applicable formal requirements, before FDE study beyond free preview; CMP-06/03 separately check FDE entitlement and current access. | Issued AG certificate may be pending; external credentials are not approved substitutes. Purchase or an FDE seat does not prove AG completion; do not decide how an unresolved verification affects activation ordering. |
| Suspend, expire or withdraw | Relevant source-authorised actor changes the affected grant; CMP-06/03 re-evaluate subsequent dependent access and SYS-10 gives authorised status. | Suspension is not formal removal or a credit event and does not automatically pause the one-year period. A separately approved exception is distinct; stop only affected dependent access. Unknown expiry or failed required trace/check does not authorise access. |
| Assessment or certificate after access ends | SYS-07 may complete review of a valid pre-expiry submission and communicate the result under separately authorised checks; an earned B2B certificate remains independently retainable. | No automatic extension of general access, submission or reassessment deadlines, and no transfer of sponsored records. Submission validity, secure access and certificate delivery remain open. |

## Dependencies and unexecuted cases

Not executed: purchase without start; first AG/FDE starts on different dates; preview before purchase; sponsor acceptance versus start; incomplete AG with an FDE seat; suspension without clock pause; valid timely evidence review after expiry; no cross-account progress transfer. No payment, clock, entitlement, database, assessment or release is operated.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-488); open decisions and unexecuted checks remain. |
