---
title: "Academy Tech PMO — Arena 2 preview route test triage"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-t07-app-wide-gate-reconciliation]]"
  - "[[academy-tech-pmo-phase3-round60-preview-gate-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, tests, preview]
---

# Arena 2 — triage stale preview route expectation

## Finding

Round59 handoff reports `apps/frontend/e2e/lesson-authenticated.spec.ts` fails 3/3 because it expects `#/lumi` after preview login, while the current app routes to `#/` since `bccee09`; Arena 2 says the same failure reproduces on the pre-change tree. This is a likely stale test expectation, but verify the intended preview-login route before changing it.

## Work

1. Inspect the failing spec, current router, preview shell response, and tests/docs defining preview-login's intended landing route.
2. Determine whether `#/` is the intended route or the app regressed from the spec's intended `#/lumi` behavior.
3. If the spec is stale, update only the expected route/assertions and preserve the intended learner path coverage (continue from home into Lumi as needed). If application behavior is wrong, report the exact requirement/source and propose the smallest fix; do not silently change routing.
4. Run the focused Playwright spec and related T07 preview-login tests using existing dependencies. Record environment/toolchain mismatch; no install/engine bypass.

## Constraints

No DB, migrations, seeds, content changes, preview-policy changes, production code routing changes unless source requirements prove a regression, publication, deployment, release, matrix/PMO changes, AT claims, task acceptance, or Phase 3 acceptance. Return findings, changed files, exact commands/results, and commit to Arena 1.
