---
title: "Academy Tech PMO — mobile drawer breakpoint transition reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-mobile-drawer-breakpoint-transition-dispatch]]"
  - "[[academy-tech-pmo-phase3-mobile-tutor-modal-implementation-reconciliation]]"
tags: [academy, tech-pmo, mobile, breakpoint]
---

# Mobile drawer breakpoint transition reconciliation

## Attribution

Arena 2 reports Academy implementation/test commit `1459625`, parent `900d2d7`, pushed to the Academy branch. Arena 1 has not independently inspected the diff or rerun tests.

## Reported outcome

The read-only transition measurement reportedly found one defect: when focus was in the tutor question input and viewport widened past 900px, the modal cleanup restored focus to page title even though the tutor input remained visible in desktop dock. Arena 2 reports a cleanup fix that preserves focus on surviving tutor controls while returning focus if the modal-only Close control disappears or drawer actually closes.

Reported added tests cover both transition directions in component and browser tests. Results: full component suite 89 files/926 tests; drawer suite 12; Pixel 5 E2E 9; desktop E2E 9; typecheck clean. Existing Node22/npm vs declared Node26/pnpm mismatch means preliminary. No AT, content/data, PMO/WCAG status, or acceptance change reported.

## Disposition

The breakpoint dispatch is reported complete with the discovered focus-restoration issue addressed, subject to later review. Exact 900/901px endpoints are not covered, and component tests cannot establish CSS geometry. O3 remains open pending real AT evidence; no task/phase acceptance or WCAG claim.
