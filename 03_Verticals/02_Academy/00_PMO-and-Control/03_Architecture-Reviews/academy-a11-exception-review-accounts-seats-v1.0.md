---
title: "Academy — A11 Exception Review: Accounts, Invitations and Seats"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-exception-review-accounts-seats-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-organisation-seat-invitation-lifecycle-v1.0]]", "[[academy-a11-component-flow-identity-entitlement-map-v1.0]]", "[[academy-a11-component-flow-authoring-batch-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-exception-review-accounts-seats-v1.0.md"
tags: [academy, a11, exceptions, source-review, locked]
---

# Academy — A11 Exception Review: Accounts, Invitations and Seats

> **Founder-approved selected logical exception review (D-447), not an amendment, test result, complete trace or implementation design.** Current approved source text governs. Failure behaviour is a requirement or a proposed safe authoring boundary, not an assertion that any runtime exists. Exact actor, access, durability, notice and recovery details remain subject to independent review and appropriate approval.

## Selected source anchors

Read [[academy-organisation-seat-invitation-lifecycle-v1.0|the first approved lifecycle or component map]] and [[academy-a11-component-flow-identity-entitlement-map-v1.0|the second approved lifecycle or component map]] with the row-level linked specifications. [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]] keeps old Academy legacy historical by default; current approved requirements and applicable non-legacy canon remain.

## Exceptions and safe boundaries

| Exception | Principal source / reference | Source-backed outcome or safe boundary | Open design and human decision |
|---|---|---|---|
| Account match is ambiguous | [[academy-identity-account-access-detailed-specification-v1.8|IA-11–14]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-04–07]] | Withhold the invitation outcome until authorised checks resolve association; do not reveal another account's details. | Distinguish pending address from active/secondary association; privacy-safe resolution and responsibility remain open. |
| Two invitations seek final seat | OE-04–07; [[academy-cross-system-service-contracts-v1.2|SC-03/04]] | Prevent two confirmed reservations against one available seat; report only verified outcome. | Concurrency, atomicity, event order and reconciliation need a technical design; neither request is presumed successful. |
| Invitation expires while acceptance arrives | OE-04–07; [[academy-organisation-seat-invitation-lifecycle-v1.0|approved invitation lifecycle]] | Expired or cancelled reservation releases before acceptance; a fresh invitation rechecks availability and eligibility. | Establish trusted timestamp, conflict resolution and notices; do not invent which action wins at a boundary. |
| Sponsorship ends while learner has certificate | OE-13–17; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-15]] | Stop dependent access when entitlement ends, assess credit on the correct programme and preserve independently retainable earned certificates. | Separate programme removal from suspension; certificate delivery, organisation visibility and credit value remain open. |

## Evidence and next action

**Candidate evidence:** independent actor/account/organisation, authoritative seat and programme facts, event ordering, scoped outcome and authorised correction. Do not copy private histories between accounts. Candidate checks should include final-seat contention, cancellation/acceptance boundary and cross-organisation attempts. No real records or scenarios were used.

The rows are selected, not exhaustive; uncertain source conflicts require controlled analysis, not silent amendment. Before operational use, define authorised actors and specific failure/recovery checks, obtain independent review and separate build/release authority.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected logical failure and recovery review; no scenario executed. |
| v1.0 | 2026-11-23 | Founder approved selected authoring scope (D-447); further source coverage, decisions and checks remain open. |
