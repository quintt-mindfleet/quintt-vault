---
title: "Academy — Component, Data and Contract Authoring Plan"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-component-specification-authoring-plan-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-authoring-tracker-v0.1]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/02_Authoring/academy-component-specification-authoring-plan-v1.0.md"
tags: [academy, pmo, developer-requirements, authoring, locked]
---

# Component, data and contract authoring plan

> **Founder-approved working cohort (D-460), not a complete redesign denominator or readiness claim.** Founder directed that we finish developer-facing specifications/components and then the detailed data model and contracts, before discussing build designs, producing development-readiness files, configuring a local environment and beginning development (D-459). Programme and tutor-script files are complete, locked inputs; no routine re-review or amendment is required. Initial A11 is approved with conditions; do not silently waive a genuinely unresolved current-source conflict.

**Current progress:** follow the [[academy-authoring-tracker-v0.1|living authoring tracker]]; the table below records the plan at approval, not the live state of later drafts.

## Working deliverable list

At approval this plan proposed **20 substantive files** for the present requirements-authoring scope: five component files approved (D-460) and **15 then proposed**. The count excludes this plan, already-approved specifications and any controlled amendments or additional files that a genuine gap may require. It is a transparent working proposal, **not** proof that exactly 15 files remain across the entire redesign. Grouping can change after review. Existing documents should be reused; if one already meets a need, record its evidence instead of writing a duplicate.

| ID | Deliverable | Components / scope | Current state |
|---|---|---|---|
| CS-01 | [[academy-component-spec-identity-context-v1.0|Human and persona identity]] | CMP-01/02 | Approved at stated scope (D-460). |
| CS-02 | [[academy-component-spec-policy-enforcement-v1.0|Policy and independent enforcement]] | CMP-03 | Approved at stated scope (D-460). |
| CS-03 | [[academy-component-spec-accounts-organisations-v1.0|Accounts, organisation and delegation]] | CMP-04 | Approved at stated scope (D-460). |
| CS-04 | [[academy-component-spec-invitations-seats-v1.0|Invitations, seats and credits]] | CMP-05/07 | Approved at stated scope (D-460). |
| CS-05 | [[academy-component-spec-enrolment-eligibility-v1.0|Enrolment, validity and eligibility]] | CMP-06/08 | Approved at stated scope (D-460). |
| CS-06 | Content, audio, progress and experience | CMP-09/10/26 | Proposed; use approved programme/scripts as inputs, not reopen them. |
| CS-07 | Persona lifecycle, tasks, tools and handoffs | CMP-11/12 | Proposed; individual authority and separate credentials. |
| CS-08 | Tutor interaction and protected retrieval | CMP-13/14 | Proposed; entitlement, content boundaries and optional memory. |
| CS-09 | Assessment, qualification, certificate and challenge | CMP-15/16/17 | Proposed; approved programme standards govern; no routine programme review. |
| CS-10 | Support, denial, trace and safety | CMP-18/19/20/21 | Proposed; distinguish actual denial, failed checks and safe pause. |
| CS-11 | Payment, notices, storage and operations | CMP-22/23/24/25 | Proposed; separate verified facts, financial actions and independent boundaries. |
| DM-01 | Identity, account and organisation data dictionary | Account, email, role, delegation and verification facts | Proposed; detailed logical data, not physical schema approval. |
| DM-02 | Invitation, seat, entitlement and payment data dictionary | Reservations, programme-specific credits, verified payment and validity | Proposed; exact unknown clocks, values and accounting remain open. |
| DM-03 | Content, progress, memory and audio data dictionary | Approved content version/lineage, progress and optional preferences | Proposed; programme/script text remains locked. |
| DM-04 | Assessment, FQP and certification data dictionary | Submissions, authorised reviews, role decisions and certificate records | Proposed; separate learner and candidate evidence. |
| DM-05 | Persona, support, trace and safety data dictionary | Task, handoff, actual denial, decision and pause facts | Proposed; minimum necessary records, not a full-chat repository. |
| CT-01 | Identity, context and policy operation contracts | Trusted actors/context and independently enforced actions | Proposed; build transport, identity provider and exact formats open. |
| CT-02 | Organisation, invitation, entitlement and payment contracts | Request, verification, reservations, duplicate and uncertain outcomes | Proposed; design required safe outcomes without selecting provider mechanics. |
| CT-03 | Learning, content, assessment and FQP contracts | Approved content, access, evidence and human decisions | Proposed; preserve programme standards and distinct roles. |
| CT-04 | Persona, support, trace and safety contracts | Task/handoff, denial, action, incident and recovery | Proposed; no inherited permission or invented outage bypass. |

## Completion rules and order

1. **Component specification:** each grouped file states supported operations, trusted facts, required outcomes, exceptions and unexecuted candidate scenarios; it links current approved requirements. A component is a responsibility, not a mandated separate service. Identify unresolved design choices instead of inventing them.
2. **Detailed data model:** for each family, define logical entities, relationships, fields/facts, requiredness or conditionality where justified, uniqueness/invariants, lifecycle, access and open retention/rights questions. Distinguish proposed design from Founder-approved requirements. SQL, migrations, live data, physical storage and production choices are not implied.
3. **Contracts:** define sender/receiver responsibility, trusted inputs, independent authorisation, outputs, error and retry/duplicate behaviour and candidate cases. Protocols, endpoints and build designs can be discussed later; do not silently decide them now.
4. **Closure:** once all needed requirement deliverables have been authored and reviewed, present a consolidated requirements handoff and genuine unresolved decisions. Then separately discuss build designs and author development-readiness files. Configure local development and start development only with separate authorisation. Do not require operational test evidence merely to draft requirements or continue A12 authoring.

## Baseline and exceptions

- The approved [[academy-logical-data-lifecycle-specification-v1.2|logical data lifecycle]] and [[academy-cross-system-service-contracts-v1.2|initial logical contracts]] already exist. The work above deepens those foundations rather than claiming data/contract thinking has never begun.
- The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG learner-assessment amendment]] and [[academy-a11-authority-followup-batch-v0.1|previous review batch]] remain separate, unapproved drafts. Neither is a prerequisite invented by this plan. Existing approved learner programme and tutor-script content is not being revised.
- A genuine material conflict in current sources still requires an exact scoped proposal and Founder approval; do not change locked files silently. No developer environment, system, provider, database, audio or learner activity is authorised.
- Capacity, delivery dates, total redesign percentage and final number of additional amendments are unknown. This list is an authoring proposal, not a sprint or staffing commitment.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed a finite component/data/contract authoring cohort and drafted its first five component files, reflecting Founder direction D-459. |
| v1.0 | 2026-11-23 | Founder approved this selected component authoring or working plan (D-460); build, operational actions and later outputs remain separate. |
