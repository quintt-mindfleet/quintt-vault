---
title: "Academy Tech PMO — Arena 2 exact 900/901px modal breakpoint verification"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-modal-background-inertness-reconciliation]]"
  - "[[academy-tech-pmo-arena2-modal-background-inertness-review-dispatch]]"
tags: [academy, tech-pmo, mobile, breakpoint, modal]
---

# Arena 2 — verify exact 900/901px modal boundary

## Purpose

Prior transition report says browser tests use 390px and 1200px endpoints, not the exact CSS boundary. The drawer uses `max-width: 900px`; verify the modal/inert behavior at 900 and 901, including after resizing while open.

## Work

Add or extend focused browser tests to establish:
- at exactly 900 CSS px, open drawer has dialog/aria-modal semantics, background siblings inert, focus contained, Escape closes and restores;
- at exactly 901 px, dock is nonmodal, no modal inertness remains, and Escape does not close the dock;
- resize 900→901 and 901→900 applies/removes modal semantics and inertness without losing focus from controls that remain visible.

Use an existing temporary harness if needed; do not add environment-specific config to repo. Run focused browser tests and relevant component tests with existing dependencies. If test shows a mismatch at the boundary, make the smallest code/test fix and report exact diff. If it passes, test-only additions are acceptable. No unrelated refactor.

## Guardrails

No AT claim or WCAG status/acceptance update; no DB/content/fixture changes, installs, engine bypass, PMO/matrix edits, release/deployment. Preserve all preview servers. Report exact commands, outcomes, Node22 vs declared Node26/pnpm mismatch, and commit/push only necessary files to the current Academy branch.
