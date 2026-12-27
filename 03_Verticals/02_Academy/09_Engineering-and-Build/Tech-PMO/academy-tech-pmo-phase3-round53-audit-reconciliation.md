---
title: "Academy Tech PMO — Phase 3 Round 53 parallel audit reconciliation"
type: vertical-kb
status: active
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-parallel-phase3-audit-dispatches]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, round-53, audit]
---

# Round 53 — Phase 3 parallel audit reconciliation

## Evidence attribution and scope

This note records the report supplied in chat. Arena 1 has not independently inspected Academy platform HEAD `b822f78` or rerun the checks. Arena 2 reports read-only audits of T14, T15, T16, and T07/T09/T12 on `arena/47675e82-quint-academy-platform`. It reports Node 22.22.3/npm 10.9.8 although the repo declares Node 26.14.0/pnpm 11.5.2; no install, DB, browser, or AT was used. Focused DB-free runs totaled 741 passed and 2 failed. Thus all results are preliminary evidence, not task acceptance.

## Highest-priority actionable findings

1. **T16 — test is red:** `tests/integration/t16-scenario-selection.test.ts` pins stale manifest hash `3695fd3e387006de0f3064a52aa8c447`; committed manifest and canonical loader/test use `6f1b84d5387ad635bde12afd8a5e6e23`. Two DB-free tests fail before scenario selection. Arena 2 attributes it to branch base `a8c2641`. Fix test pin/derivation and rerun; no content/manifest change.
2. **T15 — learner can be stranded:** missing/unmapped section audio blocks Continue; no non-audio alternative. Repository API lessons hard-code `audioAvailable: false`; repository content cannot resolve approved prepared audio. Step-level progress is not saved; every mount resets to step 1 and only completion is recorded. Provide a non-audio path and determine a privacy-safe, DB-independent step-resume approach within current content-review scope; do not claim cross-device durability.
3. **T07/T09 — onboarding result is a no-op:** VerificationScreen calls onboarding but renders same result for complete and incomplete; no profile/decision step is present. IntroWalk is a fixed overlay without dialog/focus semantics and leaves background controls focusable. Do not invent a profile policy; address only behavior supported by current API/contracts and preserve unresolved product decisions as explicit blockers.
4. **T12 — error state contradiction:** when progress read fails, UI also reports “0 programmes in progress”. Correct the presentation and regression test.
5. **T14 — runtime safety and deployment boundary:** runtime learner-safe blocklist is narrower than contract tests; align defense-in-depth. Content service is intentionally development-only/unauthenticated and lacks normal production lesson fallback. The production-service concern is not authorized for Phase 3 or this no-DB repository-backed scope; log it as a later phase/infrastructure dependency, not a blocker for the current preview build.

Other reported gaps (browser-local practice/scenario state, no in-place scenario reselection, responsive/reduced-motion evidence only static/jsdom) remain lower priority or require an explicit later scope decision. Database-backed T07/T15 tests were not run. The 2 failing T16 checks and runtime mismatch must remain visible.

## Phase status and work dispatch

Phase 3 remains **in progress**, not near acceptance: current ledger lists T07/T09/T12/T14/T15/T16 as implemented but unverified; Round 53 found a red T16 test and functional gaps. Phase exit still requires end-to-end synthetic journey and accessibility evidence. Arena 1 authorizes a parallel implementation sprint with five non-overlapping lanes in [[academy-tech-pmo-arena2-phase3-remediation-sprint-dispatch]]. No database, migrations, seeds, production content service, publication, deployment, or release is authorized.

No WCAG matrix change follows; it remains 41 Pass / 14 N/A / 0 Not run for the reviewed learner-safe content scope, with no overall WCAG 2.2 AA claim. AT review remains blocked and separate. No Phase 3 acceptance is made.
