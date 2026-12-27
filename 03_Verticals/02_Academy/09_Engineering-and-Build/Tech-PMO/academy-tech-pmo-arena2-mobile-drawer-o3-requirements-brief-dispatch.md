---
title: "Academy Tech PMO — Arena 2 mobile drawer O3 requirements brief"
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
  - "[[academy-tech-pmo-phase3-mobile-lesson-spec-correction-reconciliation]]"
tags: [academy, tech-pmo, mobile, accessibility, requirements]
---

# Arena 2 — O3 mobile tutor drawer requirement/evidence brief (read-only)

## Purpose

The mobile lesson test correction reportedly passes for visible drawer/close/return behavior. Earlier exploratory checks reported Escape does not close the drawer, focus can move behind it, and backdrop dismissal is ineffective under the dock. These are unresolved O3 advisory findings, not yet an approved contract or a WCAG failure.

## Work

Read current source, existing product/design requirements and relevant tests/docs for the `/ask` tutor drawer at <=900px. Produce a short decision brief with:

1. What behavior is explicitly specified vs merely implied by `role`, `aria-modal`, overlay/backdrop, labels and visible Close control.
2. Exact source paths/lines and existing test coverage for Escape, focus entry/containment/return, backdrop click, close control, and reading/navigation behind the overlay.
3. Whether implementation has dialog/modal semantics; do not infer user intent solely from visual overlay styling.
4. Minimal coherent options for the product owner: (A) treat as modal drawer and implement/test keyboard focus/Escape/backdrop semantics; (B) treat as nonmodal disclosure and change overlay/backdrop/semantics; or (C) retain behavior but explicitly document accepted limitations. Include impact/risk, but recommend no option as already approved.
5. A concise explicit decision needed from Founder/product owner. No legal/privacy copy.

## Boundaries

Read-only; no code, tests, docs/matrix edits, reruns, installs, DB/data, or status changes. No browser/DOM/CDP as AT substitute and no AT/WCAG claim. Preserve all existing preview servers. Report exact inspected paths and evidence, not assumptions. This brief cannot accept O3 or close a phase gate.
