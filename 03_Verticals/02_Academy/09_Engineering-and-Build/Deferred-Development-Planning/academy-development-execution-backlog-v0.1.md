---
title: "Academy — Development execution backlog"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-task-pack-foundation-v0.1]]", "[[academy-task-pack-identity-policy-v0.1]]", "[[academy-task-pack-enrolment-learning-v0.1]]", "[[academy-task-pack-assessment-v0.1]]", "[[academy-task-pack-persona-operations-v0.1]]", "[[academy-development-evidence-and-status-protocol-v0.1]]", "[[academy-development-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-development-execution-backlog-v0.1.md"
tags: [academy, development-planning, pmo, draft]
---

# Development execution backlog

> **Draft for Founder review.** Planning only: no development, environment, access, deployment or production release is authorised by this document. No checks below have been executed.

**Single proposed execution register:** task detail lives in the packs; status and evidence live here, not in both. It supplements the existing [[academy-development-tracker-v0.1|development tracker]], which remains the epic/sprint planning register. No sprint, owner or estimate is assigned. All rows below are Proposed; none is Ready while development and necessary design choices are unauthorised.

| ID | Story / outcome | Task and acceptance detail | Dependencies | Status | Owner / evidence |
|---|---|---|---|---|---|
| DEV-T001 | Foundation: establish safe baseline | [[academy-task-pack-foundation-v0.1|Repository inspection and baseline]] | Separate access and development authority; repository decision | Proposed | Unassigned / none |
| DEV-T002 | Foundation: reproducible local test skeleton | [[academy-task-pack-foundation-v0.1|Local skeleton]] | T001; stack and environment decisions | Proposed | Unassigned / none |
| DEV-T003 | Identity: distinct actors and contexts | [[academy-task-pack-identity-policy-v0.1|Actor/context slice]] | T002; trusted context design | Proposed | Unassigned / none |
| DEV-T004 | Policy: deny cross-scope access | [[academy-task-pack-identity-policy-v0.1|Enforcement slice]] | T003; RLS trust and administrative access design | Proposed | Unassigned / none |
| DEV-T005 | Eligibility: distinguish purchase and assignment | [[academy-task-pack-enrolment-learning-v0.1|Entitlement slice]] | T004; payment, seat and timing decisions where applicable | Proposed | Unassigned / none |
| DEV-T006 | Learning: safely serve entitled content | [[academy-task-pack-enrolment-learning-v0.1|Content slice]] | T004, T005; content/file access design | Proposed | Unassigned / none |
| DEV-T007 | Assessment: protect human decision | [[academy-task-pack-assessment-v0.1|Assessment slice]] | T004, T005; assessment authority and evidence design | Proposed | Unassigned / none |
| DEV-T008 | Persona: govern requests and denials | [[academy-task-pack-persona-operations-v0.1|Persona coordination slice]] | T004; tool, model and trace decisions | Proposed | Unassigned / none |
| DEV-T009 | Safety: scoped pause and recovery | [[academy-task-pack-persona-operations-v0.1|Pause/restart slice]] | T008; control and execution design | Proposed | Unassigned / none |

Dependencies refer to accepted task IDs; an unavailable decision blocks only dependent work. These rows are not a full story catalogue or production scope. Before marking Ready, add parent epic/story IDs to the development tracker, exact selected sources, owner, gate and bounded prompt. Selection is dependency-ordered, not automatic permission. Track evidence per [[academy-development-evidence-and-status-protocol-v0.1]].

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial execution-oriented authoring; no implementation or gate claimed. |
