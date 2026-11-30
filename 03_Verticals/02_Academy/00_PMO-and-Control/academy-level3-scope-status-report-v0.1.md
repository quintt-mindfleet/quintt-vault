---
title: "Academy — Level 3 scope status report"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/academy-level3-scope-status-report-v0.1.md"
tags: [academy, level-3, status, scope, review, draft]
---

# Level 3 scope status — requested Founder overview

This is a management assessment against the twelve agreed Level 3 scope areas, not a new approval, exhaustive clause-by-clause audit, delivery plan or development instruction. It draws on the [[academy-level3-grouped-coverage-inventory-v0.1|184-group queue]], [[academy-level3-existing-document-inventory-v0.1|original document inventory]], [[academy-level3-six-remaining-groups-and-system-handoff-review-v1.0|approved six-group selected review]], current controlled detailed specifications and separately governed data/contract design. The original inventory was a **historical snapshot of 111 candidate files**, not a present document count, nor 111 approved requirements. Areas overlap and are not separately counted: an area being “specified in part” does not mean all of its atomic requirements or downstream artifacts are verified.

## Summary

- **184 grouped Level 2 requirements:** 179 match their named grouped wording in approved Level 3 material (**C**); 5 remain unverified (**U**); 0 are presently classified D, N or M. These are grouped coverage statuses, **not** the number or percentage of atomic requirements, files, build readiness or passed tests. U is incomplete evidence, not necessarily a missing document. No unapproved Level 3 handoff batch is currently associated with a queue group; the separately pending P005 proposal is not silently closed.
- **Architecture and specifications exist:** nine Level 1 foundations; an approved Level 2 map of 11 systems and 26 components; 11 locked initial system requirement sets plus component/specification families and subsequent controlled detailed specifications. Their selected relationships have been traced, not every component clause or directional interface reconciled.
- **Coverage is substantial but not final:** all twelve areas have relevant material; none is asserted fully verified end-to-end. Six groups still need specific evidence or decisions, and independently governed privacy/legal, security, operational and release gates remain open.
- **D-524:** the approved, narrow routine-persona-review wording is integrated in [[academy-corpus-and-persona-knowledge-boundary-v1.2|Corpus v1.2]]. Its predecessor is preserved; this correction alone did not close COR-18 or PER-25. A later [[academy-level3-corpus-persona-closure-comparison-v0.1|item-by-item comparison]] closes COR-18 at grouped documentation scope only; PER-25 remains U. No candidate acceptance check has been executed merely because it is documented.

## Area-by-area status

| Agreed Level 3 area | What exists and is approved or drafted | What remains to complete or verify |
|---|---|---|
| Systems and components | Approved [[academy-system-and-component-architecture-v1.1|11-system/26-component map]], 11 initial system specifications and component specifications; [[academy-level3-six-remaining-groups-and-system-handoff-review-v1.0|selected cross-layer trace]] links every system and component identifier to examples. | **Partial.** OP-02: complete clause-by-clause responsibilities, dependencies and directional handoffs across the 26 components and current downstream specs; identifier presence is not semantic verification. |
| User journeys and workflows | Approved selected lifecycles such as [[academy-learning-content-eligibility-lifecycle-v1.0|learning and eligibility]], [[academy-organisation-seat-invitation-lifecycle-v1.0|organisation invitations]], [[academy-formal-assessment-human-decision-lifecycle-v1.0|formal assessment]] and [[academy-orbi-human-support-handoff-lifecycle-v1.0|support handoff]], plus current Identity, Organisation, Assessment and Support specifications. | **Partial.** Reconcile end-to-end paths and exception states for every role, account and programme; actual UI, human capacity, handoff contracts and operational procedures remain open. Existing lifecycles are selected logical authoring, not proof every journey is complete. |
| Rules and decisions | Current [[academy-identity-account-access-detailed-specification-v2.7|Identity]], [[academy-organisation-programme-entitlement-detailed-specification-v1.7|Organisation]] and [[academy-payments-communications-detailed-specification-v1.2|Payments]] contain role/action conditions, credits, FDE eligibility, timings and payment distinctions; approved source cells and controlled handoffs are preserved. | **Partial.** AUT-21: independently reconcile negative cases, timing and consumer semantics; decide actual delegation, calculation weights, legal/financial terms, exception and recovery policy. Exact source matrix is not evidence that enforcement exists. |
| AI personas and Tutor | [[academy-persona-workforce-coordination-detailed-specification-v1.4|Persona Workforce]], [[academy-ai-teaching-knowledge-detailed-specification-v2.1|AI Teaching]], approved charters/tool boundaries and [[academy-corpus-and-persona-knowledge-boundary-v1.2|Corpus v1.2]] specify independent authority, learner context, denied requests, human decisions and review. | **Partial.** PER-25 and COR-18: inventory and reconcile remaining charter/scope/source conflicts, classifications, providers and approvals. Exact tools, review sampling, human capacity and operational evidence remain open. Routine-authorised response direction is clarified; actual denials and designated human reviews remain governed. |
| Content and learning | [[academy-content-learning-delivery-detailed-specification-v2.1|Content v2.1]] covers source/version, sequence, preview, lessons, activities, progress, corrections and continuity; actual [[ag-graduate-capability-map-v1.0|AG]] and [[fde-graduate-capability-map-v0.1|FDE]] capability maps and selected traces exist. | **Partial.** LEA-07: verify actual lesson/activity clauses and learner-facing objectives and completion expectations against each existing map; accessibility, workload, localisation, source/rights and publication need further review. Neither programme map is missing. |
| Assessment and certification | [[academy-assessment-faculty-certificate-detailed-specification-v2.3|Assessment v2.3]] covers assigned independent human decisions, evidence, feedback/challenge and certificates; AG and FDE programme-specific rules are distinct. | **Partial.** ASS-01: trace actual capabilities to current standards and formal evidence for each programme; reconcile older sources, reviewer capacity, fair challenge, retention and accessibility. [[academy-p005-assessment-format-controlled-amendment-proposal-v0.1|P005 historical-format proposal]] remains separately pending. |
| Communications | Approved [[academy-payments-communications-detailed-specification-v1.2|Payments and Communications]] specifies core notice, recipient and privacy boundaries. Topic-specific [[academy-communications-specification-batch-v0.1|communications batch]] and individual message requirements cover accounts, invitations, assessment, support and other triggers. | **Partially drafted.** The individual communications files and common delivery contract in `06_Specifications/Communications` are draft v0.1, not all approved final copy or validated delivery contracts. Complete trigger/recipient coverage, actual wording, channels, accessibility, timing, consent/legal review and failure handling. |
| Data and information needs | Five locked logical dictionaries and five separately approved-at-stated-scope data design proposals exist in `07_Data-Model`; [[academy-logical-data-lifecycle-specification-v1.2|logical data lifecycle]] sets selected purpose, access and retention boundaries. | **Partial design, not implementation.** Verify every workflow's minimum data, current actor, field-level disclosure and source-to-lifecycle trace; actual retention/legal basis, rights, fields, storage, security and approved physical design remain open. The candidate records are not an exhaustive schema or executable SQL. |
| System and component handoffs | [[academy-cross-system-service-contracts-v1.2|cross-system service contract]] and four operation-contract families plus four separately approved-at-stated-scope contract-design proposals in `08_Contracts` describe selected authorities, outcomes and failures. | **Partial.** OP-02: verify every required producer/consumer, trusted context, response, ownership, exception and race condition against current specifications; selected proposed operations do not prove a complete or implementation-ready API. |
| Safety, privacy and governance | Identity, Persona, [[academy-support-governance-trace-safety-detailed-specification-v2.1|Support and Safety]], approved L3Z/L3AF/L3AH and [[academy-postgresql-enforcement-policy-design-v1.2|policy design]] cover independent checks, separation, scoped exceptions, minimised trace and reserved humans. | **Partial.** AUT-21, COR-18 and PER-25: reconcile actual protected-data classifications, permissions and legal grounds, retention, source conflicts, qualified review and independent control design. A written safeguard is not a tested control or legal clearance. |
| Failures and recovery | [[academy-learning-continuity-and-recovery-handoffs-batch-v1.0|approved continuity handoffs]], Support, payment/entitlement lifecycle and infrastructure requirements distinguish missing context, denial, unavailability, interruption and uncertain outcomes. | **Partial.** Define actual incident ownership, human routes, accessibility, durable state, retries, safe alternatives, service capacity, backup/recovery and operational evidence. No bypass or availability guarantee is inferred. |
| Acceptance and traceability | Each controlled detailed specification and batch includes source links and candidate checks; the [[academy-level3-grouped-coverage-inventory-v0.1|group queue]] and selected [[academy-level3-six-remaining-groups-and-system-handoff-review-v1.0|system/source review]] trace coverage and gaps. | **Partial.** Finish the five U groups, verify atomic conditions and cross-area duplication, complete trace links to current sources and applicable contract/data boundaries, then obtain required human/legal/security review. Candidate checks are unexecuted; no release gate has been passed by this status report. |

## Five unverified groups — work remaining

| Group | Remaining work |
|---|---|
| AUT-21 | Complete source-action, negative-case, timing and downstream consumer comparison; keep policy/legal and future test evidence distinct from documentation coverage. |
| LEA-07 | Independently trace the actual AG/FDE lesson, practice and learner-facing expectations against existing capability maps. |
| ASS-01 | Reconcile each programme's actual capability-to-formal-evidence and standard mapping, without imposing AG criteria on FDE. |
| OP-02 | Reconcile all 11 systems/26 components and their directional dependencies against applicable current detailed requirements and contract/data handoffs. |
| PER-25 | Inventory and resolve outstanding persona-source, charter and scope conflicts through controlled change; D-524 addresses one identified discrepancy only. |

## Recommended next sequence

1. Finish source-level mapping of the five remaining groups; document evidence, genuine authoring gaps, unresolved decisions and duplication separately. Do not mark a group complete because a file or candidate check exists.
2. Resolve the separately pending P005 proposal and any other identified controlled amendments with the Founder, preserving locked history; complete communications and data/contract reconciliation at their agreed destinations.
3. Recheck all twelve areas and status counts against approved sources, then present the Level 3 baseline and remaining policy/review gates for Founder acceptance. Subsequent engineering planning belongs in `09_Engineering-and-Build`; no development occurs in this work.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created a source-linked twelve-area status assessment following D-524; distinguishes grouped matches, drafts, unverified work, policy gates and unexecuted checks. |
| v0.1 | 2026-11-23 | COR-18 grouped coverage verified by item-by-item comparison; five groups remain U. Actual admission, legal, provider and source decisions remain open. |
