---
title: "Academy Tech PMO — Arena 2 add mobile modal to AT procedure"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-mobile-evidence-note-reconciliation]]"
  - "[[academy-tech-pmo-phase3-at-review-environment-limitation]]"
tags: [academy, tech-pmo, phase-3, at, mobile]
---

# Arena 2 — add focused mobile tutor modal checks to existing AT procedure

## Purpose

The mobile `/ask` drawer is now reported implemented as a modal, but no real screen-reader session exists and O3 remains open. The existing AT procedure should explicitly include this state so the eventual graphical-host review tests it without substituting browser/DOM checks.

## Work

Locate the current self-contained Phase 3 AT procedure. Add a narrowly scoped mobile drawer section that instructs the qualified reviewer to use an actual supported screen reader (VoiceOver/NVDA/JAWS) on a graphical host and check:
- at 390px `/ask`, announcement of dialog name and modal state; conversation landmark/role and live updates;
- focus arrival at visible Close, Tab/Shift+Tab containment, Escape closure, focus return to a visible page target;
- background content is not exposed or operable while modal is open; the close action remains discoverable;
- repeat at 900 CSS px and 901 CSS px where feasible, confirming mobile modal vs desktop dock semantics; do not claim mobile behavior at 901.

Record test environment (OS/browser/AT versions, viewport and commit), actual observed utterances/behavior, pass/fail/not-run with evidence references, and limitations. Clearly state automated tests do not substitute for AT, and leave phase/task/WCAG conclusions unchanged. If the existing process requires reviewer identity or qualification, preserve its controls; do not invent evidence or pre-fill outcomes.

## Boundaries

Docs-only update to the existing procedure (not the matrix or ledger status). No tests, installs, screen-reader emulation, DOM/CDP, DB/content, release/deployment, status/acceptance promotion, or overall AA claim. Preserve all preview services. Return exact path/diff/commit; do not claim this procedure addition completes AT.
