---
title: "Academy Tech PMO — Arena 2 Phase 3 Round 42 residual accessibility dispatch"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round42-accessibility-reconciliation]]"
  - "[[academy-tech-pmo-arena2-phase3-accessibility-closeout-dispatch]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, round-42, accessibility, verification]
---

# Arena 2 Phase 3 Round 42 residual accessibility dispatch

## Objective

Continue Phase 3 from Round 42. The known defects were remediated and the reported checks improved, but WCAG 2.2 AA is not claimed. Close or explicitly evidence the remaining applicable criteria and resolve the chained reflow measurement discrepancy. Do not repeat already-passing work unless a regression/current-HEAD check requires it.

## Starting point

Read the current Vault [[academy-tech-pmo-phase3-round42-accessibility-reconciliation]] and the platform report `docs/academy-phase3-round42-accessibility-closeout.md` plus raw `docs/evidence/phase3-round42/`. Confirm platform repository, branch, actual current HEAD, and worktree before running checks; use current tree, not an assumed Round 42 commit.

## Work

1. Extract the full criterion matrix from the report. List every WCAG 2.2 A/AA criterion marked Not run, Not applicable, or supported only by source/code inspection. For each, decide applicability for in-scope preview sign-in, home/discovery, learning path, lesson, practice, progress, error/unavailable states and describe the evidence needed. Do not omit criteria from the matrix.
2. Run applicable remaining checks with existing tooling only. Do not install axe/Lighthouse/pa11y, browser binaries, screen readers, dependencies or other packages. Use existing browser/CDP/manual keyboard/DOM methods where present. If a screen-reader/manual external check cannot be performed, keep it Not run and specify the precise Founder-side check needed.
3. Resolve the chained reflow discrepancy: reproduce the home route at 200% text in the same harness/state, capture viewport/client/scroll widths and element-level geometry, compare repeated isolated and chained runs, and fix only if a real defect is established. Do not suppress or average away a divergent measurement.
4. Re-measure remaining gradient/image-backed text contrast and any non-text boundary cases from rendered pixels/composited backgrounds. Record route, state, dimensions, colors/method, ratio, threshold and result. Do not infer the result from the foreground CSS token alone.
5. Confirm production safety for the development-only shell and verify no dev-shell markers or bypass configuration enter the production build. Preserve the real preview-shell FDE development-review access and keep learner/production entitlement behavior unchanged.
6. Rerun the actual preview journey without a network overlay, 77/77 lesson and 82/82 activity route/addressability checks, affected tests/typechecks/build on the final HEAD. Full root tests blocked by missing DB/Docker are not to be made runnable by provisioning infrastructure in Arena 2; report scoped root test coverage and environment block separately.

## Handoff requirements

Return the complete criterion matrix (Pass/Fail/Not run/N/A with rationale), unresolved checks, reflow reproduction, contrast measurements, exact route/current commit, changed files/commits, test commands/results, and explicit no-DB/no-install/no-publish/no-deploy statement. Do not claim WCAG AA unless all applicable criteria are supported by suitable evidence. Do not mark Phase 3 or tasks Verified/Accepted; Arena 1 reconciles the result in the sole status ledger.
