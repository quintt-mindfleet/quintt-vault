---
title: "Academy — Authoring Workstream: Architecture, Source Coverage and Closure"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-authoring-workstream-architecture-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-fresh-authoring-batch-backlog-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]", "[[academy-authoring-tracker-v0.1]]", "[[academy-test-and-readiness-gate-plan-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/02_Authoring/academy-authoring-workstream-architecture-v1.0.md"
tags: [academy, pmo, authoring, workstream, locked]
---

# Academy — Authoring Workstream: Architecture, Source Coverage and Closure

> **Founder-approved unscheduled authoring stories (D-456), not a development sprint, assignment, staffing commitment or permission for external access.** These stories extend the selected [[academy-fresh-authoring-batch-backlog-v1.0|approved planning backlog]] (AB-05/06; AC-01–06/09–10) with concrete outputs and boundaries. Founder remains accountable; specific authors, reviewers and operational owners are not appointed here.

## Stories and acceptance evidence

The acceptance column describes evidence for completing **documentation work only**. A review may surface a conflict, which needs an explicit resolution; drafting a story does not pass a test, settle an open decision or satisfy a release gate.

| Story | Founder-facing outcome | Current selected evidence | Authoring acceptance / deliverable | Status and dependency |
|---|---|---|---|---|
| A11-W01 — Establish source coverage | As Founder, I can see exactly which current sources have and have not been reviewed, rather than treating 26 component rows as full trace. | [[academy-a11-component-flow-authoring-batch-v1.0|Approved component maps]] (D-446); [[academy-a11-component-requirements-and-dependency-trace-v0.1|selected initial crosswalk]]. | Draft a bounded source/version and clause inventory with destination, evidence and explicit not-reviewed entries; distinguish current Academy, non-legacy canon and historical legacy. | Open; selected component refs are not a clause audit. Prioritise this before an integrated closure recommendation. |
| A11-W02 — Trace unresolved handoffs | As Founder, I can see where selected cross-system journeys still lack failure or authority detail. | [[academy-a11-selected-exception-review-batch-v1.0|Exception reviews]] (D-447), [[academy-cross-system-service-contracts-v1.2|service contracts v1.2]]. | For each selected journey identify sender/recipient, current checks, factual outcome, exceptions and unresolved ownership; cite original clauses and propose any controlled correction separately. | Open; existing reviews are selected only. No API, transaction or service is chosen. |
| A11-W03 — Resolve source discrepancies | As Founder, I can decide an exact correction without rewriting history. | [[academy-a12-current-link-controlled-correction-proposal-v1.0|Link correction applied]] (D-450); [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]]. | Record exact conflict or stale current-source reference, source/version, impact, unique old/new text, authority and archive plan; apply only after explicit approval. | Open for further findings; completed D-450 scope is not a full consistency audit. |
| A11-W04 — Prepare closure decision | As Founder, I can distinguish unresolved authoring conflicts from safely deferred technical choices. | [[academy-a11-closure-work-plan-v0.1|AC-01–10 closure plan]] and [[academy-a12-decision-and-adr-registry-v1.3|A12 registry v1.3]]. | Evidence-backed integrated review against agreed scope; show resolved conflicts, known omissions, decision authority, safe deferrals and their downstream gates; present explicit closure recommendation. | Depends on sufficient W01–03 evidence and distinct Founder decision. A12 authoring continues in parallel; no build gate passed. |

## Dependencies and operating rule

**Sequencing:** W01 is the evidence base; W02–03 may proceed in parallel on bounded sources. W04 should not be marked done merely because documents exist or all 26 IDs appear once. Unresolved current-authority conflicts cannot be made safe by labelling them deferred.

The named four stories are a draft planning cohort, not the complete project backlog or a progress denominator. No capacity, duration, priority deadline, velocity or committed sprint is assumed. Actual work must respect source versions, separate controlled-change approval, independent review where required and applicable privacy and safety boundaries. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG learner-assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted four authoring-only stories with evidence, dependencies and separate operational authority. |
| v1.0 | 2026-11-23 | Founder approved this authoring plan (D-456); future outputs and operational actions remain separate. |
