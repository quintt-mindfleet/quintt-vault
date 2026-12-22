---
title: "Academy Level 2 — Paid programme start, validity and expiry"
type: vertical-kb
status: locked
version: v1.4
supersedes: "Prior approved v1.3 revision; earlier versions are retained in Git history."
last_updated: 2026-12-20
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-operating-architecture]]", "[[academy-product-scope-and-first-release-boundary|academy-product-scope-and-first-release-boundary-v0.6 (current file; historical reference v0.6)]]", "[[academy-organisation-programme-entitlement-detailed-specification]]", "[[academy-l2-governed-learner-journey]]", "[[academy-l2-ag-completion-and-fde-study-gates]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-04_Programme-and-Entitlements/academy-l2-paid-programme-start-validity-and-expiry.md"
tags: [academy, architecture, level-2, component, locked]
---

# Paid programme start, validity and expiry

> **D-549 controlled amendment:** Invitation acceptance is valid before the 168-hour expiry and expired at/after it; programme years use the approved anniversary rule; eligible unused programme credit expires at the removed learner’s original same-programme expiry; Founder or Platform Super Admin may approve a special programme-access extension individually. Details, limitations and unresolved cases: [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549]]. [[academy-founder-solo-stage-review-timing-decision-v1.0|D-550]] governs optional external-review timing without waiving mandatory obligations or substantive safeguards.

> **D-546 controlled clarification:** In direct or sponsored AG + FDE bundles, FDE validity begins when the eligible learner deliberately initiates FDE. First paid-activity access alone was not selected as the trigger. Interaction, evidence and exact clock details remain open; [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over older conflicting wording. No build or test is authorised.

> **D-541 controlled clock update.** Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The seven-day invitation period begins when Academy issues/queues the invitation, not at confirmed delivery. Earlier clock statements in predecessor documents are historical. Details and separate gates: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]].


> **Founder-approved at stated scope (D-488).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-operating-architecture|Operating Foundation]] §§3–4 distinguishes programme access periods. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]] supersedes the old D-022 start trigger at stated scope; [[academy-product-scope-and-first-release-boundary|current product scope (current file; historical reference v0.6)]] and relevant governing source rules apply. No clock implementation is selected.

## Logical transitions

| Transition | Responsibility and outcome | Constraint |
|---|---|---|
| Explore and purchase | SYS-01/05 establish the eligible verified account and free preview; SYS-10 provides trusted payment confirmation or authorised reconciliation to SYS-04. | Free viewing does not start paid validity. AG can be purchased alone; FDE learner purchase is an AG+FDE bundle. Payment initiation or client assertion alone is not trusted proof of a completed purchase; the direct AG validity anchor is purchase, and its trustworthy event evidence remains open. |
| Sponsorship | SYS-03 relates a valid invitation, reservation and the accepting learner’s separate B2B account; SYS-04 checks the relevant entitlement. | Sponsored AG validity begins at that learner’s invitation acceptance; sponsored FDE validity begins when the learner starts FDE. Acceptance, access authority, payment and AG completion are independently checked. No B2C history import. |
| Paid programme validity | CMP-06 records the approved programme-specific validity anchor and applicable entitlement; CMP-03 independently checks current prerequisites for access. | Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The deliberate learner-initiated FDE start after eligibility is confirmed is selected (D-546); trustworthy event evidence, timezone and exact programme-expiry edge remain open. D-549 selects the same calendar date/time the following year, with 29 February mapped to 28 February in a non-leap year. |
| FDE study | CMP-08 obtains authorised verification of full AG completion, including applicable formal requirements, before FDE study beyond free preview; CMP-06/03 separately check FDE entitlement and current access. | Issued AG certificate may be pending; external credentials are not approved substitutes. Purchase or an FDE seat does not prove AG completion; do not decide how an unresolved verification affects activation ordering. |
| Suspend, expire or withdraw | Relevant source-authorised actor changes the affected grant; CMP-06/03 re-evaluate subsequent dependent access and SYS-10 gives authorised status. | Suspension is not formal removal or a credit event and does not automatically pause the one-year period. A special access extension may be approved individually by Founder or Platform Super Admin (D-549), with duration and conditions to be designed; stop only affected dependent access. Unknown expiry or failed required trace/check does not authorise access. |
| Assessment or certificate after access ends | SYS-07 may complete review of a valid pre-expiry submission and communicate the result under separately authorised checks; an earned B2B certificate remains independently retainable. | No automatic extension of general access, submission or reassessment deadlines, and no transfer of sponsored records. Submission validity, secure access and certificate delivery remain open. |

## Dependencies and unexecuted cases

Not executed: direct AG purchase anchor; sponsored AG acceptance; later FDE start for direct/sponsored bundles; preview before purchase; incomplete AG with an FDE seat; suspension without clock pause; valid timely evidence review after expiry; no cross-account progress transfer. No payment, clock, entitlement, database, assessment or release is operated.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-488); open decisions and unexecuted checks remain. |
| v1.1 | 2026-11-23 | D-541 controlled programme/invitation clock clarification at stated scope; predecessor preserved. Access, review, test and release gates remain separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Apply D-546 deliberate FDE start clarification; preserve predecessor and independent design and review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply Founder D-549 rules and D-550 review-timing scope; preserve predecessor, unresolved details and applicable safeguards. |
| v1.4 | 2026-12-20 | Consolidated the approved v1.3 rules under a stable unversioned filename and removed v1.0–v1.2 working-tree duplicates. D-541, D-546, D-549 and D-550 content remains; no programme-clock decision changed. |
