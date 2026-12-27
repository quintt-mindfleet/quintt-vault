---
title: "Academy Tech PMO — Arena 2 declared-toolchain Phase 3 validation"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-t07-name-onboarding-reconciliation]]"
  - "[[academy-tech-pmo-phase3-round57-reflow-reconciliation]]"
  - "[[academy-tech-pmo-phase3-round56-regression-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, validation, toolchain]
---

# Arena 2 — engine-matched Phase 3 validation

## Objective

Close the toolchain evidence gap for the current Academy platform tip containing T07 `bccee09637ed1387b5550c5da8f8093670b4a38e`, Round57 reflow `a882f13e65d41e971d4668bdac1960b50b622d83`, and Round55 fixes. Use an already-provisioned authorized host where the exact declared Node `26.14.0` and pnpm `11.5.2` are available. This dispatch does not authorize installing or downloading tools.

## Required checks (no DB)

1. Record branch, exact HEAD, Node/pnpm versions, OS, and whether dependencies were pre-existing.
2. Run the focused Phase 3 frontend suites covering T07 onboarding, lessons/audio/resume, T12 progress states, T14 learner-safe boundary, T16 routes/scenarios, shared navigation, and reflow.
3. Run the full frontend suite and frontend/root typechecks if dependencies/toolchain are already available.
4. Run the Round56 API/fixture browser regression and Round57 real-browser reflow Playwright specs with the existing local preview/testing infrastructure. Distinguish API mode from fixture-only routes.
5. Run T16 scenario-selection and content-seed-selection tests; confirm the canonical manifest hash path.
6. Capture exact command output and exit codes, warnings, screenshots/artifacts, and every test skipped or blocked.

## Stop conditions and constraints

If Node 26.14.0/pnpm 11.5.2 are unavailable, stop before any install/Corepack fetch/engine bypass and return the environment blocker; do not repeat under Node 22 and label it matched. No DB/Supabase, migrations, seeds, network data, installs, publication, deployment, release, content edits, WCAG matrix/PMO status change, or AT claims. The privacy notice remains blocked pending authoritative approval; this dispatch cannot resolve it. Do not accept tasks or Phase 3. Return evidence to Arena 1.
