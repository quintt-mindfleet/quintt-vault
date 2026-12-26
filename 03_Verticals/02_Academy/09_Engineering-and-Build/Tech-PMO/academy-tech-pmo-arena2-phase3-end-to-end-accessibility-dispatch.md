---
title: "Academy Tech PMO — Arena 2 Phase 3 end-to-end journey and accessibility dispatch"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
  - "[[academy-tech-pmo-phase3-repository-content-review-result]]"
  - "[[academy-tech-pmo-arena2-phase3-repository-content-review-dispatch]]"
tags: [academy, tech-pmo, phase-3, end-to-end, accessibility, dispatch]
---

# Arena 2 Phase 3 end-to-end journey and accessibility dispatch

## Objective

Continue the active Phase 3 Learner Experience work after the Founder-reviewed repository-backed content preview. Complete the remaining Phase 3 evidence: a full synthetic learner journey through the repository-backed API/frontend and WCAG 2.2 AA accessibility review. No database is involved; Academy repository content is the development data source by design.

The Founder has confirmed the content preview looked fine. That is recorded in the Restart Status and Log as **visual/content-preview review only**, not Phase 3 acceptance. Do not repeat or reopen the reviewed content presentation unless this work finds a concrete regression.

## Controlling records and scope

Follow the current Restart Phase Plan Phase 3 and the single Restart Status and Log. Relevant Phase 3 tasks: T07, T09, T12, T14, T15 and T16. Phase 3 done-when requires an end-to-end learner journey on synthetic accounts and recorded WCAG 2.2 AA checks.

Include the journey across:

1. development-only synthetic sign-in/session and onboarding/account context (no real email/SMS or learner identity);
2. learner home and programme discovery/learning path;
3. lesson open, content navigation, progress/resume behavior;
4. formative practice/activity selection, submission/feedback and return to learning;
5. refresh/direct-route/recovery behavior and truthful empty/error states.

Use the repository-backed content API introduced/verified in Arena 2 commits `e94a02a`, `b2ebb7c`, and `71ae383`. Confirm the current platform repo/branch/HEAD and current Vault branch revision before work.

## Hard constraints

- No database, Supabase, DB tunnel, migrations, seeds, or database-shaped workaround. Do not create or use any DB.
- Use only synthetic/in-memory development session and repository-backed content. Keep the preview/session explicitly development-only.
- Do not change the Founder-reviewed content presentation, enrollment/payment/entitlement policy, production behavior, publication, or release controls unless a concrete Phase 3 defect requires a minimal fix and is documented.
- Do not expose `internal-exclude`, faculty-only, protected, secret, or non-learner content in learner-facing responses.
- Do not use mock audio to claim audio delivery. The current absence of audio is an explicit limitation; verify honest unavailable/unmapped behavior and that lesson progress does not falsely claim audio completion.
- Do not mark a PMO task/phase Accepted. Return evidence to Arena 1 for ledger reconciliation.
- No new dependency installation or browser binary provisioning. Use tools already present. If browser automation is unavailable, report the limitation and provide the strongest available deterministic journey evidence without claiming a real-browser test.

## Work sequence

### 1. Baseline and safety

Record repo, branch, HEAD, worktree, Node/package-manager versions and existing test/browser tooling. Confirm `/v1/content/*` goes to the live repository-backed content API and other auth/home routes remain on the development preview shell. Verify the preview mock is isolated and cannot reach DB/production services.

### 2. Synthetic end-to-end journey

Run the strongest no-DB end-to-end test available using an explicitly synthetic development session and current repo API. Exercise at least one complete AG and one complete FDE route from home/discovery through lesson and practice, progress/resume, and return navigation. Include direct-route refresh and one safe error/recovery path. Then use parameterized or contract coverage to assert all 77 lesson and 82 activity IDs remain addressable. Keep the full 77/82 payload assertions separate from the two representative learner journeys.

Do not assert all screens are verified from just route enumeration. Record action, expected result, actual result, test file/command, and exit code for each journey step.

### 3. WCAG 2.2 AA review

Use an already-installed accessibility scanner/tool if present; do not install. Cover the shared navigation/home, learning path, lesson, practice, error/empty state and preview sign-in. Test keyboard-only navigation, visible focus, heading/landmark structure, accessible names/instructions, contrast evidence, zoom/reflow at narrow viewport, and status/error announcements. Record criterion, method, result, evidence and any exception. Automated scan alone is not WCAG 2.2 AA acceptance. If no browser/accessibility tooling is available, explicitly list the checks that could not be performed and leave them open.

### 4. Defect handling

Fix only confirmed Phase 3 journey/accessibility defects in the Academy repo. Keep each change narrow. Add or update tests, run affected suites/typecheck/build using the existing toolchain, and report exact commits and test results. Preserve the development-only preview boundary and all non-DB constraints.

### 5. Handoff

Return:

- repo identity/HEAD and worktree status;
- end-to-end journey table with each step and evidence;
- all-77/all-82 stable-ID route coverage result;
- WCAG 2.2 AA checklist with pass/fail/not-run and evidence;
- changed files/commits and exact validation commands/results;
- remaining blockers, including audio/browser limitations;
- explicit confirmation that no DB, migrations, seeds, publication or deployment occurred.

## Completion boundary

Arena 2 may report the implementation/evidence complete for Arena 1 review. Only Arena 1 may update the PMO ledger, and only after evidence is reconciled. Phase 3 remains in progress until the plan's full done-when evidence and required Founder acceptance are recorded.
