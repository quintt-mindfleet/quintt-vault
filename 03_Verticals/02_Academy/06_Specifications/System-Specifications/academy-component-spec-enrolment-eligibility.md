---
title: "Academy — Component Specification: CMP-06/08: Enrolment, validity and AG prerequisite"
type: vertical-kb
status: locked
version: v1.2
supersedes: "Prior locked revision v1.1; removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-logical-data-lifecycle-specification]]", "[[academy-cross-system-service-contracts]]", "[[academy-component-specification-authoring-plan]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-component-spec-enrolment-eligibility.md"
tags: [academy, component, specification, developer-requirements, locked]
---

# Component specification — CMP-06/08: Enrolment, validity and AG prerequisite

> **D-546 controlled clarification:** The eligible learner deliberately initiates FDE to start its one-year bundle period. First paid-activity access alone was not selected; interaction and trustworthy event evidence remain open. [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over conflicting older wording; no implementation or testing is authorised.

> **D-541 controlled clock reconciliation:** this successor applies the approved timing rules at stated scope, preserving earlier history and independent access/review gates. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] governs; candidate checks are unexecuted.

> **Founder-approved selected developer-facing authoring (D-460), not implementation or permission to build.** This adds bounded operational detail to the existing approved logical sources; it does not amend them. Logical components do not imply separate services, APIs, tables or technology choices. Source obligations take precedence; unresolved design matters stay open.

**Governing selected sources:** [[academy-organisation-programme-entitlement-detailed-specification|OE-08–11/16/17/19/21/25]]; [[academy-content-learning-delivery-detailed-specification|CD-04]]; [[academy-cross-system-service-contracts|SC-04–06]]. The system-design starting point is [[academy-system-and-component-architecture-v1.1|A11]]; details and checks below are limited to the stated scope, not a full source audit.

## Operations and boundaries

| Operation | Necessary trusted facts / actor | Required outcome | Failure, exception or unresolved design |
|---|---|---|---|
| Purchase and grant eligibility | Verified payment/appropriate organisation facts and account/programme selection | AG may be bought separately; FDE learner purchase is AG + FDE bundle. Payment is a fact for separate entitlement evaluation, not completion. | No invented prices or payment interface; FDE FQP experienced entry follows separate rules. OE-08/21; PC-06; SC-05. |
| Start and track validity | Valid learner/account, accepted invitation where sponsored, applicable entitlement and chosen programme version | Direct AG one-year validity starts at purchase; sponsored AG begins at that learner’s invitation acceptance; FDE in a direct or sponsored bundle begins when the learner deliberately initiates FDE after eligibility is confirmed (D-546). Free preview does not start paid validity; activation/access checks remain independent. | Trustworthy FDE start evidence and interaction, time zone, expiry and exceptions are open. Preserve same-account/programme-version free progress when purchased. OE-10/11. |
| Decide preview versus later study | Verified email, request type, lesson and current applicable context | First two AG/FDE written/prepared-audio lessons follow free access rules without teaching Tutor. FDE beyond preview needs verified full Quintuple AG completion including formal requirements plus relevant entitlement. | Pending certificate alone is not a block once full completion verified; external credential is not substitute. If required facts/check unavailable, block only affected access and provide resolution route. OE-09; CD-04; SC-06. |
| Suspend / expire / retain certificate | Current programme state and authorised change | Suspension does not automatically pause validity or calculate removal credit; expiry does not remove independently retainable earned certificate access. | Notice, approved exceptions and post-departure identity process remain open; no inferred extension. OE-16/17. |

## Invariants and data boundaries

- Keep purchase, invitation acceptance, programme start, verified full completion, certificate issuance, FQP qualification and assignment distinct. A pending certificate can coexist with a verified full AG completion fact.
- FDE FQP experienced-entry eligibility uses its own application and practical pre-check, and is not the FDE learner-study gate. AG FQP study needs verified full AG completion including formal requirements.
- Do not impose prior AI/governance experience for AG or prior programming experience for FDE as a general entry requirement (OE-25); programme-specific requirements still apply.

## Candidate acceptance scenarios — not executed

1. Verified free user without AG completion requests first two FDE lessons, then later lesson → free preview subject to its rules; later study blocked without verified full completion and applicable entitlement (OE-T09/SC-T07).
2. Completion fully verified but certificate not yet issued → pending issuance alone does not block eligible later FDE study (CD-T04).
3. Learner buys a direct bundle but has not started FDE → direct AG validity begins at purchase; FDE begins when the learner starts FDE. Do not infer AG completion or activation from purchase (OE-T08/T10; D-541).
4. A sponsored seat is suspended then restored → do not calculate removal credit or assume validity automatically paused (OE-T16).

## Dependencies and decision boundary

The later data dictionary must define independently authorised facts, relationships, lifecycle and retention; later contracts must define trusted ownership, concurrency, duplicate prevention and honest outcomes without changing the requirements above. Privacy/security review, specific model and provider choices, exact schema, protocols and operational design are separate. Required tests and Founder approval of development remain later. Programme and tutor-script source files are complete/locked inputs, not reopened by this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing component responsibilities, exceptions and candidate scenarios. |
| v1.0 | 2026-11-23 | Founder approved this selected component authoring or working plan (D-460); build, operational actions and later outputs remain separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-541 clock clarification at stated scope; preserve predecessor and separate access, review and verification gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Apply D-546 FDE start clarification at stated scope; predecessor and separate review gates preserved. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier files in this version family were deleted after comparison; no duplicate or archive copies remain in the Vault. This filename cleanup does not change requirements or approval scope.
