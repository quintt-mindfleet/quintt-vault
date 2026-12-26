---
title: "Academy Tech PMO — Arena 2 Phase 3 preview-access and WCAG fix dispatch"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-phase3-end-to-end-accessibility-dispatch]]"
  - "[[academy-tech-pmo-phase3-journey-wcag-follow-up]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, preview-access, wcag, dispatch]
---

# Arena 2 Phase 3 preview-access and WCAG fix dispatch

## Objective

Continue Phase 3 after the Founder-reviewed content preview and Arena 2's synthetic journey report. Close two confirmed gaps before Phase 3 acceptance:

1. Make FDE and the repository-backed lesson/activity path reachable in the **actual shipped development preview shell**, without a test-only network overlay.
2. Fix the reported WCAG 2.2 AA failures and provide evidence for all applicable checks.

The user requirement is Founder/development review of all lessons in Phase 3 without a database. This is a development-only review capability, not a change to learner enrollment, eligibility, payment, production auth, publication, or release policy.

## Starting evidence

Arena 2 reports HEAD `78a23612405c29676f20814df51cc6a5860f4d73`, with a 68/68 synthetic journey pass using a test-only network overlay. Its report explicitly says the shipped preview still marks FDE `Locked`, so the overlay result is not shipped-preview evidence. It also reports WCAG failures in 1.3.1, 1.4.3, 1.4.10, 2.4.1, 2.4.2, 2.4.4, 2.4.6, and 4.1.2, with many criteria not tested.

Read [[academy-tech-pmo-phase3-journey-wcag-follow-up]] and confirm the actual platform branch/HEAD before work. The supplied starting HEAD may have advanced.

## A. Fix the real development-preview access path

- Trace the actual preview login/session, `/v1/auth/me`, home/programme response and access-state mapping that produces FDE `Locked`.
- Implement the narrowest development-only route or capability so the Founder can open all learner-safe FDE/AG/FQP lessons and practices in preview using repository-backed content, with no test-only response interception/overlay.
- Keep preview authentication explicitly development-only. Do not make the session a real learner identity, grant actual enrolment/entitlement, change payment/eligibility rules, or affect production behavior.
- Ensure production configuration cannot enable the development-review bypass. Add tests for both: development-preview route can inspect the content; production/learner enforcement remains unchanged.
- Keep the repository content API separate from the preview shell's auth/home service. Do not introduce a DB connection or copy/mutate database state.
- Rerun the representative full journey through the actual shipped preview origin with no network overlay. Include FDE discovery, learning path, open lesson, next lesson, progress/resume, practice selection/notes, and recovery. Report exactly which route/service supplies each response.

## B. Fix the confirmed WCAG issues

Address each reported failure with narrow code changes and regression coverage:

- 1.3.1: remove nested `<main>` landmarks and repair heading hierarchy.
- 1.4.3: fix text contrast for sign-in button, path actions, “Choose a scenario,” module hint, and any gradient-backed text; measure and record ratios.
- 1.4.10: remove 320 CSS-pixel horizontal overflow in FDE practice, including “Return to learning path”.
- 2.4.1: provide a working skip link/keyboard bypass.
- 2.4.2: set meaningful document titles for sign-in, discovery, path, lesson, practice and error states.
- 2.4.4 / 4.1.2: add an accessible name to the unavailable-lesson icon link.
- 2.4.6: establish a coherent heading hierarchy and add a heading to the learning-path error state.

Add automated/regression tests where the current stack supports them. Re-run existing keyboard/focus/label/status tests. Do not claim that fixing these findings alone proves full WCAG 2.2 AA.

## C. Evidence and handoff

- Run the actual preview-shell journey without a network overlay; report assertions and actual browser/runtime evidence. If the tooling cannot do this, state the exact limitation and leave it blocked.
- Repeat 77/77 lesson and 82/82 activity addressability checks as a separate coverage layer; do not conflate route count with journey acceptance.
- Produce an accessibility table for every applicable WCAG 2.2 AA criterion: pass/fail/not run, method, evidence, and remaining limitations. No dependency/browser installation is authorized by this dispatch; use existing tools only. If screen-reader or other manual checks are unavailable, keep them explicitly open.
- Run the existing typecheck, tests and build using the repository's current toolchain. Report exact commands/results and changed files/commits.
- Do not alter content dispositions or claim assessment/audio completion. Audio assets remain absent; assessment content remains in its separate scope.

## Hard boundaries

No DB/Supabase connection, tunnel, migration, seed, publication, deployment, or real learner data. No changes to production enrollment/entitlement/payment policy. Do not use a test-only network overlay as proof of the shipped preview. No PMO task/phase acceptance: return the evidence to Arena 1 for status-ledger reconciliation. Phase 3 stays in progress until the controlling done-when and required accessibility evidence are met.
