---
title: "Academy Tech PMO — Arena 2 nested-list warning triage"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round50-contextual-names-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, accessibility, source-review]
---

# Arena 2 — nested-list warning source triage

## Objective

Round 50 reported that the full frontend suite emits a React `validateDOMNesting` warning in `LearningPathPanel.test.tsx` for `<li>` nested inside `<li>`. Determine whether this is a test-only fixture artifact or reflects invalid markup in a learner-facing component.

## Required work

1. Trace the warning to the exact rendered component/template and test fixture; report the DOM ancestry causing it.
2. Determine whether the same invalid list structure can occur in the actual repository-backed learner route, not just the test.
3. If test-only, fix the fixture/wrapper narrowly and add/adjust a test so the suite no longer emits the warning, without changing learner UI.
4. If production markup is invalid, make the smallest semantic correction preserving list/group structure, links, routes, and visible copy; add a regression assertion on valid nesting.
5. If source evidence is inconclusive, return the evidence and leave it open; do not guess.

Run the focused test, relevant learning-path tests, and `git diff --check`; report exact commands/results and files. This is source/DOM structural triage only, not AT evidence. Do not change WCAG matrix, PMO status, database, migrations, seeds, publication, deployment or release. No AA or Phase 3 acceptance claim. Return findings and commit to Arena 1.
