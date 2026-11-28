---
title: "Academy — Risk, Issue and Dependency Register"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-system-component-tracker-v0.1]]", "[[academy-executive-pmo-dashboard-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/01_Dashboard/academy-pmo-risk-issue-dependency-register-v0.1.md"
tags: [academy, pmo, risks, issues, dependencies, living]
---

# Academy — Risk, Issue and Dependency Register

> A **risk** might happen; an **issue** is a known current problem; a **dependency** is something work needs. This is an initial register, not a complete assessment. Severity, likelihood, owner, due dates and completeness are **unassessed unless stated**. Founder is accountable for programme decisions; no technical owner is appointed by this file.

## Risks

The existing master index is the source of the three historical risk records; entries below reference them without renumbering or claiming a fresh assessment.

| ID | Risk | Likelihood / impact | Mitigation / next step | Status / owner |
|---|---|---|---|---|
| R-001 | Legacy design reuse or silent changes conflict with locked authority. | Unassessed | Individually reconcile sources and approved amendments. | Open; owner TBD. |
| R-002 | Workbook and Markdown PMO snapshots can diverge. | Unassessed | Establish Markdown-first operating procedure; workbook is stale and not automatically updated. | Open; owner TBD. |
| R-003 | Identity mapping or migration could compromise paid-user continuity or historical records; old backup recoverability is unverified. | Unassessed | Authorised inventory and future recovery/cutover decision; no backup or migration performed. | Open; owner TBD. |

## Issues

| ID | Current issue | Impact / dependency | Next action | Status / owner |
|---|---|---|---|---|
| ISS-001 | Current fresh Academy documents contain older legacy-applicability wording. | D-435 makes old Academy legacy void by default; historical P003 gates are not automatically fresh requirements. | Identify and correct affected current locked sources through controlled versions; preserve approved fresh safeguards. | Open; owner TBD. |
| ISS-002 | Existing PMO workbook is stale relative to the Markdown records. | It must not be treated as a current source of delivery status. | Maintain Markdown-first reference and decide separately whether to reconcile/export workbook. | Open; owner TBD. |

## Dependencies

| ID | Dependent work | Prerequisite | Status / next action |
|---|---|---|---|
| DEP-001 | Detailed A11 decisions | Current approved fresh Academy sources and applicable non-legacy canonical obligations | Open current-source trace; legacy-only reconciliation is not an entry prerequisite (D-435). |
| DEP-002 | Development start | Accepted applicable architecture, specs, data/contracts and readiness evidence, plus separate Founder authorisation | Not met / not assessed; no build authorised. |
| DEP-003 | Learner release | Approved audio, privacy/security, testing, human support/assessment capacity and other release evidence | Not met / not assessed; no release authorised. |
| DEP-004 | Persona charters and tool use | Approved persona foundation plus individual scope, independent authority and review | Foundation approved; individual charters remain open. |

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Established an initial Markdown risk, issue and dependency view without inventing ratings or owners. |
| v0.1 | 2026-11-23 | Applied D-435 to legacy issue and A11 dependency; current-source corrections remain open. |
