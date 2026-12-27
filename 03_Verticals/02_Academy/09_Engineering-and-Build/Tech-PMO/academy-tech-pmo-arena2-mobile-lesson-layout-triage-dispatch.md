---
title: "Academy Tech PMO — Arena 2 mobile lesson layout/test triage"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-preview-route-triage-reconciliation]]"
  - "[[academy-tech-pmo-phase3-round57-reflow-reconciliation]]"
tags: [academy, tech-pmo, mobile, e2e]
---

# Arena 2 — triage mobile failures exposed by route-test repair

## Reported concern

The corrected `lesson-authenticated.spec.ts` reportedly passes desktop 3/3 twice, but running repo Playwright projects also exposes mobile failures: the tutor slot is not right-docked at 390px (left=0) and a lesson return-path test times out. Do not suppress these failures without deciding their contract.

## Required inspection

1. Read `lesson-authenticated.spec.ts`, `playwright.config.ts`, responsive layout source/styles, lesson navigation/return control, and any mobile-specific requirements or tests. Confirm whether these tests are tagged/named desktop but configured for both projects.
2. Distinguish a valid responsive layout (no right docking expected at mobile) from an actual usability/reflow defect. The required 320px text-spacing/reflow evidence and focusable internal scrolling of wide tables remain relevant; do not overstate single-column reflow.
3. Determine why the return-path test times out on Pixel 5 (selector/path/product issue vs viewport-specific failure), with exact trace/assertion evidence.
4. Recommend the narrowest fix. If assertions are explicitly desktop-only, constrain only those assertions to desktop and add/retain meaningful mobile route/return coverage. If mobile behavior violates an explicit contract, identify that source and propose the minimal product fix. Do not change code until the source/contract conclusion is clear.
5. Use existing dependencies and focused existing tests only; no install/engine bypass. Preserve all preview servers; do not stop/restart `:5187`, `:3011`, `:5186`, `:3003`, or `:3000`.

## Guardrails

No DB, content, preview-policy changes, production layout/routing changes without cited contract, release/deployment, PMO/WCAG matrix updates, AT claims, task acceptance, or Phase 3 acceptance. Record Node 22 vs declared Node26/pnpm mismatch. Report exact commands and outcomes; do not claim the mobile failures pass unless they actually do.
