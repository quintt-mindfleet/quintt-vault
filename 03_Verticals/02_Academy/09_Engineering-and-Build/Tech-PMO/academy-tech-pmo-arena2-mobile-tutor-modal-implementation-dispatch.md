---
title: "Academy Tech PMO — Arena 2 implement mobile tutor modal drawer"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-mobile-drawer-o3-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, mobile, accessibility, o3]
---

# Arena 2 — implement approved modal behavior for mobile tutor drawer

## Product decision recorded

Founder selected **A — modal drawer** for `/ask` at <=900px. Arena 1 makes the following technical disposition for coherent behavior: **Escape closes the drawer; clicking the backdrop does not close it** (the existing visible Close control is the explicit close affordance). Backdrop should be decorative/non-interactive and not announced as a “Close tutor panel” button. Maintain the existing visual overlay, except minimal layout adjustment if needed to make a clearly modal drawer.

## Required implementation

- Apply true dialog semantics to the mobile open drawer: `role="dialog"`, `aria-modal="true"`, labelled by the visible drawer title; ensure no duplicate/ambiguous landmark exposure while open. Preserve TutorPanel's conversation semantics.
- On open, move focus to the drawer's visible Close control (or a more appropriate first interactive control if source design justifies it); contain Tab/Shift+Tab within the drawer while open; restore focus to the opener when closed. Ensure route `/ask` opens with a reliable in-drawer focus target despite initial route H1 focus behavior.
- Escape closes while open. Backdrop is not a dismiss target; remove its misleading button semantics/accessible name and prevent focus landing on it. Keep the visible Close button functional.
- Expose state on the Ask Lumi/reopen control with `aria-expanded` and `aria-controls` only if it remains available while the drawer is open and the relationship is valid; avoid redundant controls. Do not change desktop dock behavior.
- Add focused component tests for modal semantics, initial focus, Tab and Shift+Tab containment, Escape close, focus restoration, and no backdrop dismissal. Add/update mobile browser test assertions where feasible. Existing 390x844 drawer/return tests must remain.

## Test and reporting constraints

Use existing dependencies only; no installs or engine bypass. Run focused component and mobile/desktop E2E tests; report exact commands/results and Node22 vs declared Node26/pnpm mismatch. Do not stop/restart any existing preview server. No DB/content/fixture changes, releases/deployments, PMO/WCAG matrix edits, AT claims, task or Phase 3 acceptance. Browser/component tests are not AT evidence. Inspect diff, commit/push only the implementation and tests directly required for this change to the current Academy branch. If a specified behavior cannot be implemented cleanly, stop and report the precise blocker rather than relaxing the modal contract.
