---
title: "Academy Tech PMO — exact 900/901px modal boundary reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-mobile-modal-exact-breakpoint-dispatch]]"
  - "[[academy-tech-pmo-phase3-modal-background-inertness-reconciliation]]"
tags: [academy, tech-pmo, mobile, modal, breakpoint]
---

# Exact 900/901px boundary reconciliation

## Attribution

Arena 2 reports Academy commit `dfd1f19`, parent `492542d`, pushed to the Academy branch. Arena 1 has not independently inspected the source diff or rerun these tests.

## Reported findings/fix

At live `innerWidth` exactly 900, `matchMedia(max-width:900px)` reportedly matches; open drawer is fixed/full viewport with `role=dialog`, `aria-modal=true`, six background inert regions, and Escape close. At 901 it reportedly does not match; dock is static/nonmodal, no inert regions, background focusable, and Escape leaves it open. Reported overflow zero at both widths.

A 901→900→Escape sequence exposed focus restoration to BODY because the original tutor input becomes hidden when the drawer closes at mobile width. Arena 2 reports the restore logic now detects an opener inside the drawer and focuses the page H1 fallback. Added three browser cases and one component case cover exact boundary and crossing. Reported full component suite 89 files/932 tests, drawer suite 18, desktop E2E 13, Pixel5 E2E 13, typecheck clean. Node22/npm vs declared Node26/pnpm; preliminary. No AT, status, content, or acceptance change reported.

## Disposition

The exact-boundary dispatch is reported complete with one focus restoration defect corrected. No screen-reader evidence follows. O3 and Phase3 remain open; no WCAG or task/phase acceptance claim.
