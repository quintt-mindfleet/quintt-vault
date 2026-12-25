---
title: "Academy — Product interaction specifications batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-experience-interaction-batch]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-user-experience-and-journeys]]", "[[academy-product-scope-and-first-release-boundary]]", "[[academy-experience-identity-onboarding]]", "[[academy-experience-catalogue-purchase]]", "[[academy-experience-learner-home|academy-experience-learner-home-v1.0 (current file; historical reference v1.0)]]", "[[academy-experience-lesson-delivery]]", "[[academy-experience-tutor-memory]]", "[[academy-experience-organisation-verification]]", "[[academy-experience-organisation-seats-invitations]]", "[[academy-experience-sponsored-learner-reporting]]", "[[academy-experience-assessment-certification]]", "[[academy-experience-faculty-qualification-work]]", "[[academy-experience-support-notices-continuity]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-interaction-batch.md"
tags: [academy, product-experience, interaction-specification, locked]
---

# Product interaction specifications batch

> **Founder-approved interaction requirements at stated scope (D-468).** Source documents prevail. These are not approved UI, visual designs, exact fields, technical stack, implemented screens, tests or permission to build. Outstanding decisions are not silently selected.

## Purpose and reading order

These 12 approved files translate the approved [[academy-user-experience-and-journeys|user journeys]] and selected component requirements into implementable interaction states, observable outcomes and candidate checks. They cover what is shown, what the user can request, what needs independent authorisation and what happens if a result is missing or denied. They are **not** a pixel-level design, a decision on onboarding fields or proof that all requirements have been captured. Read the specific source for its full rules; later decisions prevail.

| Interaction file | Primary user / intent |
|---|---|
| [[academy-experience-identity-onboarding|Identity, verification and onboarding]] | Direct and sponsored users establish the correct account and context |
| [[academy-experience-catalogue-purchase|Catalogue, purchase and payment]] | Explore eligible offerings and understand payment |
| [[academy-experience-learner-home|Learner home, progress and expiry (current file; historical reference v1.0)]] | Learner sees truthful progress and available next steps |
| [[academy-experience-lesson-delivery|Lesson, audio and programme access]] | Learner reads, listens and understands gated access |
| [[academy-experience-tutor-memory|Tutor interaction and learner memory]] | Entitled learner uses disclosed AI and controls memory |
| [[academy-experience-organisation-verification|Organisation registration and verification]] | Organisation representative sees verification state |
| [[academy-experience-organisation-seats-invitations|Organisation seats, credit and invitations]] | Authorised representative buys, reserves and manages seats |
| [[academy-experience-sponsored-learner-reporting|Sponsored learner and organisation reporting]] | Sponsored learner and representative see appropriately scoped status |
| [[academy-experience-assessment-certification|Assessment, results and certificates]] | Learner and human reviewer handle formal assessment |
| [[academy-experience-faculty-qualification-work|Faculty qualification and assigned review work]] | Candidate and assigned personnel handle distinct qualification/work roles |
| [[academy-experience-support-notices-continuity|Support, notices and continuity]] | User requests support and receives honest continuity notices |

## Shared interaction contract

1. Each screen or action must obtain the actual account, role, organisation, resource and current policy/entitlement from trusted authorities. Hiding a button is not enforcement; switching context grants nothing and never transfers personal records.
2. Show accurate **loading, empty, ready, restricted, pending, failed and outcome-unknown** states where relevant. Tell the user the next permitted step; a click, queued notice, submission attempt or client success is not proof of a durable action.
3. A retry must not duplicate a payment, invitation reservation, submission or other material effect. Pending/unknown remains visibly distinct from failure or success until authoritative reconciliation.
4. Give keyboard-accessible controls, understandable labels, screen-reader-friendly structure, readable text and written alternative to audio. Define measurable accessibility acceptance separately; no standard/conformance level is selected here.
5. Show only authorised information; do not expose hidden account existence, private chats, answers, faculty notes or credentials. Share minimum information needed for support/handoff with applicable consent. Avoid unsupported response-time promises.
6. Written English teaching and approved separate scripts remain authoritative locked inputs. These screens must consume them, not silently modify curriculum or assessment. Localisation, mandatory fields, provider, UI technology, screen arrangement, legal wording and exact accessibility target remain open.

Every candidate check in this batch is **unexecuted**. Current permissions, evidence access and change authority remain independent of the UI. #648 and the separate AG controlled amendment are pending and not approved by this batch.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded interaction states and unexecuted acceptance examples. |
| v1.0 | 2026-11-23 | Founder approved this selected interaction authoring at stated scope (D-468); open choices and checks remain. |
