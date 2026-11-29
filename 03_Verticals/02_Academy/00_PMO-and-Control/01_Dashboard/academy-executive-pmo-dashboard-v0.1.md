---
title: "Academy — Executive PMO Dashboard"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-markdown-pmo-operating-model-v0.1]]"
  - "[[academy-authoring-tracker-v0.1]]"
  - "[[academy-system-component-tracker-v0.1]]"
  - "[[academy-development-tracker-v0.1]]"
  - "[[academy-pmo-decision-register-v0.1]]"
  - "[[academy-pmo-risk-issue-dependency-register-v0.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/01_Dashboard/academy-executive-pmo-dashboard-v0.1.md"
tags: [academy, pmo, executive-dashboard, living]
---

# Academy — Executive PMO Dashboard

> **Manual snapshot · 2026-11-23 · Owner: Founder & MD**
> Markdown-first reference. This is **not live-calculated**; update it from the linked source registers when records change. The prior dashboard is preserved as [[academy-executive-pmo-dashboard-before-markdown-pmo-v0.1|the historical snapshot]]. The Excel workbook is stale and is not the source of current PMO status.


**Current authority correction (D-435):** [[academy-fresh-build-legacy-applicability-decision-v1.0|Old Academy legacy is void by default for the fresh build]]. Earlier statements below about mandatory legacy ADR reconciliation, P003 gates or pending legacy-only amendments are historical and do not block fresh authoring. Approved current Academy rules and applicable non-legacy canon remain; no new operational authority.

**Current priority (D-459):** [[academy-component-specification-authoring-plan-v1.0|Component, data and contract authoring plan]] records the approved first five developer-facing component files and planned component, data and contract work (D-460). Approved programme and tutor-script files are complete inputs, not a recurring review stream. Build design, readiness, local configuration and development follow separately; earlier programme-review stories do not create a new mandatory reconciliation.

**Working cohort status (D-461):** [[academy-authoring-tracker-v0.1|all 20 planned files are authored and approved]] at their stated scope. This is a bounded working cohort, not an overall completeness or development-readiness claim.

**Next:** [[academy-build-design-discussion-v0.1|Build design discussion]] sets out an initial application-shape recommendation and open choices for Founder discussion. It is not a build decision or readiness pass.

**Developer data and contract designs (D-462):** [[academy-developer-design-shared-conventions-v0.1|Ten-file developer data and contract design batch]] now links ten newly authored draft files: five PostgreSQL-oriented data designs, four operation-contract proposals and shared conventions. These are pending Founder review, retain material open design and privacy choices, and do not establish development readiness or authorise environment setup.

## Executive position

| Area | Signal | Current position | Next action |
|---|:---:|---|---|
| Foundations | 🟢 | Founder accepted the foundation gate for A11 after approved corrections. | Maintain controlled authorities and carry-forward constraints. |
| Systems and components | 🟠 | The 11 [[academy-system-component-tracker-v0.1|system groups]] now have Founder-approved initial designs and system-level specifications; detailed authoring remains. | Validate source trace and complete the [[academy-authoring-completeness-and-readiness-register-v0.1|remaining authoring work]]. |
| A11 architecture | 🟢 | [[academy-system-and-component-architecture-v1.1|A11 v1.1]] approved as the initial logical map with conditions. | Complete current approved-source trace and controlled corrections; D-435 removes legacy-only blockers. |
| Authoring | 🟠 | AG/FDE programme authoring and English scripts Founder-declared complete; system design, specs, data and contracts remain. | Use [[academy-authoring-tracker-v0.1|Authoring Tracker]] and Master Index. |
| Development | 🔴 | Development is paused and not authorised; no approved sprint or task baseline. | Approve applicable design/readiness evidence and separately authorise build. |
| Release | 🔴 | Release is not approved; required evidence and prepared audio remain outstanding. | Define and satisfy release gates separately. |
| Schedule, budget and capacity | ⚪ | No agreed delivery baseline, approved sprint capacity or current full cost forecast. | Establish baseline and verify cost evidence before scoring. |

## KPI scorecard

**Metric rules:** 🟢 accepted/passed within its explicitly stated scope; 🟠 work or review remains; 🔴 blocked or not authorised at a gate; ⚪ unknown/not assessed. Colours are manual, not calculated risk ratings. **Percentages measure only the named fixed cohort**, not Academy completion. `N/A` means no defensible denominator or verified measurement. Never sum these percentages into an overall project percentage.

| KPI | Formula and scope | Current | Visual | Signal | Source / limitation |
|---|---|---:|---|:---:|---|
| Planned cross-domain foundations approved | 2 approved / 2 planned foundation documents | **100%** | 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 | 🟢 | Operating and Persona Foundation approved; not all implementation or technical ADRs. |
| Initial system architecture documents authored | 11 documents / 11 approved starting groups | **100%** | 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 | 🟠 | [[academy-system-specification-batch-index-v0.1|Batch index]]; coverage of the starting group list only, not completeness. |
| A11 initial logical map approved | 1 approved / 1 current A11 logical map | **100%** | 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 | 🟢 | [[academy-system-and-component-architecture-v1.1|A11 v1.1]] approved at initial logical scope only; not full authoring or readiness. |
| Initial system designs approved | 11 approved initial designs / 11 approved starting groups | **100%** | 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 | 🟢 | [[academy-system-component-tracker-v0.1|System tracker]]; only initial system-level documents; detailed design and denominator changes remain controlled. |
| Initial Academy persona charters approved | 4 initial charters approved / 4 first-release personas | **100%** | 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 | 🟢 | Lumi, Orbi, Pris and Nex; initial charter approval only, not live access, detailed tools or release. |
| Specifications / data / contracts | Accepted deliverables / agreed complete specification inventory | **N/A** | — | ⚪ | Eleven initial system-level specifications are approved; [[academy-identity-account-access-detailed-specification-v1.8|initial identity details]] approved and [[academy-organisation-programme-entitlement-detailed-specification-v1.3|organisation/entitlement]] and [[academy-content-learning-delivery-detailed-specification-v1.3|content/delivery]] initial details approved; teaching, assessment and support/safety initial details approved; payment and infrastructure initial details and conceptual data/interface boundaries approved; initial persona coordination v1.1 is approved (D-427), with detailed enforcement and operational checks still open. Complete detailed inventory and denominator are not yet agreed. |
| Initial approved gap integration | Reviewed IDs in fixed 75-ID inventory; applied or crosswalked | **75 completed / 0 pending** | — | 🟠 | [[academy-gap-integration-progress-count-v0.1|Scoped count]]: 72 addressed through approved additions, 3 crosswalked to existing coverage; source-level audit and other work remain. Not overall authoring completeness or executed tests. |
| Development readiness | Passed approved readiness gates / required gates | **N/A** | — | 🔴 | Development not authorised; [[academy-test-and-readiness-gate-plan-v1.1|initial gate structure]] is approved, but no gate has passed. |
| Sprint delivery | Accepted committed stories / committed stories | **N/A** | — | ⚪ | No sprint or committed stories; empty backlog is not completion. |
| Release readiness | Passed applicable release gates / agreed applicable gates | **N/A** | — | 🔴 | No release approval or full gate baseline. |
| Budget / credits | Verified actual and forecast vs approved budget | **N/A** | — | ⚪ | User-supplied AWS credit snapshot is historical/estimated, not a current full budget or cost forecast. |
| Risks / issues | Rated open risks and resolved issues / assessed scope | **N/A** | — | ⚪ | [[academy-pmo-risk-issue-dependency-register-v0.1|Initial register]]; completeness and severity unassessed. |

**Gate plan:** v1.1 corrects the earlier locked plan’s stale A11/persona status and legacy-only prerequisites (D-442). G-A remains **not passed** because wider current-source trace and required coverage remain incomplete.

**Recent authoring approval:** [[academy-fqp-qualification-pathway-controlled-amendment-proposal-v1.0|FQP pathway amendment]] applied in Assessment v1.8, and [[academy-persona-workforce-coordination-detailed-specification-v1.1|initial persona coordination specification]] approved (D-427). Candidate checks are unexecuted; neither changes readiness or authorises development.

**Historical wording:** locked A11 v1.0 and Gate Plan v1.0 predate D-427 and refer to persona coordination as a draft; Persona Coordination v1.1 is now current. Archived prior sources remain unchanged and no gate is thereby passed.

**Recent contract approval:** [[academy-fqp-persona-cross-system-contract-controlled-amendment-proposal-v1.0|FQP and persona contract amendment]] applied 15 logical additions to service, data and enforcement v1.1 (D-429); its 15 candidate checks remain unexecuted.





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

## Decisions, risks and controls

| Priority | Matter | Current handling |
|---|---|---|
| 1 | Fresh-baseline source consistency | Apply D-435: old Academy legacy is historical by default. Correct current documents that carried legacy-only conditions while preserving current safeguards. |
| 2 | AI workforce identity, policy and traceability | Design each independently enforced access/handoff; no assumption Cognito or database logging supplies full audit automatically. |
| 3 | Paid-user continuity and recovery | Existing records and backup recoverability not verified by this work; no migration or AWS resource change. |
| 4 | Audio and provider readiness | Prepared audio required for release; production, rights and data-location checks remain separate. |

## Open the working files

- **How to operate the PMO:** [[academy-markdown-pmo-operating-model-v0.1|Markdown PMO operating model]]
- **Decision history:** [[academy-pmo-decision-register-v0.1|Decision Register]] (reference mirror; [[academy-pmo-master-index-v0.1|Master Index]] is authoritative)
- **Risks, issues and dependencies:** [[academy-pmo-risk-issue-dependency-register-v0.1|RAID register]]
- **Architecture:** [[academy-system-component-tracker-v0.1|System and Component Tracker]]
- **Authoring:** [[academy-authoring-tracker-v0.1|Authoring Tracker]]
- **Development / backlog / sprints:** [[academy-development-tracker-v0.1|Development Tracker]]

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Rebuilt manual executive snapshot as Markdown-first KPI and gate view; preserved previous dashboard as historical. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the eleven starting system groups; individual designs remain unapproved. |
| v0.1 | 2026-11-23 | Registered first-pass system and specification drafts for all eleven groups; design approvals, detailed completeness and implementation remain open. |
| v0.1 | 2026-11-23 | Recorded approved initial system batch; full authoring completeness and readiness remain unassessed. |
| v0.1 | 2026-11-23 | Expanded A11 integration draft for Founder review; no new architecture approval or build readiness claimed. |
| v0.1 | 2026-11-23 | Started first detailed identity/account/access draft; full requirements trace and readiness remain incomplete. |
| v0.1 | 2026-11-23 | Recorded initial detailed identity approval and persona coordination draft; overall readiness remains incomplete. |
| v0.1 | 2026-11-23 | Started organisation, programme and entitlement detail; overall readiness remains incomplete. |
| v0.1 | 2026-11-23 | Started detailed content/delivery draft; overall authoring completeness and readiness remain unassessed. |
| v0.1 | 2026-11-23 | Recorded two initial detailed approvals and three further group drafts; overall readiness remains unassessed. |
| v0.1 | 2026-11-23 | Recorded approval of three detailed groups and next payment/infrastructure/data/interface draft batch; readiness remains unassessed. |
| v0.1 | 2026-11-23 | Recorded PR #573 approval and four individual persona charter drafts; no charter approval or release implied. |
| v0.1 | 2026-11-23 | Recorded Founder approval of four initial persona charters; implementation and release remain separate. |
| v0.1 | 2026-11-23 | Recorded initial technical-review/tool-contract approval and added logical data/enforcement drafts; readiness remains unassessed. |
| v0.1 | 2026-11-23 | Recorded initial data/enforcement approvals and linked draft readiness gates; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Recorded initial contracts and gate-structure approval; started D-001–040 decision trace, with gaps and no readiness pass. |
| v0.1 | 2026-11-23 | Recorded first decision-trace and gap-requirement approval; next 40-row trace drafted, overall trace and readiness incomplete. |
| v0.1 | 2026-11-23 | Recorded D-041–080 initial trace/gap approval and drafted D-081–120; overall trace and readiness incomplete. |
| v0.1 | 2026-11-23 | Recorded D-081–120 initial trace/requirements approval and drafted D-121–160; overall trace and readiness incomplete. |
| v0.1 | 2026-11-23 | Recorded D-121–160 trace/requirements approval and drafted D-161–200; overall trace and readiness incomplete. |
| v0.1 | 2026-11-23 | Recorded D-161–200 trace/requirements approval and drafted D-201–240; overall trace and readiness incomplete. |
| v0.1 | 2026-11-23 | Recorded D-201–240 trace/requirements approval and drafted D-241–280; overall trace and readiness incomplete. |
| v0.1 | 2026-11-23 | Recorded D-241–280 trace/requirements approval and drafted D-281–320; overall trace and readiness incomplete. |
| v0.1 | 2026-11-23 | Recorded D-281–320 trace/requirements approval and drafted D-321–360; overall trace and readiness incomplete. |
| v0.1 | 2026-11-23 | Recorded D-321–360 approval; drafted D-361–406 row trace and gap integration register. Clause trace, integration and readiness remain incomplete. |
| v0.1 | 2026-11-23 | Recorded final snapshot trace/integration register approval; proposed first bounded amendment, with clause trace and readiness incomplete. |
| v0.1 | 2026-11-23 | Applied faculty-bundle amendment; drafted next FDE scenario/submission amendment. No tests or development authorised. |
| v0.1 | 2026-11-23 | Applied GAP-04–07 source amendment and drafted GAP-08–10 assessment proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied GAP-08–10 assessment amendment and drafted OG-01–06 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied OG-01–06 and drafted OG-07–10 amendment; no tests executed or development authorised. |
| v0.1 | 2026-11-23 | Applied OG-07–10 and drafted OG-11–13 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied OG-11–13 and drafted OG-15 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied OG-15 and drafted IG-01–03 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied IG-01–03 and drafted IG-05–09 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied IG-05–09 and drafted AD-01–04 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied AD-01–04 and drafted AD-05–07 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied AD-05–07 and drafted FP-01–02 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied FP-01–02 and drafted FP-03–05 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied FP-03–05 and drafted PD-01–05 proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied PD-01–05 and drafted larger RI/MC proposal; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied RI/MC batch and drafted ST group; scoped count added; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Applied ST-01–08, completed initial 75-ID integration/crosswalk count and drafted later-decision trace; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Approved later-decision trace and drafted scoped FQP source-clause review; no tests run or development authorised. |
| v0.1 | 2026-11-23 | Recorded initial A11 and PMO organisation approval (D-425); detailed source trace, reconciliation and readiness remain open. |
| v0.1 | 2026-11-23 | Added coordinated FQP and persona draft review queue; overall readiness unchanged. |
| v0.1 | 2026-11-23 | Recorded initial persona-coordination approval and applied FQP pathway amendment (D-427); tests, wider trace and readiness remain open. |
| v0.1 | 2026-11-23 | Recorded selected boundary review approval and queued coordinated contract amendment proposal. |
| v0.1 | 2026-11-23 | Recorded the approved FQP/persona contract amendment applied to three controlled versions; checks unexecuted. |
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
