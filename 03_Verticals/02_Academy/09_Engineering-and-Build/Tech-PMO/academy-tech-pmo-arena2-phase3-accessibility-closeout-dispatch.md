---
title: "Academy Tech PMO — Arena 2 Phase 3 accessibility close-out dispatch"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round41-evidence-reconciliation]]"
  - "[[academy-tech-pmo-arena2-phase3-preview-access-wcag-fix-dispatch]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, accessibility, wcag, closeout]
---

# Arena 2 Phase 3 accessibility close-out dispatch

## Objective

Continue the active Phase 3 accessibility work after Round 41. Reconcile the affected Academy screens against WCAG 2.2 AA, complete applicable checks that remain Not run, fix confirmed defects, and return evidence. This is not a Phase 3 acceptance. Use only existing repo dependencies/tools; no new installs, database, seed, publication, or deployment.

The shipped development-review preview is intended for Founder inspection and uses repository-backed content. Do not change learner enrollment, entitlement, payment, or production release policy as part of accessibility remediation.

## Starting evidence

Read `[[academy-tech-pmo-phase3-round41-evidence-reconciliation]]` and the raw report/evidence in the platform repository:

- `docs/academy-phase3-preview-access-and-wcag-evidence.md`
- `docs/evidence/phase3-round41/`

Confirm current platform repo/branch/HEAD and worktree before proceeding. Round 41 reports fixes for known defects and a 17/17 scoped check pass, but explicitly does not claim AA. Re-run relevant checks on the current tree; do not inherit a pass from a superseded commit.

## Required work

### 1. Criterion inventory and applicability

Build a criterion-by-criterion WCAG 2.2 AA matrix for every in-scope screen/state: preview sign-in, home/discovery, learning path, lesson, practice, progress/resume, unavailable/error/empty states, and development-review messaging. Include all applicable A and AA criteria, including 2.2 additions. For every criterion record Pass / Fail / Not run / Not applicable, method, route/state, evidence location, and rationale. A criterion may be marked Not applicable only with a concise screen-specific reason.

At minimum explicitly reconcile Round 41's unrun list: 1.4.4, 1.4.11, 1.4.12, 1.4.13, 2.1.4, 2.2.1, 2.2.2, 2.3.1, 2.4.11, 2.5.1, 2.5.2, 2.5.4, 2.5.7, 3.1.2, 3.2.6, and applicable 3.3 criteria (3.3.1, 3.3.3, 3.3.4, 3.3.7, 3.3.8). Also reconcile any other in-scope criteria listed Not run by Round 41.

### 2. Rendered contrast and reflow

- Measure every text contrast case with actual rendered foreground/background values, including gradients, images, translucent surfaces, disabled states (where applicable), hover/focus/active states, and overlays. Record route, UI state, pixel/measurement method, color values, ratio, threshold, and result. Do not infer contrast from a single CSS color when the background is composited/gradient-backed.
- Test text resizing to 200% and reflow at 320 CSS px; include zoom/reflow interactions on lesson, practice, navigation, notices and dialogs.
- Verify focus visibility and that focused components are not obscured by sticky headers, bottom bars, banners, or overlays.

### 3. Input, timing, errors, and assistive semantics

- Exercise keyboard-only use of every interactive control, including scenario selection, lesson navigation, progress actions, text areas, and the development preview control. Check no keyboard trap and all non-pointer alternatives.
- Check status/error announcements and recovery with actual assistive semantics; validate heading/landmark/name/value relationships.
- Evaluate timing/pacing, any auto-advance, audio-unavailable behavior and skip controls for applicable timing/pause requirements. Do not treat an admin skip as a learner success path.
- Check form labels/instructions, error identification and suggestions, redundant entry, accessible authentication, and any applicable data-entry rules. Where a criterion is not applicable to a screen, document why.

### 4. Tooling limits and manual evidence

Use existing tools only. Do not install axe/pa11y/Lighthouse, screen readers, browser binaries, or packages. If accessibility tools are available in the environment, use them and identify exact versions. Otherwise combine source/DOM inspection, browser/CDP automation already available, manual keyboard/zoom checks, and documented human review; clearly state what cannot be evidenced. No automated scanner by itself establishes WCAG conformance.

### 5. Fix and re-test

Fix confirmed failures with narrow accessible changes. Add tests for regressions where the existing stack supports them. Re-run affected frontend tests, typecheck, build, preview-origin route checks, and accessibility checks on the final commit. Preserve the production refusal boundary of `tooling/preview/dev-preview-shell.mjs`; verify its flag/production guard and that the shell cannot be bundled/enabled in production.

## Acceptance evidence

Return to Arena 1:

1. current platform repo/branch/HEAD/worktree;
2. full criterion matrix with Pass/Fail/Not run/N/A plus evidence for every in-scope screen/state;
3. detailed contrast and reflow measurements, including gradient/image-backed cases;
4. manual keyboard/focus/error/timing checks and any assistive-tool limitations;
5. confirmed fixes, changed paths/commits, tests and exact commands/results;
6. explicit residuals and a clear statement whether AA is met or remains unproven;
7. confirmation of no DB, Supabase, migrations, seeds, publication, deployment, or dependency installation.

Do not mark Phase 3 or individual tasks Verified/Accepted. Arena 1 reconciles the evidence into the sole status ledger. Phase 3 remains in progress until the phase done-when and AA evidence are met.
