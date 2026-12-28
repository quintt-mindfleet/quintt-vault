---
title: "Academy Tech PMO — mobile modal background inertness reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-modal-background-inertness-review-dispatch]]"
  - "[[academy-tech-pmo-phase3-mobile-tutor-modal-implementation-reconciliation]]"
tags: [academy, tech-pmo, mobile, modal, inert]
---

# Mobile modal background inertness reconciliation

## Attribution

Arena 2 reports Academy commit `492542d`, parent `1459625`, pushed to the Academy branch. Arena 1 has not independently inspected the diff or rerun tests.

## Reported implementation and verification

Arena 2 inspected the live DOM and reports inert applied to sibling branches along the dialog-to-body path, not to any dialog ancestor or the dialog itself. It reports prior inert attributes preserved, restoration on close/unmount/resize, and dialog interaction maintained. Added 5 component cases and browser assertions for background inertness, focusability, typing, close/restore, breakpoint transitions, and desktop non-inertness.

Reported results: component suite 89 files/931 tests; drawer suite 17; desktop and Pixel 5 E2E 10 each; typecheck clean. Node22/npm vs declared Node26/pnpm mismatch; preliminary. Arena 2 reports no AT, WCAG, PMO/matrix/status, task/phase acceptance, DB/content changes, or server disruption.

## Remaining limitations

Reported one-shot sibling inerting may not cover nodes appended later outside the React subtree; no current preview instance was reported. This is not independently confirmed. Component tests observe attributes; browser run reportedly checks focusability. No real screen-reader evidence; O3 stays open pending AT on graphical host. These reports do not establish WCAG conformance or task/phase acceptance.
