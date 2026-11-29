---
title: "Academy — Markdown PMO Operating Model"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-executive-pmo-dashboard-v0.1]]", "[[academy-pmo-master-index-v0.1]]", "[[academy-pmo-operating-guide-v0.1]]", "[[academy-authoring-tracker-v0.1]]", "[[academy-development-tracker-v0.1]]", "[[academy-system-component-tracker-v0.1]]", "[[academy-pmo-decision-register-v0.1]]", "[[academy-pmo-risk-issue-dependency-register-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/03_Governance-and-Compliance/PMO-History/academy-markdown-pmo-operating-model-v0.1.md"
tags: [academy, pmo, markdown, governance, draft]
---

# Academy — Markdown PMO Operating Model

> The Founder wants Markdown as the day-to-day PMO reference. This is an initial operational design, not proof of a complete delivery plan. No development or external-system work is authorised here. The old Excel workbook is **stale** and is retained, not deleted, recalculated or silently promoted. The old workbook-focused guide remains historical until updated by controlled PMO review.

## 1. Files and purposes

| File | Purpose | Record authority / update rule |
|---|---|---|
| [[academy-executive-pmo-dashboard-v0.1|Executive Dashboard]] | Founder-facing RAG, KPIs, priorities and gates. | Manual snapshot; derive from source records; update date, numerator, denominator and evidence when changed. |
| [[academy-pmo-master-index-v0.1|Master Index]] | Current authoritative historical deliverables, decisions and overall PMO sequence. | Maintain decision IDs and accepted source links here. Do not silently move/erase historical records. |
| [[academy-pmo-decision-register-v0.1|Decision Register]] | Single-file readable mirror of D-series decisions. | Master Index remains source until a controlled migration is agreed. Refresh this mirror after recording decisions; do not let two independent copies diverge. |
| [[academy-pmo-risk-issue-dependency-register-v0.1|Risk, Issue and Dependency Register]] | Initial RAID view of possible harms, actual problems and prerequisites. | Existing R-001–003 are references to Master Index. New issue/dependency IDs originate here; reconcile related master risk records rather than inventing duplicate IDs. Ratings and ownership unknown until assessed. |
| [[academy-authoring-tracker-v0.1|Authoring Tracker]] | Vault document authoring, review, approval and next layer. | Summary links to Master Index and architecture tracker. Never mix authoring completion with built functionality. |
| [[academy-system-component-tracker-v0.1|System and Component Tracker]] | Logical system, component and persona design inventory with dependencies and scope. | Source for architecture design status and the fixed-cohort system KPI; the starting grouping is Founder-approved but can be revised through review. |
| [[academy-development-tracker-v0.1|Development Tracker]] | Epics, features, stories, tasks/subtasks, sprint register and evidence. | No development or sprint authorised. Backlog items require approved requirements and acceptance criteria before commitment. |

## 2. Operating cadence and traceability

1. When a decision is made, add or update the appropriate D-ID in the **Master Index**, link its source and preserve earlier decisions. Refresh the single-file decision mirror; never treat a publication as approval.
2. Update the relevant source tracker first: authoring deliverable, system/component, RAID or development item. Link related IDs; avoid copying learner records, secrets, credentials or full private conversations.
3. Refresh the executive dashboard **manually in the same work unit**, including date, evidence, RAG and any valid numerator/denominator. A denominator change is recorded and must not manufacture progress. State unknown or not assessed rather than green.
4. Founder reviews decisions, risks, gates and capacity at a frequency to be agreed. No owner, sprint, target date, severity or budget is invented. Naming a founder accountable does not imply a technical owner is appointed.
5. A gate passes only on the agreed evidence and authorised human acceptance; architecture authoring, development readiness and learner release are different gates. Blocked work remains visible with its dependency. Use change history when scope changes.

## 3. KPI and RAG convention

- Green = approved/passed for the named scope; amber = work or review pending; red = blocked/not authorised; grey = unknown/not assessed. Colours do not substitute for an assessed severity or a due-date breach.
- Percent = accepted count ÷ explicitly defined eligible count × 100, with the exact cohort and evidence visible. Example: the two named cross-domain foundations are 2/2 approved; this says nothing about overall product or development completion.
- No approved denominator or verified evidence → `N/A`, not 0% or 100%. Do not sum architecture, authoring and development percentages. Sprint velocity, burndown and budget variance are unavailable until real sprint, estimation and financial baselines exist.

## 4. How this evolves

This initial setup does not claim the older PMO was empty: it preserves its decision history, risks, master plan, workbook and old dashboard. Assess whether to make the standalone Decision Register the canonical record and split RAID into individual files in a separately controlled migration, including history, inbound links and duplication checks. No such migration is performed here. Future sprints, storyboards, epics and tasks require their own scope and readiness work.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Markdown-first PMO file purposes, ownership, snapshot controls and RAG/KPI rules, retaining prior records. |
| v0.1 | 2026-11-23 | Recorded approval of the starting system grouping; individual system designs remain separate. |
