---
title: "Academy Tech PMO — Arena 2 modal background inertness review"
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
  - "[[academy-tech-pmo-phase3-breakpoint-transition-reconciliation]]"
tags: [academy, tech-pmo, mobile, modal, accessibility]
---

# Arena 2 — review and implement background inertness for mobile modal

## Context

Founder selected a true modal drawer for `/ask` at <=900px. Academy `900d2d7` reportedly applies dialog/aria-modal, focus trap, Escape, and restoration, but explicitly leaves the page behind the dialog non-inert. The breakpoint follow-up reports focus handling across resize. A true modal must ensure background content is not operable while open; `aria-modal` is a semantic declaration and is not itself browser-enforced inertness.

## Work

1. Inspect current Academy HEAD and DOM structure around `LessonPlayer`/application shell. Identify the narrowest robust way to make all non-dialog page content inert while the mobile drawer is modal, without making the dialog a descendant of the inert subtree.
2. Implement inert background behavior only while `drawerModal` is true; restore prior inert state exactly on close, Escape, unmount, and both breakpoint transitions. Do not set inert on desktop dock. Avoid clobbering pre-existing inert values or other app state.
3. Add focused component/browser tests: background control is inert while modal open; dialog and Close remain usable; close and breakpoint widening restore background interactivity; narrowing applies inert again. Use supported `inert` DOM property/attribute without polyfill/install unless existing project conventions require otherwise.
4. Verify no focus trap regression. Run focused modal component tests and desktop/mobile browser tests using existing dependencies. Report exact commands/results and Node/toolchain mismatch.

## Boundaries

No AT substitute: these tests do not prove screen-reader behavior. No AT/WCAG or acceptance claim. No DB/content/fixture/PMO/matrix changes, install/engine bypass, release/deployment. Preserve all preview servers. Inspect diff, commit/push only directly necessary code/tests to current Academy branch. If safe subtree inerting cannot be achieved without architectural side effects, stop and report rather than applying inert to an ancestor containing the dialog.
