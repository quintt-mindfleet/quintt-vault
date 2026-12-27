---
title: "Academy Tech PMO — Arena 2 Round 55 E2E defect fixes"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round55-e2e-reconciliation]]"
  - "[[academy-tech-pmo-phase3-round54-remediation-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, round-55, remediation]
---

# Arena 2 — parallel fixes for Round 55 E2E findings

## Common instructions

Use Academy platform base `8fe3202` and the Round 55 E2E artifacts at `docs/evidence/phase3-round55/`. Report says 3 failed assertions plus 3 lower-severity integration observations. These are implementation fixes; keep the work in separate commits/branches by lane to avoid conflicts. No DB, migrations, seeds, installs, publication, deployment, or release. Preserve learner-safe content and route boundaries. Do not update PMO/WCAG status or claim AT/AA/Phase 3 acceptance. Repository toolchain mismatch must be reported; do not bypass or install engines.

## Lane A — T12 progress correctness and error copy

Trace why overall progress counts a completed AG-FQP lesson (1/77) while per-programme cards show AG 0/25 and FDE 0/36. Correct aggregation/presentation so the completed lesson is represented under the correct programme, with numerator/denominator and overall total consistent. Keep unavailable/error distinct from genuine zero; remove or qualify “Illustrative data” in error state so it cannot be mistaken for actual learner data. Add browser/route regression tests for completion across AG-FQP and error copy. Preserve other programme counts and entitlements.

## Lane B — T07 auth/me failure on verification route

Trace `/v1/auth/me` 503 on `#/verify-email`. Present an explicit unavailable/error state with a clear safe retry/recovery action; do not leave a normal verification form with no state or imply verification succeeded. Keep existing `complete`, `name_required`, and `notice_required` behavior. Add an E2E regression for auth/me 503 and relevant unit tests. Do not invent profile or privacy policy.

## Lane C — T15 audio fallback integration and disabled styling

Trace why “Continue without audio” is not reachable in the real lesson route although unit tests pass. Ensure the failure/unmapped state presents a usable text fallback to continue, never marking audio/lesson completion falsely and never disabling normal mapped-audio completion gating. Make disabled audio-gated Continue visually and programmatically disabled (matching actual state); preserve enabled orange styling only when enabled. Add route-level E2E regressions for unmapped/failing audio and disabled styling, plus existing audio tests.

## Lane D — route return context

Trace “Return to learning path” from an AG-FQP lesson. Preserve the originating programme/learning-path context when navigating back; if a stable return target is unavailable, use a contextual safe fallback rather than the generic My Learning hub. Do not alter route guards or entitlement behavior. Add route regression tests for AG-FQP and any shared lesson route variants affected.

## Verification/handoff

Each lane: state exact source/route, changed files, test commands/results, and remaining limits. Run focused checks and the relevant Round 55 journey assertions; do not rerun DB-dependent suites. Then run the existing no-DB full frontend suite once after the lanes are integrated, plus declared-toolchain typechecks if available; avoid duplicating broad runs per lane. Include any scenario-scope limitation from the M04/integrated flow in the final report. No status/acceptance promotion; return commits/evidence to Arena 1.
