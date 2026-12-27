---
title: "Academy Tech PMO — Arena 2 Phase 3 text-spacing reflow remediation"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round56-regression-reconciliation]]"
  - "[[academy-tech-pmo-phase3-round43-accessibility-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, accessibility, reflow, remediation]
---

# Arena 2 — 320px text-spacing overflow remediation

## Finding to resolve

Round 43 reported that applying the WCAG text-spacing override causes horizontal scroll at 320px on discovery/practice surfaces (reported widths 354px/332px), although no clipping was observed. Round 56 did not retest this. Treat it as an open concrete reflow residual, not an accepted condition.

## Work

1. In the Academy platform, reproduce with the existing responsive/browser test harness at 320 CSS px and the WCAG text-spacing values (line height 1.5, paragraph spacing 2em, letter spacing 0.12em, word spacing 0.16em).
2. Identify the exact overflowing elements on discovery and practice, and whether the same issue affects programme learning or other Phase 3 learner routes.
3. Make the narrowest CSS/layout fix that allows content and controls to reflow without loss, clipping, overlap, or horizontal scrolling at 320px. Preserve normal desktop layout and keyboard usability.
4. Add a regression test that measures actual rendered geometry in a real browser if existing Playwright infrastructure supports it. Do not rely solely on CSS string assertions or jsdom for a layout claim.
5. Re-run relevant Round 56 journey tests. Report before/after widths, selectors/elements, routes, screenshots, exact commands, browser version and limits.

## Constraints

No DB/Supabase, migrations, seeds, install, publication, deployment, release, WCAG matrix/PMO status changes, or AT claim. Use existing dependencies. Report declared-toolchain mismatch; do not install or bypass engines. Keep AT and overall AA status separate. Return proposed commit and evidence to Arena 1; do not mark Phase 3 accepted.
