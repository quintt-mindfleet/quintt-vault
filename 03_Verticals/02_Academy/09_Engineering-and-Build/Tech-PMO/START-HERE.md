---
title: "Academy Tech PMO — Start Here"
type: vertical-kb
status: living
version: v1.0
last_updated: 2026-12-20
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
  - "[[academy-tech-pmo-repository-audit-baseline]]"
  - "[[academy-tech-pmo-task-packs-index]]"
  - "[[academy-tech-pmo-authoring-and-delivery-register]]"
  - "[[academy-tech-pmo-executive-dashboard]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Tech-PMO/START-HERE.md"
tags: [academy, tech-pmo, navigation, control]
---

# Academy Tech PMO — Start Here

## Control documents and authority

1. **Technical authority:** Founder-reviewed and approved technical sources in the Vault. For each task, read the exact relevant Architecture, ADR/decision, Specification, Data Model, Contract, Engineering/Build, and Operations/Release sources in the current checkout. Every dispatch must link the applicable files; the PMO does not replace or reinterpret them.
2. **Delivery sequence:** [[academy-tech-pmo-restart-phase-plan|Restart Phase Plan]], Phases 0–10, with T01–T60 task identifiers and phase gates. This is the one controlling sequence.
3. **Current implementation ledger:** [[academy-tech-pmo-restart-status-and-log|Restart Status and Log]]. Keep phase/task status, repository/commit evidence, verification, blockers, and next actions here only. Historical reports do not establish present status until checked against current repository evidence.
4. **Baseline gate:** [[academy-tech-pmo-repository-audit-baseline|Gate B0]] was reconciled by Arena 1 on 2026-12-20 from the Arena 2 audit of `quintt-ai/quint-academy-platform` at `b3b22c9`. The task evidence/status matrix is in the Restart Status and Log. This does not re-review approved Vault sources or grant permission to execute.
5. **Task inputs:** [[academy-tech-pmo-task-packs-index|Eight connected task packs]] and their detailed files give grouped inputs, acceptance boundaries, holds, and handoffs. They are not another plan or status ledger.
6. **Planning/authoring history:** [[academy-tech-pmo-authoring-and-delivery-register|34-item authoring and delivery register]] records its separate planning/authoring dimension. Its counts and statuses do not represent implementation progress.
7. **Historical task detail:** [[academy-tech-pmo-epic-sprint-task-plan|Epic → Sprint → Task document]] retains T01–T60 task-definition and crosswalk material, but its sprint order/status claims are superseded by the Restart Phase Plan and Status Log.
8. **Executive roll-up:** [[academy-tech-pmo-executive-dashboard|Dashboard]] summarizes the register and the current status log; it is not independently maintained as a second task ledger.

## Current next step

Gate B0 is reconciled. The Arena 2 environment could not restore/verify the current Mac database because Docker and the secure snapshot inputs were unavailable; resolve that handoff before database-dependent checks. Then select the next authorized task from the controlling phase plan, read its Founder-approved Vault sources, and follow the permission and environment gates. Do not infer that code presence is verification or phase acceptance.

## Changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-20 | Established Tech PMO authority hierarchy, controlling phase sequence, sole status ledger, and Arena 2 baseline gate navigation. |
| v1.1 | 2026-12-20 | Recorded Gate B0 reconciliation at platform commit `b3b22c9` and updated the next step to the database handoff/runtime gate. |
