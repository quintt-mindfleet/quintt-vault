---
title: "Academy Tech PMO — Phase 3 Round 41 evidence reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-phase3-preview-access-wcag-fix-dispatch]]"
  - "[[academy-tech-pmo-phase3-journey-wcag-follow-up]]"
  - "[[academy-tech-pmo-phase3-repository-content-review-result]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, round-41, evidence, accessibility]
---

# Phase 3 Round 41 — Arena 1 evidence reconciliation

## 1. Evidence identity and status

This note records the Round 41 evidence report supplied in chat. Arena 1 has not independently fetched platform commit `7ce8091`, opened `docs/academy-phase3-preview-access-and-wcag-evidence.md`, examined its raw evidence files, or rerun tests/browser checks. All Round 41 test and runtime outcomes below are attributed to the report pending independent PMO review.

Reported platform branch: `arena/47675e82-quint-academy-platform`; commit `7ce8091`, pushed and verified at remote. Report says worktree is clean except the pre-existing untracked `google_drive/` mirror.

**Phase 3 remains in progress.** No task or phase is marked Verified/Accepted here. Round 41 reports material progress on the actual preview route and fixes known accessibility defects, while explicitly withholding WCAG 2.2 AA completion.

## 2. Objective A — development-preview access

Arena 2 reports a tracked development-only preview shell at `tooling/preview/dev-preview-shell.mjs` that:

- refuses to run with `NODE_ENV=production`;
- requires `ACADEMY_PREVIEW_DEVELOPMENT_REVIEW=1` and grants development-review access across the four programmes;
- leaves entitlements empty and creates no enrollment, payment, eligibility, or entitlement state;
- serves auth/home/progress in memory while reading all lesson/practice/scenario/overview bodies from the repository content API on port 3002;
- leaves the legacy port-3000 mock unchanged.

The reported overlay-free journey at the real preview origin passed 67/67 assertions, with zero failed requests and one progress POST. Reported evidence includes FDE development-review status, all five modules, six lesson links/eight practice links in the tested path, completion progress persisting through refresh without a duplicate write. This addresses the earlier defect where a test-only network overlay showed FDE access while the shipped preview remained locked.

This is a **development-only review path**, not learner authentication, entitlement, production access, or release authorization. Arena 1 has not independently verified production refusal or the runtime isolation boundary beyond Arena 2's report.

## 3. Objective B — reported accessibility fixes

Arena 2 reports fixing all previously confirmed defects:

- duplicate `<main>` and missing error-page `<h1>`;
- skipped heading levels;
- static document title;
- unnamed unavailable-lesson control;
- four prior contrast failures;
- 320px FDE-practice horizontal overflow.

The reported preview-origin audit has 17/17 scoped checks passing over 10 routes, with one main, one h1, one skip link, no unnamed DOM/AX controls, no heading skips, no overflow, and measured contrast ratios 5.37, 7.04, 6.52, 11.73, and 6.57:1. Raw details are said to be in `docs/evidence/phase3-round41/` in the platform repo.

However, Arena 2 explicitly states **WCAG 2.2 AA is not claimed**. Gradient/image-backed text contrast is not fully certified, and multiple criteria remain Not run, including 1.4.4, 1.4.11, 2.4.11 and most of 3.3; no axe/Lighthouse/screen-reader session exists. A scoped 17/17 pass does not substitute for assessment of untested applicable criteria.

## 4. Reported validation and non-actions

Arena 2 reports:

- frontend 82 files / 854 tests pass;
- root 6 files / 72 tests pass;
- root and frontend typecheck exit 0;
- frontend build exit 0 (192 modules), with no preview-shell marker in the production bundle;
- `git diff --check` clean;
- no DB/Supabase, migration, seed, publication, deployment, or new dependency;
- no content disposition or enrollment/entitlement/payment policy change.

These results remain report-attributed until independently reviewed. The two content-scanner text matches are reported as ordinary learner prose, not internal-content leaks.

## 5. PMO conclusion and next work

The Round 41 report closes the earlier **actual preview FDE access** defect at the development-review layer and reports fixes for known WCAG issues. It does **not** close Phase 3: comprehensive WCAG 2.2 AA evidence remains open, and Arena 1 has not independently reconciled the report's raw results or production refusal boundary.

Next, Arena 2 should continue the Phase 3 accessibility close-out from `[[academy-tech-pmo-arena2-phase3-accessibility-closeout-dispatch]]`:

1. Reconcile the report's WCAG criterion inventory against the full applicable WCAG 2.2 AA checklist for the in-scope screens.
2. Run or conduct each currently Not-run applicable check with tooling already available; do not install dependencies or claim a criterion passed from a code-level guess.
3. Complete gradient/image-backed text contrast measurement using actual rendered pixels and backgrounds; record the measurement method and route/state.
4. Review the development-preview production refusal/isolation test and ensure no production bundle/config enables the development shell or review access.
5. Fix confirmed failures and add regression checks. Return a criterion-by-criterion evidence matrix, exact commands/results, commit identity, and limits.

No database or Mac work is part of this close-out. Keep Phase 3 in progress until the controlling plan's end-to-end and accessibility done-when evidence is met and Arena 1 records acceptance in the status ledger.
