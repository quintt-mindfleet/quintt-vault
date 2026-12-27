---
title: "Academy Tech PMO — Arena 2 mobile lesson spec correction"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-mobile-lesson-triage-reconciliation]]"
  - "[[academy-tech-pmo-arena2-mobile-lesson-layout-triage-dispatch]]"
tags: [academy, tech-pmo, mobile, e2e]
---

# Arena 2 — correct desktop/mobile lesson test scope

## Authorization

Based on your read-only triage report, Arena 1 authorizes a **test-only** correction in `apps/frontend/e2e/lesson-authenticated.spec.ts`.

1. Scope the three existing desktop geometry/lesson/return tests to 1440x900 using established repo conventions; do not silently skip them or change their meaning.
2. Add focused 390x844 mobile assertions for the actual current route behavior: `/ask` opens the full-screen tutor drawer and shows its drawer-bar Close control; closing it removes the open state and permits the Return to learning path navigation; a plain lesson has no tutor slot, no horizontal overflow, and its return link navigates correctly.
3. Keep desktop and mobile tests explicit and meaningful. Do not change `playwright.config.ts`, production source/CSS/routing, content, preview policy, or fixtures.

## Do not cover/claim

Do not encode or alter Escape dismissal, focus containment, backdrop dismissal, modal semantics, AT, or WCAG behavior: these are unresolved O3 questions. Do not infer product defect or mobile contract beyond the observed existing behavior. No status/matrix/PMO/acceptance changes.

Use existing dependencies only. Preserve all existing preview servers including `:5187`, `:3011`, `:5186`, `:3003`, `:3000`. Run the focused spec on desktop and Pixel 5 plus related relevant tests only; report exact commands/results and declared-toolchain mismatch (Node22 vs Node26/pnpm). No installs/engine bypass, DB/content changes, release, or deployment. Inspect diff and commit/push only the authorized test file to current Academy branch; report hash and any failures honestly.
