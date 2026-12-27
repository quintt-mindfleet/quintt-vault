---
title: "Academy Tech PMO — Round 55 E2E fix reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round55-e2e-reconciliation]]"
  - "[[academy-tech-pmo-arena2-round55-fix-dispatches]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, round-55, remediation]
---

# Round 55 — fix-lane reconciliation

## Evidence attribution

This note records the handoff supplied in chat. Arena 1 has not independently inspected the Academy platform branch or rerun tests. Arena 2 reports the following commits based on `8fe3202`: T12 `e2bc385`, T07 `e99c1e0`, T15 `901bfbd`, and return-context `b80c87b`; integration test results are reported at the integrated branch tip. Full report: `docs/evidence/phase3-round55/round55-fix-report.md`.

Reported focused/integrated results: T12 47 tests; T07 23 tests; T15 five-file/77 test focus; full frontend 87 files/895 tests; typecheck pass; four Round55 Playwright specs pass on fixture preview. Progress also checked on live API development preview; T07 503 recovery checked with Playwright. Toolchain remains Node 22/npm 10 with pnpm unavailable against declared Node 26/pnpm 11.5.2; all results preliminary. No DB/migrations/seeds/install/publication/deployment/release/AT; no matrix or PMO status change.

## Lane reconciliations

- T12 card/overall progress now uses consistent accounting; reported live API preview counts reconcile to 1/77 total and 1/8 AG-FQP. Error state no longer claims illustrative data.
- T07 `/v1/auth/me` 503 now presents an explicit unavailable state and retry; complete/name_required/notice_required behavior remains. No profile/privacy copy invented. Those required UX inputs remain pending approved source content/decision.
- T15 Round55 did not reveal a fallback defect: the first E2E used an AG-FQP lesson with mapped audio, so no fallback could appear. Arena 2 reports the fallback is reachable on FDE-FQP M01 L01 Step 5; the remaining defect was orange styling on disabled Continue, now neutral. Mapped gating remains; text fallback does not mark audio or lesson complete. Forced transport failure remains unit-tested, not E2E-reproduced.
- Lesson return now targets known programme learning path; unknown lesson falls back to programme chooser. Reported AG-FQP/FDE-FQP/ask tests pass.
- Remaining integration gap: M04/integrated practice was not exercised with a scenario selector because those AG-FQP pages do not provide one; scenario checks used FDE practice. Do not claim that scenario path was covered.

These are implementation/evidence updates only. T07/T09/T12/T14/T15/T16 remain unaccepted pending consolidated end-to-end evidence and declared-toolchain validation. Phase 3 remains in progress. Matrix remains 41 Pass / 14 N/A / 0 Not run for reviewed content scope; no AT/AA/Phase 3 acceptance claim.

## Next gate

Arena 1 directs a consolidated **API-backed**, no-database browser rerun on the combined fix tip, with explicit mapping for lesson/programme/scenario routes and all four Round55 findings. Use fixture mode only for flows that cannot be reached through the repository API, and label those separately. See [[academy-tech-pmo-arena2-round56-api-preview-regression-dispatch]].