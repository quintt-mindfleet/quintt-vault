---
title: "Academy — A11 Component Flow — Identity and Entitlements"
type: vertical-kb
status: locked
version: v1.2
supersedes: "Prior approved v1.1 revision; retained in Git history."
last_updated: 2026-12-20
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-identity-account-access-detailed-specification]]", "[[academy-organisation-programme-entitlement-detailed-specification]]", "[[academy-organisation-seat-invitation-lifecycle]]", "[[academy-payment-entitlement-reconciliation-lifecycle]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-a11-component-flow-identity-entitlement-map.md"
tags: [academy, a11, components, source-trace, locked]
---

# Academy — A11 Component Flow — Identity and Entitlements

> **D-541 clock reconciliation:** controlled successor applies the approved clock rules at stated scope. Other source approvals and unresolved options remain; no implementation or test is authorised. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] governs.

> **Founder-approved selected component-to-lifecycle authoring map (D-446), not final A11 closure or implementation proof.** Component ownership is logical, not a grant or service topology. Each row names principal approved sources and remaining authoring; cited candidate checks are unexecuted. The D-435 fresh-build decision makes old Academy legacy historical by default while preserving current Academy and applicable non-legacy requirements.

## Scope and sources

This selected map covers CMP-01–08 using [[academy-system-and-component-architecture-v1.1|A11 v1.1]], [[academy-identity-account-access-detailed-specification|Identity v1.8]] (IA), [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.3]] (OE) and [[academy-postgresql-enforcement-policy-design|Policy v1.2]] (EP). [[academy-organisation-seat-invitation-lifecycle|Invitation lifecycle]] and [[academy-payment-entitlement-reconciliation-lifecycle|Payment lifecycle]] are approved logical descriptions, not evidence of running services.

| Component | Input → logical responsibility → result | Selected source boundary / open authoring |
|---|---|---|
| CMP-01 Human sign-in | Human and email → verify identity/current account → scoped signed-in context. | IA-01/02/04–10/12: personal and each sponsored account stay separate; define recovery, association race and trusted expiry without assuming an identity provider. |
| CMP-02 Persona/service identity | Persona, requester, task and credential → identify actual distinct actor and context → attributable operation request. | IA-15; [[academy-persona-workforce-coordination-detailed-specification|PW-01/05]]: persona/model/service/human are distinct; exact trusted binding and service credentials remain to design. |
| CMP-03 Policy decisions | Actual actor, action, resource, purpose, current context/entitlement → independently check each protected operation → scoped allow, actual denial or unavailable check. | IA-15/16/26/28–30, EP-01–03: explicit restriction/default deny; a failed check blocks affected work, not an automatic actual denial. Define DB, file and tool enforcement separately. |
| CMP-04 Accounts and organisation | Verified human/organisation facts → maintain distinct account and verified relationship → current context for authorised decisions. | IA-01/11/14 and OE-01–03: sponsor is not automatically entitled to chats, raw answers or faculty notes; owner replacement and privacy-safe proof remain open. |
| CMP-05 Invitations and cohorts | Authorised organisation, address, entitlement and seat facts → verify eligibility and reserve → issue/accept/cancel/expire. | OE-04–07: one invitation reserves one seat; the seven-day period begins at Academy issue/queue, not delivery; duplicate address and final-seat races require safe design and independently authorised facts. |
| CMP-06 Enrolment and validity | Eligible direct account/purchase or sponsored invitation acceptance, entitlement and applicable FDE start → maintain programme-specific paid validity → supply current eligibility fact. | D-541: direct AG begins at purchase, sponsored AG at learner acceptance, bundle FDE when learner starts FDE. Preview does not start validity; suspension does not automatically pause it. FDE action, event evidence, clock precision and notice remain open. |
| CMP-07 Seats and credits | Authorised removal and approved per-programme weighted paid-progress → calculate programme credit and allocation outcome. | OE-13–16: ≤20% full, >20–50% half, >50% none; multiple entitlements may occupy one seat. Weights, precision, credit value and expiry remain open. |
| CMP-08 AG/FDE eligibility | Independently verified full AG completion plus current FDE entitlement → evaluate beyond-preview FDE study. | OE-09/19 and [[academy-assessment-faculty-certificate-detailed-specification|AF-27/28]]: certificate can be pending; external substitute or provisional bundle is not completion. FDE FQP experienced entry is separate. |

**Selected cross-component scenario, unexecuted:** two invitations race for the final seat while one address belongs to an existing account. Each check must protect privacy and prevent duplicate confirmed reservation; technical atomicity and recovery are unselected. This map does not establish full source/exception coverage.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected component flow and open authoring boundaries; no implementation or tests performed. |
| v1.0 | 2026-11-23 | Founder approved selected authoring scope (D-446); unresolved boundaries, wider trace and checks remain open. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-541 clock clarification at stated scope; preserve predecessor and independent design/review gates. |
| v1.2 | 2026-12-20 | Consolidated the approved v1.1 content and prior trace into a stable unversioned filename; removed the duplicate v1.0 copy. No trace findings or architecture decisions changed. |


## Filename consolidation record

Canonical filename standardized while retaining the approved in-file version metadata. Superseded copies, where present, remain available in Git history; this naming change does not alter approval scope or authority.
