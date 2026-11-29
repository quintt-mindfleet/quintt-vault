---
title: "Academy Level 2 — Persona charter change and human review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-persona-charter-change-and-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-persona-foundation-architecture-v1.0]]", "[[academy-operating-architecture-v1.1]]", "[[academy-l2-persona-authority-and-handoff-v1.0]]", "[[academy-l2-persona-tool-admission-and-action-boundary-v1.0]]", "[[academy-l2-persona-model-selection-and-fallback-boundary-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-02_Persona-Workforce/academy-l2-persona-charter-change-and-review-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Persona charter change and human review

> **Founder-approved at stated scope (D-480).** Adds source-derived logical boundary and handoff detail without amending locked sources or authorising implementation. Candidate checks are not test results.

## Source and identified detail

[[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§2–3, 6–7 defines a human-approved charter, reviewer, controlled changes and release safeguards. [[academy-l2-persona-authority-and-handoff-v1.0|Persona authority and handoff]] assigns CMP-11 the charter lifecycle, but its logical relationship between charter changes, independently granted tools/models, evaluation and human release decisions is not detailed. This draft develops that boundary without changing an existing charter, creating a persona or approving a runtime.

## Lifecycle responsibilities

| Stage | Logical handling | Boundary |
|---|---|---|
| Identify persona | CMP-11 identifies the distinct AI persona, purpose, authorised users, human reviewer, charter version, responsibilities, prohibitions and escalation routes. Lumi, Orbi, Pris and Nex have individually approved Academy charters at their own stated scope. | Model, service credential, human and persona are distinct. A nickname is the same persona; charter identity alone is neither a technical credential nor permission. Broader MindFleet structures are vision, not deployed roles. |
| Request change | A person or persona may propose a change to purpose, charter, tool, model or access. Capture affected scope and reason for authorised human review. | Personas cannot approve or edit their own rules, grants or enforcement. A proposed change does not alter the approved charter or confer immediate access. |
| Assess dependencies | An authorised human assesses impacted data, users, purposes, programmes, organisation/vertical boundaries, tools, model, handoffs, safety, trace and relevant sources; identify conflicts and necessary tests. | The shared model or tool's existing approval does not automatically approve another persona/task. Missing context or conflicting shared/vertical rules block affected access pending review. Do not infer automatic cross-vertical transfer. |
| Decide and version | Appropriate human authority approves or rejects the scoped proposal, records the decision and retains version history through a controlled process. Apply the relevant [[academy-l2-persona-tool-admission-and-action-boundary-v1.0|tool]] and [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0|model]] boundaries separately. | Founder is current reviewer; later domain reviewer unavailability routes through Masterpod to Founder. Reviewer access is independently checked; exact delegation and production mechanisms remain open. |
| Evaluate before release | Propose suitable allow/deny, cross-organisation, assessment-boundary, trace and kill-switch cases using synthetic data where possible; an authorised human reviews results. | A failed required safety/permission test blocks the affected capability pending correction, retest and separate approval. No test or release is claimed. |
| Operate within scope | CMP-12 and CMP-03 check the actual persona, user, task, purpose, scope and each separate read, advice, handoff or action. CMP-20 records minimised participants, purpose, decision and outcome. | Routine in-scope authorised responses do not each require prior human approval. Formal assessment, denied persona requests and other reserved decisions retain independent human requirements. |
| Pause, retire or revise | Authorised humans can pause within their authority; Founder can pause a capability, persona or all, and approves restart after a kill-switch pause. Apply controlled version/permission change and preserve appropriate trace. | No other operator is appointed here. Stop safely stoppable work, flag completed/unstoppable actions and inform affected users. Exact retirement, recovery and retention policies remain open. |

## Dependencies and unexecuted checks

SYS-01 enforces access independently; SYS-02 maintains approved persona/task boundaries; SYS-08 routes every actual denied request via Nex to Founder; SYS-09 handles trace and pause; SYS-11 controls model/tool interfaces. Candidate tests, **not executed**: persona proposes self-grant; shared model used for unapproved task; revoked charter access; unavailable dedicated reviewer; failed safety test; cross-vertical request; pause during in-flight work and restart without Founder approval. Exact human capacity, lifecycle controls and operational thresholds remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 architecture from approved foundational sources; open decisions and unexecuted checks remain. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-480); open decisions and unexecuted checks remain. |
