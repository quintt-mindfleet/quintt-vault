---
title: "Academy Tech PMO — Arena 2 AG-FQP M04 selection coverage audit"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-exit-readiness-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, ag-fqp, coverage]
---

# Arena 2 — read-only AG-FQP M04 scenario-selection coverage audit

## Purpose

The exit-readiness report says AG-FQP M04 scenario-selection coverage is not demonstrated. Establish whether current committed source/tests/evidence actually exercise learner selection and resulting scenario transition, or whether that row is correctly marked not demonstrated.

## Audit

1. Locate the current M04 scenario-selection UI, data source, and route/state transition.
2. Inventory relevant component/unit, integration, API-boundary, browser/E2E tests and committed evidence. Cite exact paths and test names; distinguish implementation presence from exercised behavior.
3. Verify whether tests select a scenario through the learner-facing control and assert the resulting selected scenario/state. A catalogue render or direct route/API fetch alone is not selection coverage.
4. If coverage exists, state exact command/result and environment/toolchain. If absent, propose the smallest focused test that would demonstrate it; do not implement in this audit.
5. Note any seeded-vs-live data boundary and what the test does not prove.

## Constraints

Read-only audit: do not change code, tests, content, data, fixtures, DB/migrations/seeds, docs/matrix/PMO status, run installs, or claim acceptance. Use existing dependencies only if a focused test is already practical; no toolchain bypass. Preserve existing preview servers. Report exact source paths, test names, commands/results, limitations, and a concise next action. This audit cannot close a task or Phase 3 gate by itself.
