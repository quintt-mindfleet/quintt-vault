---
title: "Academy Tech PMO — Arena 2 accessibility observation source review"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-at-review-environment-limitation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, accessibility, source-review]
---

# Arena 2 — source-level accessibility follow-up

## Why this work proceeds

Real AT testing remains blocked by the sandbox. Do not repeat AT environment probes or claim AT results. The Round 48 browser-only report contains four observations that can be triaged at source level while a real AT session is unavailable. This dispatch is a separate repository-backed engineering review; it does not replace the AT gate.

## Scope

In the Academy platform repo, inspect source and tests for these observations from the reported Playwright run at `bf4517e`:

1. Lesson route activation focused the step H2 rather than page H1; focus outline computed as none.
2. AG-FQP learning-path action links expose repeated names “Start lesson” / “Start practice”; assess whether surrounding module/lesson context is programmatically included in each link's accessible name/context.
3. Four practice response textareas share the label “YOUR REFLECTION”; assess whether their specific section/task context is programmatically associated with each control.
4. `role=status` saved-on-device and `role=alert` unavailable-lesson announcements; inspect role, updates, and focus behavior in source/tests. Do not infer actual screen-reader announcement from implementation alone.

Treat the fixture-only “Skip step timing (admin)” control as development-only/non-production unless source evidence disproves the gate. Do not broaden scope to unrelated accessibility findings.

## Required outcome

For each observation, map exact component/source location, current accessible name/relationship/focus behavior, relevant expected outcome, and classify as: no source defect evident / deterministic source defect / cannot determine without AT. If a deterministic issue is evident from code and repository tests, implement the narrowest fix and add a regression test. Preserve visible copy and learner content unless necessary; do not change content/PMO policy. If a potential issue depends on actual announcement or assistive-tech behavior, leave it open for the real AT session rather than guessing.

Run relevant focused tests, typecheck if applicable, and `git diff --check`; report exact commands/results, changed files, and route coverage. Keep browser/DOM evidence separate from AT evidence. No database, migrations, seeds, publication, deployment, release, or changes to WCAG matrix/PMO status. Do not claim AT pass, WCAG 2.2 AA, or Phase 3 acceptance. Return findings and commit to Arena 1.
