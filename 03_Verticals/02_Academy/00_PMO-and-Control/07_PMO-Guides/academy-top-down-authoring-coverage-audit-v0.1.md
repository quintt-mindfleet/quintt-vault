---
title: "Academy — Top-down authoring coverage audit"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-component-specification-authoring-plan-v1.0]]", "[[academy-pmo-authoring-dashboard-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/07_PMO-Guides/academy-top-down-authoring-coverage-audit-v0.1.md"
tags: [academy, audit, authoring, architecture, coverage, draft]
---

# Top-down authoring coverage audit

> **Later status (D-471):** Founder approved the 12 communications drafts at stated scope; controlled version promotion is pending. The counts and review-action statements below are the earlier audit snapshot, not current pending-approval counts. Architecture locations are now mapped in [[academy-architecture-reorganisation-relocation-manifest-v0.1|the relocation manifest]].

## Answer and counting rules

Founder direction: architecture → system and component specifications → data models and contracts → PostgreSQL schema/table requirements; implementation discussion follows authoring. This is a draft evidence-based working audit, not an approval or readiness determination. The approved architecture is an initial logical baseline, not an approval of a specific implementation or complete schema.

**Counted baseline: 53 distinct current files: 41 approved/locked and 12 draft.** They comprise the 11 system specs, 11 grouped component specs, five logical data dictionaries, five PostgreSQL-oriented data designs, four logical operation contract groups, four detailed operation contract groups, one shared convention, and the 12-file communications batch. This is an explicit selected baseline, **not** the total Academy vault: extra detailed specs, interaction, operations, infrastructure, system architecture and programme files exist and are referenced below. Exclude archives, proposals, index duplicates and older versions; shared files count once. The communications index is one of the 12 and is not itself a functional contract. Locked = approved at stated scope, not fully resolved. Draft = authored, not approved.

**Still to complete: 12 existing draft communications files require Founder review.** One concrete downstream authoring gap is identifiable: communications-specific record/operation design is not explicitly detailed in the selected data/contract designs, notwithstanding the generic dispatch intent. The proposed way to cover that gap is **one new integrated communications data-and-operation design file**, for review; it is a grouping proposal, not an approved mandatory file or final estimate. The current minimum working list is therefore **13 file actions: 12 existing files to review plus 1 proposed new file**. Review of an existing file may lead to a controlled successor or no change; do not add those future version files again to the action count. **13 is not the total remaining authoring count:** clause-level completeness and choices below can require amendments or additional files. It would be misleading to say there are exactly 13 or zero remaining new files. Earlier AG amendment and six #648 files are separately pending, not automatically part of this minimum or prerequisites.

## 1. Architecture → system specifications

Every named system in the approved integrated responsibility register has one corresponding current locked architecture file and one current locked initial specification. Coverage means a file exists for that system; not every requirement or exception has been verified to be fully specified.

| System | Approved system architecture | Approved system specification |
|---|---|---|
| SYS-01 | [[academy-sys-01-identity-access-architecture-v1.0|identity-access]] | [[academy-sys-01-identity-access-specification-v1.0|initial specification]] |
| SYS-02 | [[academy-sys-02-persona-workforce-architecture-v1.0|persona-workforce]] | [[academy-sys-02-persona-workforce-specification-v1.0|initial specification]] |
| SYS-03 | [[academy-sys-03-learner-organisation-architecture-v1.0|learner-organisation]] | [[academy-sys-03-learner-organisation-specification-v1.0|initial specification]] |
| SYS-04 | [[academy-sys-04-programme-entitlements-architecture-v1.0|programme-entitlements]] | [[academy-sys-04-programme-entitlements-specification-v1.0|initial specification]] |
| SYS-05 | [[academy-sys-05-content-delivery-architecture-v1.0|content-delivery]] | [[academy-sys-05-content-delivery-specification-v1.0|initial specification]] |
| SYS-06 | [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|ai-teaching-knowledge]] | [[academy-sys-06-ai-teaching-knowledge-specification-v1.0|initial specification]] |
| SYS-07 | [[academy-sys-07-assessment-faculty-architecture-v1.0|assessment-faculty]] | [[academy-sys-07-assessment-faculty-specification-v1.0|initial specification]] |
| SYS-08 | [[academy-sys-08-support-governance-architecture-v1.0|support-governance]] | [[academy-sys-08-support-governance-specification-v1.0|initial specification]] |
| SYS-09 | [[academy-sys-09-trace-safety-architecture-v1.0|trace-safety]] | [[academy-sys-09-trace-safety-specification-v1.0|initial specification]] |
| SYS-10 | [[academy-sys-10-payments-communications-architecture-v1.0|payments-communications]] | [[academy-sys-10-payments-communications-specification-v1.0|initial specification]] |
| SYS-11 | [[academy-sys-11-infrastructure-operations-architecture-v1.0|infrastructure-operations]] | [[academy-sys-11-infrastructure-operations-specification-v1.0|initial specification]] |

## 2. Architecture components → specification → downstream design

All 26 logical CMP responsibilities have an approved grouped component specification: 11 files, not 26 separate services. The family links below identify *relevant starting evidence*, not a claim that every fact, operation or screen is fully mapped. Each data family has a logical dictionary and a detailed design; each contract family has a logical and detailed contract. “Shared only” and “none identified” expose gaps rather than forcing every component into a database table. See the family inventory immediately after the table.

| Component | Approved grouped component specification | Relevant data/design family | Relevant contract family | Audit finding / completion work |
|---|---|---|---|---|
| CMP-01 Human sign-in | [[academy-component-spec-identity-context-v1.0|identity-context]] | [[academy-data-design-identity-organisation-v1.1|identity-organisation]] | [[academy-contract-design-identity-policy-v1.1|identity-policy]] | Provider mapping and human/account relationships open. |
| CMP-02 Persona/service identity | [[academy-component-spec-identity-context-v1.0|identity-context]] | [[academy-data-design-persona-safety-v1.1|persona-safety]] | [[academy-contract-design-persona-safety-v1.1|persona-safety]] | Shared actor/persona references; credential and identity lifecycle specifics open. |
| CMP-03 Policy enforcement | [[academy-component-spec-policy-enforcement-v1.0|policy-enforcement]] | [[academy-data-design-identity-organisation-v1.1|identity-organisation]] | [[academy-contract-design-identity-policy-v1.1|identity-policy]] | Context/policy operations exist; complete per-record/action policy catalogue missing. |
| CMP-04 Account and organisation | [[academy-component-spec-accounts-organisations-v1.0|accounts-organisations]] | [[academy-data-design-identity-organisation-v1.1|identity-organisation]] | [[academy-contract-design-identity-policy-v1.1|identity-policy]] | Account and role records exist; verification decision and all recovery transitions need completeness trace. |
| CMP-05 Invitations and assignments | [[academy-component-spec-invitations-seats-v1.0|invitations-seats]] | [[academy-data-design-entitlement-payment-v1.1|entitlement-payment]] | [[academy-contract-design-organisation-payment-v1.1|organisation-payment]] | Invitation/seat records and operations exist; assignment/cohort coverage needs trace. |
| CMP-06 Enrolment and validity | [[academy-component-spec-enrolment-eligibility-v1.0|enrolment-eligibility]] | [[academy-data-design-entitlement-payment-v1.1|entitlement-payment]] | [[academy-contract-design-organisation-payment-v1.1|organisation-payment]] | Entitlement and programme start exist; full status/expiry transitions need trace. |
| CMP-07 Seats and credits | [[academy-component-spec-invitations-seats-v1.0|invitations-seats]] | [[academy-data-design-entitlement-payment-v1.1|entitlement-payment]] | [[academy-contract-design-organisation-payment-v1.1|organisation-payment]] | Seat/credit records exist; credit calculation precision and concurrency open. |
| CMP-08 AG completion gate | [[academy-component-spec-enrolment-eligibility-v1.0|enrolment-eligibility]] | [[academy-data-design-entitlement-payment-v1.1|entitlement-payment]] | [[academy-contract-design-learning-assessment-v1.1|learning-assessment]] | Completion verification exists; evidence/conflict handling needs trace. |
| CMP-09 Content/lineage | [[academy-component-spec-content-experience-v1.0|content-experience]] | [[academy-data-design-content-learning-v1.1|content-learning]] | [[academy-contract-design-learning-assessment-v1.1|learning-assessment]] | Version records exist; publication and change lineage operations need trace. |
| CMP-10 Delivery/progress | [[academy-component-spec-content-experience-v1.0|content-experience]] | [[academy-data-design-content-learning-v1.1|content-learning]] | [[academy-contract-design-learning-assessment-v1.1|learning-assessment]] | Progress and audio records exist; delivery failures and audio publication operations need trace. |
| CMP-11 Persona lifecycle | [[academy-component-spec-persona-coordination-v1.0|persona-coordination]] | [[academy-data-design-persona-safety-v1.1|persona-safety]] | [[academy-contract-design-persona-safety-v1.1|persona-safety]] | Persona charter exists; lifecycle/model/credential records and operations need trace. |
| CMP-12 Task/handoff | [[academy-component-spec-persona-coordination-v1.0|persona-coordination]] | [[academy-data-design-persona-safety-v1.1|persona-safety]] | [[academy-contract-design-persona-safety-v1.1|persona-safety]] | Task/handoff operations exist; attempt, authorisation and retry detail needs trace. |
| CMP-13 Tutor and memory | [[academy-component-spec-tutor-retrieval-v1.0|tutor-retrieval]] | [[academy-data-design-content-learning-v1.1|content-learning]] | [[academy-contract-design-persona-safety-v1.1|persona-safety]] | Preference records and persona task exist; inspect/correct/remove/opt-out operations need trace. |
| CMP-14 Knowledge retrieval | [[academy-component-spec-tutor-retrieval-v1.0|tutor-retrieval]] | [[academy-data-design-content-learning-v1.1|content-learning]] | [[academy-contract-design-learning-assessment-v1.1|learning-assessment]] | content.retrieve exists; source permission and retrieval provenance need trace. |
| CMP-15 Assessment | [[academy-component-spec-assessment-qualification-v1.0|assessment-qualification]] | [[academy-data-design-assessment-qualification-v1.1|assessment-qualification]] | [[academy-contract-design-learning-assessment-v1.1|learning-assessment]] | Assessment and decision exist; full evidence/review workflow needs trace. |
| CMP-16 Faculty/FQP | [[academy-component-spec-assessment-qualification-v1.0|assessment-qualification]] | [[academy-data-design-assessment-qualification-v1.1|assessment-qualification]] | [[academy-contract-design-learning-assessment-v1.1|learning-assessment]] | FQP path/evidence and route exist; independent assignment/qualification transitions need trace. |
| CMP-17 Certificates/challenges | [[academy-component-spec-assessment-qualification-v1.0|assessment-qualification]] | [[academy-data-design-assessment-qualification-v1.1|assessment-qualification]] | [[academy-contract-design-learning-assessment-v1.1|learning-assessment]] | Certificate/challenge records exist; issuance, verification and challenge transitions need trace. |
| CMP-18 Support | [[academy-component-spec-support-safety-v1.0|support-safety]] | [[academy-data-design-persona-safety-v1.1|persona-safety]] | [[academy-contract-design-persona-safety-v1.1|persona-safety]] | Support request exists; detailed handoff and human-status operations need trace. |
| CMP-19 Governance/denial | [[academy-component-spec-support-safety-v1.0|support-safety]] | [[academy-data-design-persona-safety-v1.1|persona-safety]] | [[academy-contract-design-persona-safety-v1.1|persona-safety]] | Denial event/review exist; review/execution and governance advice need completeness trace. |
| CMP-20 Trace | [[academy-component-spec-support-safety-v1.0|support-safety]] | [[academy-data-design-persona-safety-v1.1|persona-safety]] | [[academy-contract-design-persona-safety-v1.1|persona-safety]] | Trace event exists; correction/disposal, integrity and retention detail needs trace. |
| CMP-21 Pause/incidents | [[academy-component-spec-support-safety-v1.0|support-safety]] | [[academy-data-design-persona-safety-v1.1|persona-safety]] | [[academy-contract-design-persona-safety-v1.1|persona-safety]] | Pause/restart exist; incident evidence and safe-stop/unstoppable effects need trace. |
| CMP-22 Payment | [[academy-component-spec-payments-operations-v1.0|payments-operations]] | [[academy-data-design-entitlement-payment-v1.1|entitlement-payment]] | [[academy-contract-design-organisation-payment-v1.1|organisation-payment]] | Payment records and confirm exist; reconciliation/dispute operations need trace. |
| CMP-23 Notices | [[academy-component-spec-payments-operations-v1.0|payments-operations]] | [[academy-developer-design-shared-conventions-v1.1|shared only]] | None identified in four detailed groups | dispatch_intent is generic; no explicit notice/template/recipient/attempt records or notice operations in named detailed designs; draft catalogue not yet mapped. |
| CMP-24 Protected files/model interfaces | [[academy-component-spec-payments-operations-v1.0|payments-operations]] | [[academy-developer-design-shared-conventions-v1.1|shared only]] | None identified in four detailed groups | object_reference exists; file/model access operations and independent boundary detail need trace; not every external object belongs in PostgreSQL. |
| CMP-25 Operations/recovery | [[academy-component-spec-payments-operations-v1.0|payments-operations]] | [[academy-developer-design-shared-conventions-v1.1|shared only]] | None identified in four detailed groups | Operations requirements exist; backup/recovery/monitoring records and operations need assessment, not automatic PostgreSQL tables. |
| CMP-26 Experiences | [[academy-component-spec-content-experience-v1.0|content-experience]] | [[academy-data-design-content-learning-v1.1|content-learning]] | [[academy-contract-design-learning-assessment-v1.1|learning-assessment]] | Progress and lesson contracts exist; role-specific views and their data/operations need trace. |

## 3. Counted data, contracts and schema evidence

| Family | Logical data dictionary | PostgreSQL-oriented record design | Logical contract | Detailed contract |
|---|---|---|---|---|
| identity-organisation | [[academy-data-dictionary-identity-organisation-v1.0|dictionary]] | [[academy-data-design-identity-organisation-v1.1|record design]] | [[academy-operation-contracts-identity-policy-v1.0|logical operations]] | [[academy-contract-design-identity-policy-v1.1|detailed operations]] |
| entitlement-payment | [[academy-data-dictionary-entitlement-payment-v1.0|dictionary]] | [[academy-data-design-entitlement-payment-v1.1|record design]] | [[academy-operation-contracts-organisation-payment-v1.0|logical operations]] | [[academy-contract-design-organisation-payment-v1.1|detailed operations]] |
| content-learning | [[academy-data-dictionary-content-learning-v1.0|dictionary]] | [[academy-data-design-content-learning-v1.1|record design]] | [[academy-operation-contracts-learning-assessment-v1.0|logical operations]] | [[academy-contract-design-learning-assessment-v1.1|detailed operations]] |
| assessment-qualification | [[academy-data-dictionary-assessment-qualification-v1.0|dictionary]] | [[academy-data-design-assessment-qualification-v1.1|record design]] | [[academy-operation-contracts-learning-assessment-v1.0|logical operations]] | [[academy-contract-design-learning-assessment-v1.1|detailed operations]] |
| persona-safety | [[academy-data-dictionary-persona-safety-v1.0|dictionary]] | [[academy-data-design-persona-safety-v1.1|record design]] | [[academy-operation-contracts-persona-safety-v1.0|logical operations]] | [[academy-contract-design-persona-safety-v1.1|detailed operations]] |

Learning/assessment contract files appear twice in the table but are each counted once. The [[academy-developer-design-shared-conventions-v1.1|shared design]] additionally describes actor, object reference, operation receipt and generic dispatch intent. Its candidate policies are not a complete per-table SQL policy set.

The five record-design files contain **39 named candidate record rows**, plus **4** shared rows: **43 proposed record structures**, not 43 approved final tables. Names, keys, constraints, storage placement and several fields remain proposals. The four detailed operation groups contain **29 named operation rows**; these are scoped examples, not proof of complete contract coverage. Neither number establishes how many physical tables or APIs will ultimately be needed. A complete schema must link each necessary fact and operation to its source, entities and relationships, required fields, constraints, transitions, access and retention decisions; some logical records may share a table or live outside PostgreSQL. Existing PostgreSQL policy requirements do not yet constitute complete executable DDL or per-table enforcement.

### Concrete cross-layer gap: communications

[[academy-communications-specification-batch-v0.1|The 12-file communications batch]] is draft and introduces message purpose, recipient resolution, template/version, delivery intent, attempts, state and uncertainty. The shared `dispatch_intent` provides an initial generic record, and the [[academy-communications-delivery-contract-v0.1|draft delivery contract]] specifies functional behaviour; neither is a complete mapped physical record and operation design for all those message concepts. Proposed new single design file should trace the approved communications requirements and, if approved, the draft catalogue to existing shared structures, propose only necessary new/extended records and operations, and explicitly preserve send-time permission checks, status uncertainty, deduplication, minimisation and undecided retention. Do not assume that every concept requires its own table or that this file is approved.

## 4. Other architecture lenses and supporting specifications

The system/CMP register is the finite primary denominator; it does **not** establish that each clause of these other architecture documents has already been traced to a complete spec and schema. The following are cross-cutting lenses, not extra systems or automatic extra files:

| Approved architecture lens | Existing downstream starting point | Required completeness review |
|---|---|---|
| [[academy-operating-architecture-v1.1|Operating architecture]] | SYS-01–11 and CMP-01–26 above | Check roles, governance and handoffs across the system boundaries. |
| [[academy-authorization-architecture-v1.2|Authorization architecture]] | [[academy-postgresql-enforcement-policy-design-v1.2|Policy design]] and identity/policy family | Trace each current access matrix/action to policy, data and failure rules; independent file/action controls. |
| [[academy-persona-foundation-architecture-v1.0|Persona foundation]] | Persona coordination, support/safety and persona design | Review persona, tool, model and identity lifecycle; keep independently authorised controls. |
| [[academy-learning-experience-architecture-v1.2|Learning experience]] | Content/experience and Tutor component specs; [[academy-experience-interaction-batch-v1.0|interaction batch]] | Check scoped journeys, empty/failure states and corresponding facts and operations. |
| [[academy-programme-and-content-architecture-v1.3|Programme and content]] | Content and learning dictionary/design; locked programme and script inputs | Check version, publication, language and audio lineage; do not rewrite approved teaching. |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment and certification]] | Assessment/FQP component, dictionary and design | Trace evidence, human authority, certificates, challenges and current decisions; AG amendment remains separate. |
| [[academy-tutor-architecture-v1.2|Tutor architecture]] | Tutor/retrieval spec, memory and persona designs | Trace teaching context, memory controls, uncertainty, re-engagement and protected retrieval. |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus and persona knowledge]] | Tutor/retrieval and independent policy requirements | Trace each knowledge source/category to authorised use, retrieval and publication restrictions. |

Other approved supporting cohorts include [[academy-observability-operations-batch-v1.1|12 observability/operations documents]], [[academy-experience-interaction-batch-v1.0|12 interaction documents]], and [[academy-infrastructure-design-batch-v1.0|12 infrastructure documents]]. Their inclusion in the vault does not make them extra files in the 53-file selected count, nor mean they require PostgreSQL tables. Functional and legal/retention decisions, thresholds and safety controls remain open as their own sources state.

## 5. Recommended completion method and limits

1. **Review existing communication drafts** and decide whether to approve, revise or defer; create the proposed single data/contract design if needed after review. Approval of a draft is not execution authority.
2. **Complete clause-by-clause traces** of the eight cross-cutting architecture lenses and all SYS/CMP responsibilities to relevant existing specs, logical facts, detailed records and operation contracts. The matrix above is at responsibility/selected-design level, not a clause-level proof. Identify exact missing facts, operations, constraints and failures before proposing additions. Determine which design documents need controlled successors, and group genuinely new gaps into the fewest coherent files. This audit does not claim those counts are already known.
3. **Consolidate schema requirements**: candidate record inventory, relationships, lifecycle, keys and invariants, access/policy matrix, storage boundaries and explicitly unresolved decisions; propose a final PostgreSQL table inventory only when those traces are complete. Do not write SQL, create a database or silently decide technical choices.
4. **Refresh the file-action count** and present the full trace and proposed deliverables for Founder review. Separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG proposal]] and [[academy-a11-authority-followup-batch-v0.1|#648 follow-up]] need independent disposition; they are not counted as mandatory new work.

This audit checked current filenames, frontmatter statuses and selected system/component, dictionary, detailed design and contract rows, plus headings and source relationships of the listed architecture lenses. It did **not** independently trace every architecture clause or every approved supplementary spec, nor certify semantic completeness, security, law, production operations, executable schema or tests. Some proposed structures represent shared or external resources and require design decisions. No programme/tutor scripts, current locked source files, live data or infrastructure were changed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted architecture-to-component, data and contract audit, bounded counts, demonstrated communications gap and next trace work; no approval or implementation. |
| v0.1 | 2026-11-23 | Added later communications approval and relocation status; historical audit counts retained. |
