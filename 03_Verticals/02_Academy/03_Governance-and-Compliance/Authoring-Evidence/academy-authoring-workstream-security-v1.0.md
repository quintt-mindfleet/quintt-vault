---
title: "Academy — Authoring Workstream: Data, Privacy and Enforcement"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-authoring-workstream-security-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-fresh-authoring-batch-backlog-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]", "[[academy-authoring-tracker-v0.1]]", "[[academy-test-and-readiness-gate-plan-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/02_Authoring/academy-authoring-workstream-security-v1.0.md"
tags: [academy, pmo, authoring, workstream, locked]
---

# Academy — Authoring Workstream: Data, Privacy and Enforcement

> **Founder-approved unscheduled authoring stories (D-456), not a development sprint, assignment, staffing commitment or permission for external access.** These stories extend the selected [[academy-fresh-authoring-batch-backlog-v1.0|approved planning backlog]] (AB-05/06; AC-06/09) with concrete outputs and boundaries. Founder remains accountable; specific authors, reviewers and operational owners are not appointed here.

## Stories and acceptance evidence

The acceptance column describes evidence for completing **documentation work only**. A review may surface a conflict, which needs an explicit resolution; drafting a story does not pass a test, settle an open decision or satisfy a release gate.

| Story | Founder-facing outcome | Current selected evidence | Authoring acceptance / deliverable | Status and dependency |
|---|---|---|---|---|
| SEC-W01 — Map purpose and data categories | As Founder, I can understand what each category needs and what must not be copied or shared. | [[academy-logical-data-lifecycle-specification-v1.2|Logical lifecycle v1.2]], [[academy-lumi-learning-memory-lifecycle-v1.0|optional memory lifecycle]]. | Draft a selected category/purpose inventory with actor, account/org, data minimisation, source and unknown retention; separate memory, assessment, progress and trace. | Open; not a schema, production inventory or permission to collect data. |
| SEC-W02 — Trace independent enforcement | As Founder, I can see where an allowed action is independently checked rather than trusting a persona or UI. | [[academy-postgresql-enforcement-policy-design-v1.2|Enforcement v1.2]], [[academy-identity-account-access-detailed-specification-v1.8|Identity v1.8]]. | For selected sensitive actions map decision facts, PostgreSQL boundary where applicable, service/file/tool boundary, denial/outage and relevant candidate check. | Open; document only, no SQL or proof of isolation. A role, model output or sender permission is not a grant. |
| SEC-W03 — Prepare retention and rights review | As Founder, I can request qualified advice on correction, lawful retention and disposal without assuming legal rules. | [[academy-open-decision-brief-privacy-data-v1.0|Privacy decision brief]] (D-450); [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-08/09/17]]. | Organise open questions by data category, purpose, potential legal obligations, accessible request path and review authority; flag missing evidence. | Open; no retention periods, legal conclusion, deletion or real-data access approved. |
| SEC-W04 — Define candidate verification coverage | As Founder, I can see selected allow/deny and failure checks before deciding how to test. | [[academy-candidate-verification-authoring-batch-v1.0|Candidate checks]] (D-448), [[academy-test-and-readiness-gate-plan-v1.1|gate plan]]. | Link representative cross-org, protected assessment, trace failure and safety cases to requirements, expected behaviour, fixture type and review responsibilities. | Selected candidate cases exist, but are unexecuted; test fixtures, environments, independent review and build authority remain separate. |

## Dependencies and operating rule

**Sequencing:** W01 supports W02–03; W04 can be authored in parallel. A documented matrix is not a verified implementation. An actual source conflict or failed required safeguard blocks the affected action rather than granting an outage bypass.

The named four stories are a draft planning cohort, not the complete project backlog or a progress denominator. No capacity, duration, priority deadline, velocity or committed sprint is assumed. Actual work must respect source versions, separate controlled-change approval, independent review where required and applicable privacy and safety boundaries. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG learner-assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted four authoring-only stories with evidence, dependencies and separate operational authority. |
| v1.0 | 2026-11-23 | Founder approved this authoring plan (D-456); future outputs and operational actions remain separate. |
