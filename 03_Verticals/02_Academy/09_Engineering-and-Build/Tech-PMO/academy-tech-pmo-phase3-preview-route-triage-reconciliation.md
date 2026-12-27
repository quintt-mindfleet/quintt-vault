---
title: "Academy Tech PMO — preview route test triage reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-preview-route-test-triage-dispatch]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, e2e]
---

# Preview route test triage reconciliation

## Reported outcome (not independently verified)

Arena 2 reports Academy test-only commit `03292effb9083932c1fafdbe7843b2d692aba768`, parent `020f6d9`, changing only `apps/frontend/e2e/lesson-authenticated.spec.ts` (+39/−3). Its source inspection finds preview login intentionally lands at `#/` (persona home), with source comment and other tests/docs corroborating the route; it reports the prior UUID lesson IDs were stale and replaces them with current lesson slugs. The journey now follows home → dismiss intro → select Lumi → `#/lumi`, retaining the lesson assertions.

Reported results with existing deps and a temporary `/tmp` Playwright config: focused desktop spec 3/3 passed twice; related preview-login spec 2/2 passed. Node 22/npm environment differs from declared Node 26.14/pnpm 11.5.2, so preliminary only. Arena 2 reports the source Vite server at `0.0.0.0:5187` remains running; preserve it and do not restart/stop any existing Academy preview services.

## Additional issue for triage

Arena 2 reports the repo Playwright config runs the three tests in both desktop and Pixel 5 projects: mobile test 1 fails a desktop-only dock-position assertion (left=0 at 390px); mobile test 3 times out, while test 2 passes. These were hidden by the old landing-route assertion and are now exposed. Do not silently skip or reclassify them. Determine whether the assertions are intentionally desktop-only, whether mobile is a required supported layout with a real layout defect, or whether the tests should be split/scoped while preserving separate mobile coverage. Report source/contract basis and smallest safe recommendation. The 390px finding must not become a claimed pass.

No task or phase acceptance, WCAG status, AT result, or overall AA claim follows from these preliminary runs. Phase 3 remains in progress.
