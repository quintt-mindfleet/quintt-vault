---
title: "Academy — Development Planning and Sprint Tracker"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-authoring-tracker-v0.1]]", "[[academy-system-component-tracker-v0.1]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-development-tracker-v0.1.md"
tags: [academy, pmo, development, agile, backlog, draft]
---

# Academy — Development Planning and Sprint Tracker

> **Planning structure only. Development remains paused and unauthorised.** Architecture approval does not authorise coding, infrastructure changes, migration or deployment. No sprint, estimate, capacity, date, team assignment or task completion has been approved. This register must not turn logical components directly into build instructions before the architecture, specifications, data/contracts and applicable development-readiness gate are accepted.

## 1. Planning hierarchy

**Release outcome → epic → feature → user story → task → subtask → evidence.** A user story describes a user need and testable outcome; tasks describe the technical work only after design. A visual **storyboard** is a separate journey/screen sequence if needed; link it to stories rather than treating it as a sprint. Human approval, evidence and dependencies apply at every appropriate gate.

- An **epic** groups a business outcome. A **feature** is an observable capability. A **story** needs an actor, need, benefit, scope and acceptance criteria. Tasks/subtasks need a responsible owner, dependency, estimate if known and evidence.
- A sprint is a time-boxed, capacity-based commitment; do not invent dates or assign work while paused. Use synthetic data by default; real data and external actions need separate authorisation.
- Statuses: **Proposed**, **Ready for refinement**, **Ready for approval**, **Approved for planning**, **Committed**, **In progress**, **Blocked**, **In review**, **Accepted**, **Cancelled**. `Accepted` requires linked evidence and authorised human decision; a completed authoring document does not mean code or a sprint is complete.

## 2. Candidate epic themes — not yet approved backlog

| Candidate | Outcome to explore | Architecture dependency | Status |
|---|---|---|---|
| Theme 01 | Safe human and AI identity and access | SYS-01, SYS-02 | Proposed theme, not approved epic |
| Theme 02 | Organisation, programme and learner access | SYS-03, SYS-04 | Proposed theme, not approved epic |
| Theme 03 | Written and prepared-audio learning delivery | SYS-05 | Proposed theme, not approved epic |
| Theme 04 | Governed AI teaching and support | SYS-02, SYS-06, SYS-08 | Proposed theme, not approved epic |
| Theme 05 | Human assessment, faculty and certificates | SYS-07 | Proposed theme, not approved epic |
| Theme 06 | Audit, safety, operations and communications | SYS-09, SYS-10, SYS-11 | Proposed theme, not approved epic |

These are intentionally not a complete set of epics, stories or tasks. Link to [[academy-system-component-tracker-v0.1|the architecture tracker]]; split, merge and add cross-cutting work after design and scope review.

## 3. Backlog register

No approved epics, features, stories, tasks or subtasks are recorded yet. An empty register is **not** a claim that no work is required.

| ID | Type | Parent ID | Outcome / acceptance criteria | Architecture / spec | Dependency | Owner | Estimate | Status | Evidence |
|---|---|---|---|---|---|---|---|---|---|

Use stable unique IDs (e.g. `DEV-E001`, `DEV-F001`, `DEV-US001`, `DEV-T001`, `DEV-ST001`); assign only when a real item is authored. Link every story to an approved requirement and acceptance criteria; test security, denial, privacy, isolation and relevant failure paths where applicable. Link tasks to their story and evidence; do not duplicate decision records.

## 4. Sprint register

No sprint has been planned or authorised.

| Sprint ID | Goal | Start / end | Capacity | Committed items | Gate / approval | Status | Review evidence |
|---|---|---|---|---|---|---|---|

## 5. Readiness before development authorisation

Founder-reviewed system/component architecture, relevant legacy ADR reconciliation, approved specifications and acceptance criteria, data/interface design, privacy and security safeguards, local build/test strategy, capacity and a separately authorised development start are required as applicable. Review the [[academy-test-and-readiness-gate-plan-v1.0|approved initial test and readiness gate structure]] rather than treating it or this placeholder as a passed gate. No remote product push or deployment before applicable tests, gates and separate authority.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created separate development planning structure and non-committal epic themes; no sprint or build approved. |
| v0.1 | 2026-11-23 | Linked proposed test and readiness gates; no development, sprint or gate approval. |
| v0.1 | 2026-11-23 | Recorded gate-structure approval only; no readiness gate has passed and development remains paused. |
