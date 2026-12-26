---
title: "Academy Tech PMO — Phase 3 journey and WCAG follow-up evidence"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-phase3-end-to-end-accessibility-dispatch]]"
  - "[[academy-tech-pmo-phase3-repository-content-review-result]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, journey, accessibility, evidence]
---

# Phase 3 journey and accessibility evidence — Arena 1 reconciliation

## 1. Evidence identity and disposition

This record reconciles Arena 2's report **“Phase 3 evidence returned — not accepted, not AA-complete.”** Arena 1 has not independently checked out the platform repo, rerun the tests/harnesses, or inspected browser output. Reported platform HEAD is `78a23612405c29676f20814df51cc6a5860f4d73`; the worktree is reported clean except the pre-existing `google_drive/` mirror. Arena 2 reports the evidence report at `docs/academy-phase3-synthetic-journey-and-wcag-evidence.md` and commit `78a2361` pushed to `arena/47675e82-quint-academy-platform`.

**Disposition:** Phase 3 remains in progress and not accepted. The 68-assertion journey is a synthetic-harness pass, not shipped-preview FDE access evidence. WCAG 2.2 AA is explicitly not met. No task or phase is marked Verified/Accepted by this note.

## 2. Reported positive evidence

Arena 2 reports the following:

- 68/68 assertions passed in a Playwright journey harness with a test-only network overlay.
- All 77 unique lesson IDs return 200; all 82 activity nodes are addressable across AG 20, FDE 41, AG-FQP 13, FDE-FQP 8; all 75 unique practice payloads return 200; all 12 scenarios return 200.
- Repository content remained the real source for lesson, activity, scenario and overview responses; content API responses lacked the `x-preview-mock` header.
- Typecheck, 844 frontend tests, build, root typecheck, 66 API-contract/content-seed tests, journey harness, coverage harness and accessibility harness are reported passing/executed as listed in Arena 2's report.
- Audio-unavailable and unknown-content states are reported truthful; progress and practice local notes behavior were exercised in the harness.
- No DB, Supabase, migration, seed, publication, deployment, real learner identity, or product entitlement change was reported.

These results are useful but not accepted by Arena 1 until reconciled against the current repository and the shipped preview behavior.

## 3. Critical limitation: synthetic overlay is not the shipped preview

The shipped preview still reports FDE blocked and shows learning-path rows as `Locked`. The Playwright harness used a test-only network overlay returning `access: "development"` and synthetic progress. Although content payloads came from the repository API, this overlay bypassed the actual preview shell's FDE access state. Therefore:

- it proves repository content/API and journey components can work under a synthetic development-access response;
- it does **not** prove that the deployed preview shell gives the Founder a usable FDE development-review route;
- it must not be used to claim learner entitlement, production access, or a shipped-preview pass.

The next development task is to make the intended Founder/development-review path work through the actual preview shell, while keeping production learner entitlements unchanged. Do not ask the Founder to resolve learner enrollment policy to unblock this development-only path.

## 4. Accessibility findings — outstanding

Arena 2 explicitly reports WCAG 2.2 AA **not met** and identifies these confirmed failures:

- 1.3.1: nested `<main>` landmarks on sign-in; path heading-level skips.
- 1.4.3: contrast ratios below 4.5:1 for reported normal-text buttons/hints and below the applicable threshold on “Choose a scenario”. Gradient-backed text not certified.
- 1.4.10: FDE practice horizontal overflow at 320 CSS px (scroll width 376 vs viewport 320).
- 2.4.2: constant document title across sign-in/discovery/path/lesson/practice.
- 2.4.4 / 4.1.2: icon-only unavailable-lesson link has no accessible name.
- 2.4.6: heading hierarchy gaps; learning-path error has no heading.
- 2.4.1: main landmark exists, but no skip link.

Scoped passes are reported for image alt attributes, keyboard reachability/no traps, focus order/visibility, label-in-name, target size (with inline-link exception), `lang=en`, labels/instructions, and status/alert announcements.

No axe/pa11y/Lighthouse, screen-reader session, user-event test or other listed checks were performed. The 68 journey assertions and passing build/tests are not WCAG AA evidence for criteria not tested. Contrast on gradients and all unrun criteria remain open. Do not claim accessibility acceptance until each applicable criterion has evidence and unresolved findings are fixed or formally dispositioned.

## 5. Phase 3 behavior limitations

- Practice currently consists of local notes plus authored self-check; there is no submission, scoring or feedback endpoint. Treat this as the current content model, not a server-side assessment journey.
- Real audio files are absent. The harness reports audio-unavailable honestly; the development-only skip control cannot be counted as audio delivery or audio completion.
- The error page lacking an `h1` is an explicit defect and overlaps the heading/accessibility findings.
- Intentional aborted request and unknown-ID 404s are reported; no unexpected console/network errors were reported.

These are separate from the content-addressability count. No production or learner-release inference follows.

## 6. Next action

Arena 2 should continue Phase 3 in the platform repo with two narrowly scoped objectives:

1. **Actual preview-shell development access:** implement/configure the existing development-only preview flow so the Founder can reach FDE lesson/activity content in the shipped preview without a test-only network overlay. Keep the repository content API as the source. Do not alter production learner enrollment/entitlement, real auth, or deployment behavior. Add tests proving the dev-only path works and production/learner policy remains unchanged.
2. **Fix confirmed WCAG defects:** correct landmarks, heading hierarchy/error heading, accessible name, page titles, contrast, 320px overflow and skip navigation. Add regression tests and run all available checks without installing dependencies. Record each remaining AA criterion as pass/fail/not run; do not claim AA completeness while substantial checks remain unrun.

After fixes, rerun the real preview-shell journey without an access overlay, then repeat route/API coverage and the accessibility checklist. If screen-reader/browser tooling is unavailable, report that limitation and leave those criteria open. No DB or Mac operation is needed for these tasks.

## 7. Status and non-actions

Phase 3 remains **In progress**. Founder visual review of the content preview remains accepted only for that limited preview scope. The latest journey does not change Phase 3 acceptance status, does not promote T07/T09/T12/T14/T15/T16, and does not satisfy WCAG 2.2 AA.

No DB, Supabase, migration, seed, publication, deployment, or product-policy change occurred in the reported work. Arena 1 has not performed any platform-repository operation. Phase 6 remains void under D-52; deployment remains Mac-only under D-146.
