---
title: "Academy Tech PMO — O3 mobile tutor drawer reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-mobile-drawer-o3-requirements-brief-dispatch]]"
  - "[[academy-tech-pmo-phase3-mobile-lesson-spec-correction-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, mobile, o3]
---

# O3 — mobile tutor drawer reconciliation

## Evidence attribution

Arena 2 reports read-only source/requirements inspection at Academy `a067b5f`; Arena 1 has not independently inspected the Academy source or reproduced the interactions. No edits, tests, installs, server changes, or status changes were reported.

## Reported findings

Arena 2 finds no explicit Academy product/design requirement for `/ask` drawer behavior at <=900px. O3 is listed as “Mobile behaviour (advisory recommended)” and Open. The drawer implementation is described as a visually dimmed full-viewport overlay but semantically a plain `div` around an `aside` complementary landmark; no dialog/aria-modal, Escape handler, focus entry/containment/return, or inert background is reported. A visible Close control exists. The backdrop button's dismissal handler is present, but the dock occupies nearly all backdrop area at 390x844. `Ask Lumi` has no reported `aria-expanded`/`aria-controls`.

Arena 2 reports the mobile test correction covers open/close/return and plain lesson behavior, but not the above semantics. It cites `IntroWalk` as an in-repo modal precedent. These are source observations and prior browser probes only—not a screen-reader result, WCAG finding, or acceptance.

## Product decision required

No behavior should be inferred as accepted from the implementation or visual treatment. The owner must select one of the options in the Arena 2 brief: (A) modal drawer, (B) non-modal disclosure, or (C) retain/document limitations; if A, decide Escape and tap-outside behavior. Until that decision and any resulting verification, O3 stays Open. No WCAG/PMO/task/Phase 3 status changes and no AT/AA claim.
