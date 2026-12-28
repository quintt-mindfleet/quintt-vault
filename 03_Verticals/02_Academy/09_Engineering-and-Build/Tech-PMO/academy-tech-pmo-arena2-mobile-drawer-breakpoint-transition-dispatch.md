---
title: "Academy Tech PMO — Arena 2 mobile drawer breakpoint-transition coverage"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-mobile-tutor-modal-implementation-reconciliation]]"
  - "[[academy-tech-pmo-arena2-mobile-tutor-modal-implementation-dispatch]]"
tags: [academy, tech-pmo, mobile, e2e, modal]
---

# Arena 2 — validate drawer behavior crossing 900px breakpoint

## Purpose

Academy `900d2d7` is reported to make modality depend on `matchMedia("(max-width: 900px)")`; the implementation report says resizing across the breakpoint while the drawer is open is untested. Ensure state/semantics/focus remain coherent through both directions without changing intended desktop behavior.

## Work

1. Inspect the implemented hook/effects and existing modal component/E2E tests at current Academy HEAD. Confirm whether opening at <=900 then resizing to >=901, and opening at >=901 then resizing to <=900, produces expected role/aria-modal, focus, Escape behavior and layout.
2. Add focused tests for both transitions using existing test infrastructure. Assert modal semantics and focus behavior at mobile width; assert desktop dock semantics and no modal Escape close at desktop width; assert re-entry into mobile restores modal semantics and focus containment. Do not assert screen-reader behavior or claim AT/WCAG.
3. Fix implementation only if the tests demonstrate an actual broken state; keep changes limited to LessonPlayer and directly related tests. Preserve approved behavior: mobile Escape closes, backdrop is decorative/non-dismissible, visible Close is explicit; desktop dock remains nonmodal.
4. Run focused component tests and desktop/mobile browser spec with existing dependencies only. Report exact command/results and Node22 vs declared Node26/pnpm mismatch. No install/engine bypass.

## Guardrails

No DB/content/fixture changes, server restarts/stops, PMO/WCAG matrix/status changes, task/phase acceptance, AT claims, release, or deployment. Preserve active preview services. Inspect diff, commit/push only necessary implementation/tests to the current Academy branch. Report any limitation precisely.
