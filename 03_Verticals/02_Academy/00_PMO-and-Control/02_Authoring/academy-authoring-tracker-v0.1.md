---
title: "Academy — Authoring Tracker"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-system-component-tracker-v0.1]]", "[[academy-development-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/02_Authoring/academy-authoring-tracker-v0.1.md"
tags: [academy, pmo, authoring, tracker, living]
---

# Academy — Authoring Tracker

> Tracks vault **authoring and approvals**, not software implementation. The [[academy-pmo-master-index-v0.1|Master Index]] retains the full established deliverable register and decision history; this is a working summary, not a replacement or complete inventory. No schedule or authoring estimate is inferred.

| ID | Workstream | Current evidence | Status | Next step / gate |
|---|---|---|---|---|
| AUTH-01 | Academy-wide Operating Foundation | [[academy-operating-architecture-v1.1|Operating Architecture]] | Founder-approved | Maintain controlled changes. |
| AUTH-02 | Shared Persona Foundation | [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] | Founder-approved | Maintain controlled changes; individual charters separate. |
| AUTH-03 | Foundation completion | [[academy-foundation-closure-and-a11-entry-proposal-v0.1|Approved closure]] | Accepted for A11 entry | Apply D-435 to legacy applicability; preserve approved fresh foundations. |
| AUTH-04 | A11 system/component architecture | [[academy-system-and-component-architecture-v1.1|Approved initial A11 map]] and [[academy-system-specification-batch-index-v0.1|11 approved initial system designs]] | Initial logical map approved with conditions | Validate current approved-source coverage; D-435 removes legacy-only blockers. |
| AUTH-05 | Individual Academy persona charters | [[academy-persona-foundation-architecture-v1.0|Persona Foundation]]; [[academy-lumi-persona-charter-v1.0|Lumi]], [[academy-orbi-persona-charter-v1.0|Orbi]], [[academy-pris-persona-charter-v1.0|Pris]], [[academy-nex-persona-charter-v1.0|Nex]] | Four initial charters Founder-approved | Detailed tool/policy, tests and release work remain. |
| AUTH-06 | Specifications and acceptance criteria | [[academy-system-specification-batch-index-v0.1|11 approved initial system-level specifications]]; Master Index S01–S04 | Initial batch approved — not complete | Validate detailed requirements against sources; data/contracts and operational evidence remain open. |
| AUTH-07 | Data models and contracts | [[academy-data-boundaries-and-interface-contracts-draft-v1.0|Approved conceptual data and interface boundaries]]; Master Index D01–D02, C01 | Conceptual boundaries approved — not build-ready | Complete entities and individual contracts, reconcile RLS before schema decisions. |
| AUTH-08 | Build guidance, tests and release evidence | Master Index B01–B02 and release gates | Proposed | Define evidence and seek separate development/release authority. |
| AUTH-09 | AG/FDE programme authoring and English scripts | [[academy-tutor-scripts-index-v0.1|Scripts index]] and approved programme sources | Founder-declared completed — authoring only | Audio production, provider rights and learner release remain separate. |

Status is updated on evidence and relevant human approval. No percentage is inferred from the mixture of summary and detailed rows. For individual system and component statuses use the linked tracker, not a second copy here. [[academy-authoring-completeness-and-readiness-register-v0.1|Completeness and Readiness Register]] tracks work remaining before development authorisation.


**Current authority correction (D-435):** [[academy-fresh-build-legacy-applicability-decision-v1.0|Old Academy legacy is void by default for the fresh build]]. Earlier statements below about mandatory legacy ADR reconciliation, P003 gates or pending legacy-only amendments are historical and do not block fresh authoring. Approved current Academy rules and applicable non-legacy canon remain; no new operational authority.

**Current priority (D-459):** [[academy-component-specification-authoring-plan-v1.0|Component, data and contract authoring plan]] records the approved first five developer-facing component files and planned component, data and contract work (D-460). Approved programme and tutor-script files are complete inputs, not a recurring review stream. Build design, readiness, local configuration and development follow separately; earlier programme-review stories do not create a new mandatory reconciliation.

## Development execution authoring — draft (D-463)

[[academy-development-execution-batch-v0.1|Twelve-file working batch]] proposes the task-to-prompt-to-evidence loop, a starting backlog and development-to-production gates for Founder review. No task or gate is accepted; execution remains separately authorised.

## Developer-facing authoring cohort — current status (D-461)

**20 of 20 planned substantive files authored and Founder-approved:** five initial component specifications (D-460), then six component specifications, five logical data dictionaries and four logical contract files (D-461). This is only the approved working cohort, not a claim that every Academy requirement is complete or development-ready. The working cohort may need a controlled amendment or further file if a material gap is discovered. No candidate checks are executed. Programme and tutor scripts remain complete locked inputs, not a recurring source-review stream.

### Six component specifications — approved (D-461)

- [[academy-component-spec-content-experience-v1.0|Content Experience]]
- [[academy-component-spec-persona-coordination-v1.0|Persona Coordination]]
- [[academy-component-spec-tutor-retrieval-v1.0|Tutor Retrieval]]
- [[academy-component-spec-assessment-qualification-v1.0|Assessment Qualification]]
- [[academy-component-spec-support-safety-v1.0|Support Safety]]
- [[academy-component-spec-payments-operations-v1.0|Payments Operations]]

### Five detailed logical data dictionaries — approved (D-461)

- [[academy-data-dictionary-identity-organisation-v1.0|Identity Organisation]]
- [[academy-data-dictionary-entitlement-payment-v1.0|Entitlement Payment]]
- [[academy-data-dictionary-content-learning-v1.0|Content Learning]]
- [[academy-data-dictionary-assessment-qualification-v1.0|Assessment Qualification]]
- [[academy-data-dictionary-persona-safety-v1.0|Persona Safety]]

### Four logical operation-contract files — approved (D-461)

- [[academy-operation-contracts-identity-policy-v1.0|Identity Policy]]
- [[academy-operation-contracts-organisation-payment-v1.0|Organisation Payment]]
- [[academy-operation-contracts-learning-assessment-v1.0|Learning Assessment]]
- [[academy-operation-contracts-persona-safety-v1.0|Persona Safety]]

The [[academy-component-specification-authoring-plan-v1.0|approved cohort plan]] retains its approval-time statuses; this living section is the current view. Remaining build/design decisions, qualified review and final completeness require separate consideration; local environment setup and development have not been authorised. The earlier AG assessment amendment and PR #648 review batch remain separately pending.

**Next:** [[academy-build-design-discussion-v0.1|Build design discussion]] sets out an initial application-shape recommendation and open choices for Founder discussion. It is not a build decision or readiness pass.

**Developer data and contract designs (D-463):** [[academy-developer-design-shared-conventions-v1.0|Ten approved designs]] comprise five PostgreSQL-oriented data designs, four operation-contract designs and shared conventions. Approval is at stated scope; open choices and unexecuted checks remain. This does not establish readiness or authorise setup.

## Detailed authoring in progress

- [[academy-identity-account-access-detailed-specification-v1.8|Identity, Accounts and Access detailed specification v1.8]] — Founder-approved initial specification; open questions and unexecuted checks remain.
- [[academy-persona-workforce-coordination-detailed-specification-v1.1|Persona Workforce and Coordination detailed specification v1.1]] — initial SYS-02 requirements and selected trace approved; four initial charters are approved, but candidate tests and tool enforcement remain open.

- [[academy-organisation-programme-entitlement-detailed-specification-v1.3|Organisation, Programme and Entitlement v1.3]] — Founder-approved initial detailed specification; open details and unexecuted checks remain.

- [[academy-content-learning-delivery-detailed-specification-v1.3|Content and Learning Delivery v1.3]] — Founder-approved initial detailed specification; open details and unexecuted checks remain.

- [[academy-ai-teaching-knowledge-detailed-specification-v1.5|AI Teaching and Knowledge]]; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment, Faculty and Certificate]]; [[academy-support-governance-trace-safety-detailed-specification-v1.8|Support, Governance, Trace and Safety]] — Founder-approved initial details; open decisions and unexecuted checks remain.
- [[academy-payments-communications-detailed-specification-v1.1|Payments and Communications]]; [[academy-infrastructure-operations-detailed-specification-v1.1|Infrastructure and Operations]]; [[academy-data-boundaries-and-interface-contracts-draft-v1.0|Data Boundaries and Interface Contracts]] — Founder-approved at stated initial/conceptual scope; detailed contracts, reconciliation and gates remain.

- [[academy-inherited-technical-decision-review-v1.0|Inherited Technical Decision Review]] and [[academy-persona-tool-contract-batch-v1.0|Persona Tool Contract Batch]] — initial review/contracts approved; no source amendment, implemented tool or grant.
- [[academy-logical-data-lifecycle-specification-v1.2|Logical Data and Lifecycle]] and [[academy-postgresql-enforcement-policy-design-v1.2|PostgreSQL and Boundary Enforcement]] — initial designs approved; no schema, SQL or live policy.
- [[academy-cross-system-service-contracts-v1.2|Cross-System Service Contracts]] and [[academy-test-and-readiness-gate-plan-v1.1|Test and Readiness Gate Plan]] — initial logical contracts and gate structure approved; no tests run or gates passed.
- [[academy-decision-trace-batch-001-040-v1.0|Decision Trace D-001–040]] and [[academy-programme-entry-assessment-gaps-specification-v1.0|Programme Entry and Assessment Gap Requirements]] — initial batch approved; controlled integration remains.
- [[academy-decision-trace-batch-041-080-v1.0|Decision Trace D-041–080]] and [[academy-onboarding-governance-gap-requirements-v1.0|Onboarding and Governance Gap Requirements]] — initial batch approved; controlled integration remains.
- [[academy-decision-trace-batch-081-120-v1.0|Decision Trace D-081–120]] and [[academy-identity-learning-session-gap-requirements-v1.0|Identity and Learning Session Gap Requirements]] — initial batch approved; controlled integration remains.
- [[academy-decision-trace-batch-121-160-v1.0|Decision Trace D-121–160]] and [[academy-assessment-delivery-gap-requirements-v1.0|Assessment and Delivery Gap Requirements]] — initial batch approved; controlled integration remains.
- [[academy-decision-trace-batch-161-200-v1.0|Decision Trace D-161–200]] and [[academy-faculty-persona-review-gap-requirements-v1.0|Faculty Entry and Persona Review Gap Requirements]] — initial batch approved; controlled integration remains.
- [[academy-decision-trace-batch-201-240-v1.0|Decision Trace D-201–240]] and [[academy-persona-disclosure-coordination-gap-requirements-v1.0|Persona Disclosure and Coordination Gap Requirements]] — initial batch approved; controlled integration remains.
- [[academy-decision-trace-batch-241-280-v1.0|Decision Trace D-241–280]] and [[academy-persona-review-incident-gap-requirements-v1.0|Persona Review and Incident Gap Requirements]] — initial batch approved; controlled integration remains.
- [[academy-decision-trace-batch-281-320-v1.0|Decision Trace D-281–320]] and [[academy-persona-memory-support-continuity-gap-requirements-v1.0|Persona Memory, Support and Continuity Gap Requirements]] — initial batch approved; controlled integration remains.
- [[academy-decision-trace-batch-321-360-v1.0|Decision Trace D-321–360]] and [[academy-shared-persona-tool-governance-gap-requirements-v1.0|Shared Persona and Tool Governance Gap Requirements]] — initial batch approved; controlled integration remains.
- [[academy-decision-trace-batch-361-406-v1.0|Decision Trace D-361–406]] and [[academy-approved-gap-integration-register-v1.0|Approved Gap Integration Register]] — initial trace and planning register approved; individual amendments remain separate.
- [[academy-faculty-bundle-eligibility-controlled-amendment-proposal-v1.0|Faculty Bundle and Eligibility Amendment]] — approved and applied to organisation and payments v1.1; four candidate checks unexecuted.
- [[academy-fde-scenario-submission-delivery-controlled-amendment-proposal-v1.0|FDE Scenario, Submission and Delivery Amendment]] — approved and applied to content and assessment v1.1; four candidate checks unexecuted.
- [[academy-professional-review-and-fde-audit-controlled-amendment-proposal-v1.0|Professional Review and FDE Audit Amendment]] — approved and applied to assessment v1.2; candidate checks unexecuted.
- [[academy-onboarding-role-home-support-controlled-amendment-proposal-v1.0|Onboarding, Role Home and Support Amendment]] — approved and applied to identity v1.1, assessment v1.3 and support v1.1; candidate checks unexecuted.

- [[academy-governance-privacy-verification-controlled-amendment-proposal-v1.0|Governance, Privacy and Verification Amendment]] — approved and applied to support v1.2, identity v1.2 and AI teaching v1.1; candidate checks unexecuted.

- [[academy-privacy-rights-improvement-review-controlled-amendment-proposal-v1.0|Privacy Rights, Improvement and Review Amendment]] — approved and applied to support v1.3 and identity v1.3; checks unexecuted.

- [[academy-fairness-assignment-concerns-controlled-amendment-proposal-v1.0|Fairness and Assignment Concerns Amendment]] — approved and applied to support and assessment v1.4; OG-14 crosswalked to existing OE-14/T14.

- [[academy-organisation-email-administration-export-controlled-amendment-proposal-v1.0|Organisation Email, Administration and Export Amendment]] — approved and applied to organisation v1.2 and identity v1.4; IG-04 crosswalked to OE-16/T16.

- [[academy-milestone-sessions-learning-context-controlled-amendment-proposal-v1.0|Milestone Sessions and Learning Context Amendment]] — approved and applied to AI teaching v1.2 and identity v1.5; IG-10 mapped to TK-04/T04.

- [[academy-entry-feedback-certificate-verification-controlled-amendment-proposal-v1.0|Entry, Feedback and Certificate Verification Amendment]] — approved and applied to organisation v1.3 and assessment v1.5; candidate checks unexecuted.

- [[academy-progress-activity-fqp-verification-controlled-amendment-proposal-v1.0|Progress, Activity Labels and FQP Verification Amendment]] — approved and applied to content v1.2 and assessment v1.6; candidate checks unexecuted.

- [[academy-faculty-qualification-pending-review-controlled-amendment-proposal-v1.0|Faculty Qualification and Pending Verification Amendment]] — approved and applied to assessment v1.7; candidate checks unexecuted.

- [[academy-persona-review-cost-denial-controlled-amendment-proposal-v1.0|Persona Review, Cost and Denial Amendment]] — approved and applied to AI teaching v1.3 and support v1.5; candidate checks unexecuted.

- [[academy-persona-disclosure-handoff-continuity-controlled-amendment-proposal-v1.0|Persona Disclosure, Handoff and Continuity Amendment]] — approved and applied to support and identity v1.6; candidate checks unexecuted.

- [[academy-persona-denial-incidents-memory-continuity-controlled-amendment-proposal-v1.0|Persona Denials, Incidents, Memory and Continuity Amendment]] — approved and applied to support v1.7 and AI teaching v1.4; 15 candidate checks unexecuted.

- [[academy-shared-persona-governance-controlled-amendment-proposal-v1.0|Shared Persona Governance Amendment]] — approved and applied to support v1.8 and identity v1.7; candidate checks unexecuted. [[academy-gap-integration-progress-count-v0.1|Scoped gap integration count]] tracks completed and pending separately from overall readiness.

- [[academy-decision-trace-batch-407-423-v1.0|Decision Trace D-407–423]] — approved initial principal-direction and approval-scope trace; not full clause audit.

- [[academy-fqp-qualification-source-clause-review-v0.1|AG and FDE FQP Qualification Source-Clause Review]] — draft scoped review of nine approved source documents; gaps and follow-up are not source amendments.

**A11 integrated review:** [[academy-a11-integrated-logical-architecture-review-v0.1|Whole-architecture review]] remains a draft historical assessment; initial A11 v1.0 is approved with its open conditions (D-425).

**Recent coordinated approval:** [[academy-fqp-qualification-pathway-controlled-amendment-proposal-v1.0|FQP pathway amendment]] applied AF-30–35 and candidate checks in Assessment v1.8; [[academy-persona-workforce-coordination-detailed-specification-v1.1|initial persona coordination]] approved. Programme/architecture clause trace, contracts, candidate test execution and readiness remain open.

**Recent contract approval:** [[academy-fqp-persona-cross-system-boundary-review-v1.0|FQP and persona boundary review]] approved at selected scope (D-428); [[academy-fqp-persona-cross-system-contract-controlled-amendment-proposal-v1.0|coordinated amendment]] applied to service, data and enforcement v1.1 (D-429). Candidate checks remain unexecuted; wider reconciliation and readiness remain open.





**A11 closeout:** [[academy-a11-closure-work-plan-v0.1|Closure plan]] and [[academy-a11-component-requirements-and-dependency-trace-v0.1|component trace]] are drafted. All 26 have selected detailed-spec references; full source validation, authority resolution and closure remain open. This is not build readiness.


**A12 authoring:** D-432 clarifies the immediate transition is authoring, not a build gate. [[academy-a11-to-a12-authoring-handoff-v1.0|Handoff]] and [[academy-a12-decision-and-adr-registry-v1.3|A12 registry]] are approved at initial scope (D-433); A11 current-source trace and controlled consistency corrections continue in parallel.




**Next controlled correction:** [[academy-fresh-baseline-legacy-reference-controlled-correction-proposal-v1.0|Fresh-baseline legacy-reference correction]] applied 12 approved corrections to A11 v1.1, Infrastructure v1.1 and AI Teaching v1.5 (D-437); D-435 remains in force.

**Next A11 review:** [[academy-a11-fresh-baseline-journey-and-boundary-review-v1.0|Fresh-baseline journey review]] is approved at its selected scope (D-438); eight journeys use current contracts, with wider source/exception coverage still open.

**Next selected source trace:** [[academy-ag-fde-formal-assessment-current-source-trace-v1.0|AG/FDE formal assessment trace]] is approved at its selected scope (D-439); AG and FDE programme-specific details and wider trace remain open.

**Next controlled review:** [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment controlled proposal]] proposes three AG source-backed requirements/checks and one D-435 correction; Assessment v1.8 remains unchanged pending approval.

**A11 authoring batch:** [[academy-a11-fresh-source-exception-review-batch-v1.0|A11 fresh-source exception review batch]] contains five approved selected traces; its six corrections were applied under D-441. Prior AG assessment proposal remains separately pending. D-440 calls for larger related authoring batches, not automatic approval.

**Next A12 batch:** [[academy-a12-fresh-data-enforcement-review-batch-v1.0|A12 fresh data and enforcement batch]] was approved at selected scope and 17 corrections applied to five controlled next versions (D-442); wider trace remains open.

**Next programme batch:** [[academy-programme-source-authoring-batch-v1.0|Programme source authoring batch]] contains five approved selected maps/crosswalks, an audio checklist and an authoring backlog (D-443). The AG assessment amendment remains separately pending.

**Next logical lifecycle batch:** [[academy-a12-logical-lifecycle-authoring-batch-v1.0|A12 logical lifecycle authoring batch]] contains four approved selected flows and a D-424–443 principal-direction trace (D-444); no implementation or tests. AG assessment amendment remains separately pending.

**Next learning and safety batch:** [[academy-a12-learning-safety-lifecycle-batch-v1.0|Learning, safety and support lifecycle batch]] contains five approved selected lifecycles for learning, memory, assessment, safety and support (D-445); no implementation or tests. Prior AG assessment amendment remains separately pending.

**Next component-flow batch:** [[academy-a11-component-flow-authoring-batch-v1.0|A11 component flow authoring batch]] contains approved selected principal-flow maps for all 26 A11 components (D-446); wider clause/exception coverage and final authoring closure remain open. Prior AG assessment amendment remains separately pending.

**Next exception review batch:** [[academy-a11-selected-exception-review-batch-v1.0|A11 selected exception review batch]] contains five approved selected failure and recovery reviews (D-447); no executed tests, final A11 closure or release. Prior AG assessment amendment remains separately pending.

**Next candidate verification batch:** [[academy-candidate-verification-authoring-batch-v1.0|Candidate verification authoring batch]] contains 30 approved selected source-anchored planning cases across five files (D-448); none has run and no readiness or release is implied. The earlier AG assessment amendment remains separately pending.

**Next audio source batch:** [[academy-audio-source-manifest-batch-v1.0|Audio source manifest batch]] contains five approved selected structural manifests for 77 lesson/FQP scripts and 48 cues (D-449); planned keys are not recordings and production remains separately authorised. The earlier AG assessment amendment remains separately pending.

**Next decisions and source batch:** [[academy-a12-open-decisions-and-source-consistency-batch-v1.0|A12 open decisions and source consistency batch]] contains four approved decision-preparation briefs; the specified link-only correction was applied to registry v1.3 (D-450). The earlier AG assessment amendment remains separately pending.

**Next FQP task source batch:** [[academy-fqp-task-source-trace-batch-v1.0|FQP task source trace batch]] contains five approved selected entry, fictional task and supervision traces (D-451); no candidate, learner or operational review occurred. The earlier AG learner-assessment amendment remains separately pending.

**Next FDE project batch:** [[academy-fde-continuing-project-trace-batch-v1.0|FDE continuing project trace batch]] contains five approved selected F1–F5 formative project handoff traces (D-452); no actual learner, environment, build or release. The earlier AG learner-assessment amendment remains separately pending.

**Next FDE scenario batch:** [[academy-fde-scenario-source-comparison-batch-v1.0|FDE scenario source comparison batch]] contains four approved selected source comparisons spanning 12 fictional packs and a comparability review (D-453); no learner evidence, equivalence or release claimed. The earlier AG learner-assessment amendment remains separately pending.

**Next AG practice batch:** [[academy-ag-practice-source-trace-batch-v1.0|AG practice source trace batch]] contains approved selected lesson-companion and application source traces (D-454), not learner completion or assessment. The earlier AG learner-assessment amendment remains separately pending.

**Next Lumi evaluation batch:** [[academy-lumi-style-evaluation-authoring-batch-v1.0|Lumi style evaluation authoring batch]] contains approved selected source-linked style and behaviour evaluation examples (D-455); none executed and no model or release approved. The earlier AG learner-assessment amendment remains separately pending.

**Next authoring planning batch:** [[academy-authoring-workstreams-batch-v1.0|Academy authoring workstreams and stories]] sets out 20 approved planning stories across five workstreams (D-456); no sprint, operational authority or overall completion percentage. The earlier AG learner-assessment amendment remains separately pending.

**A11 selected source evidence approved (D-457):** [[academy-a11-selected-source-clause-inventory-batch-v1.0|A11 selected source-clause inventory]] inventories nine selected detailed-specification requirement tables. Clause-level semantic review and A11-W01 remain open; this is not an authoring-completion or readiness measure.

**Selected A11 journey traces approved (D-458):** [[academy-a11-selected-authority-trace-batch-v1.0|A11 selected authority and journey traces]] compares five bounded journeys to decisions and current clauses; wider source coverage and A11 closure remain open.

**A11 authority follow-up in draft:** [[academy-a11-authority-followup-batch-v0.1|A11 authority follow-up and replay reconciliation]] reconciles D-310 replay in selected sources and compares four further journeys; broader review and closure remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created authoring-only summary linked to existing approved sources and architecture inventory. |
| v0.1 | 2026-11-23 | Registered first-pass system architecture and specification batch without claiming approval or build readiness. |
| v0.1 | 2026-11-23 | Recorded initial batch approval and added completeness/readiness tracking. |
| v0.1 | 2026-11-23 | Registered expanded A11 integration draft for Founder review. |
| v0.1 | 2026-11-23 | Started first detailed system-group specification and selected decision trace. |
| v0.1 | 2026-11-23 | Recorded initial identity specification approval and started detailed persona workforce authoring. |
| v0.1 | 2026-11-23 | Started organisation, programme and entitlement detailed group; previous persona specification remains a draft. |
| v0.1 | 2026-11-23 | Started content and learning-delivery detailed group; other detailed drafts remain in review. |
| v0.1 | 2026-11-23 | Recorded approval of organisation and content detail and drafted three further related groups in a batch. |
| v0.1 | 2026-11-23 | Recorded approval of three initial detailed groups and drafted payment, infrastructure and conceptual data/interface batch. |
| v0.1 | 2026-11-23 | Recorded approval of the PR #573 batch and drafted all four Academy persona charters for review. |
| v0.1 | 2026-11-23 | Recorded four initial charter approvals and drafted inherited technical review and persona tool contracts. |
| v0.1 | 2026-11-23 | Recorded technical-review/tool-contract approval and drafted logical data and enforcement policy design. |
| v0.1 | 2026-11-23 | Recorded approval of logical data and enforcement designs; drafted cross-system contracts and test/readiness gate plan. |
| v0.1 | 2026-11-23 | Recorded contracts/gate-plan approval and started decision-level trace with targeted gap draft. |
| v0.1 | 2026-11-23 | Recorded first trace/gap approval and drafted next decision trace and onboarding/governance gap requirements. |
| v0.1 | 2026-11-23 | Recorded D-041–080 trace/gap approval and drafted next trace and identity/session gap requirements. |
| v0.1 | 2026-11-23 | Recorded D-081–120 trace/requirements approval and drafted next trace and assessment/delivery gaps. |
| v0.1 | 2026-11-23 | Recorded D-121–160 trace/requirements approval and drafted next trace and faculty/persona gaps. |
| v0.1 | 2026-11-23 | Recorded D-161–200 trace/requirements approval and drafted next trace and persona coordination gaps. |
| v0.1 | 2026-11-23 | Recorded D-201–240 trace/requirements approval and drafted next trace and persona review/incident gaps. |
| v0.1 | 2026-11-23 | Recorded D-241–280 trace/requirements approval and drafted next trace and memory/support gaps. |
| v0.1 | 2026-11-23 | Recorded D-281–320 trace/requirements approval and drafted next trace and shared persona/tool governance gaps. |
| v0.1 | 2026-11-23 | Recorded D-321–360 approval; drafted remaining current decision trace and gap integration plan. |
| v0.1 | 2026-11-23 | Recorded final snapshot trace/integration plan approval and drafted first specific GAP-01–03 amendment proposal. |
| v0.1 | 2026-11-23 | Applied approved GAP-01–03 amendments to organisation/payments and drafted GAP-04–07 proposal; tests and development remain unexecuted/unauthorised. |
| v0.1 | 2026-11-23 | Applied approved GAP-04–07 amendment and drafted GAP-08–10 assessment amendment; no tests run. |
| v0.1 | 2026-11-23 | Applied approved GAP-08–10 assessment amendment and drafted OG-01–06 onboarding/role/support proposal; no tests run. |
| v0.1 | 2026-11-23 | Applied OG-01–06 and drafted OG-07–10 governance/privacy/verification proposal; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied OG-07–10 and drafted OG-11–13 proposal; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied OG-11–13 and drafted OG-15 fairness/assignment proposal with OG-14 existing-coverage review; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied OG-15 and drafted IG-01–03 proposal; IG-04 existing coverage noted; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied IG-01–03 and drafted IG-05–09 proposal; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied IG-05–09 and drafted AD-01–04 proposal; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied AD-01–04 and drafted AD-05–07 proposal; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied AD-05–07 and drafted FP-01–02 proposal; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied FP-01–02 and drafted FP-03–05 proposal; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied FP-03–05 and drafted PD-01–05 proposal; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied PD-01–05 and drafted larger RI-01–08/MC-01–07 proposal; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied RI/MC batch, drafted ST-01–08 proposal and recorded bounded inventory count; tests and development remain separate. |
| v0.1 | 2026-11-23 | Applied ST-01–08 and drafted D-407–423 trace; initial gap inventory complete at scoped integration level, wider work remains. |
| v0.1 | 2026-11-23 | Approved D-407–423 trace and drafted scoped AG/FDE FQP source-clause review; tests and development remain separate. |
| v0.1 | 2026-11-23 | Linked integrated A11 review; architecture remains draft pending explicit Founder decision. |
| v0.1 | 2026-11-23 | Recorded initial A11 and PMO organisation approval (D-425); detailed source trace, reconciliation and readiness remain open. |
| v0.1 | 2026-11-23 | Drafted six-pair FQP pathway proposal and updated the unapproved persona-coordination draft with later-source crosswalk; no tests run. |
| v0.1 | 2026-11-23 | Recorded initial persona-coordination approval and applied FQP pathway amendment (D-427); tests, wider trace and readiness remain open. |
| v0.1 | 2026-11-23 | Added selected FQP/persona cross-system boundary review; contract and readiness work remains open. |
| v0.1 | 2026-11-23 | Recorded boundary review approval and drafted coordinated service/data/enforcement proposal; tests and readiness remain open. |
| v0.1 | 2026-11-23 | Applied 15 approved cross-system additions and candidate checks to controlled service/data/enforcement versions; tests not run. |
| v0.1 | 2026-11-23 | Drafted selected inherited technical-clause reconciliation review; authority, source amendments and readiness remain open. |
| v0.1 | 2026-11-23 | Recorded D-430 selected review approval and drafted the next provenance/resolution batch. |
| v0.1 | 2026-11-23 | Added draft identity/corpus clause proposal; no source change or test execution. |
| v0.1 | 2026-11-23 | Recorded conditional approval of provenance direction and identity/corpus proposal; no source application or test execution. |
| v0.1 | 2026-11-23 | Drafted A11 closure backlog and selected 26-component reference inventory; source validation and gates remain open. |
| v0.1 | 2026-11-23 | Clarified A12 authoring is separate from build and drafted the initial decision/ADR registry. |
| v0.1 | 2026-11-23 | Recorded D-433 initial A12 handoff and registry approval; A11 follow-up and source reconciliation remain open. |
| v0.1 | 2026-11-23 | Completed selected-scope P005–P010 clause comparison and drafted dispositions; no source amendment. |
| v0.1 | 2026-11-23 | Recorded approval of selected P005–P010 clause review; source amendments remain separate. |
| v0.1 | 2026-11-23 | Recorded D-435 fresh-build clarification; superseded earlier legacy-default blocker wording in this living view. |
| v0.1 | 2026-11-23 | Recorded D-436 and drafted focused current-source correction implementing D-435. |
| v0.1 | 2026-11-23 | Recorded D-437: twelve approved corrections applied to three current controlled versions; checks remain unexecuted. |
