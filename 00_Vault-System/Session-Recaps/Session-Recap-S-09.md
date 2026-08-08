---
type: session-recap
status: draft
version: v1.0
session_id: S-09
stage: 3 (Development)
phase: Phase-0 — T-0.6 step-4 (RAGAS gate + tutor health fix) + step-5a (hosted RLS isolation GREEN) + step-5b (live health sweep)
date: 2026-06-24
heads: { platform: 801110b, api: 89d6d49, tutor: efcda76, infra: bae6b85, frontend: 6ca2048 }
---

# S-09 — Phase-0 / T-0.6 step-4 + 5a + 5b + Phase-0 reconciliation (gate NOT closed)

## RESUME-HERE
- **State:** Phase-0 ~80%. T-0.6 spine COMPLETE (orchestrator + health + RLS-causal hosted + RAGAS gate armed). Gate NOT flipped — 4 sub-requirements across T-0.2/0.3/0.4/0.5 reconciled as genuinely outstanding against full row definitions. Plan mode close.
- **HEADs:** tutor `efcda76` (PUSHED) · platform `801110b` · api `89d6d49` · infra `bae6b85` · frontend `6ca2048`. Code repos LOCAL only.
- **Live services at close:** litellm :4000 (Up, healthy) · tutor :3001 (UP, detached via nohup) · api :3000 DOWN (Phase-1, honest) · platform n/a.
- **NEXT WINDOW — Phase-0 CLOSEOUT RECONCILIATION:** founder-agreed per-item BUILD-vs-DESCOPE ruling for the 4 outstanding items. Then gate flips clean against met-or-consciously-rescoped definitions.

## DONE
- T-0.6 step-4 — tutor health fix (healthCheck proxy /health -> /health/liveliness) + sovereign service name | tutor `d979644`
- T-0.6 step-4 — provider test realigned | tutor `31ad98b`
- T-0.6 step-4 — RAGAS faithfulness gate FRESH (armed-pending; skipIf, scorer+harness THROW notImplemented, mock-chunk tripwire) | tutor `efcda76`
- T-0.6 step-5a — hosted RLS-causal isolation GREEN (rls.test.ts on Mumbai, 7/0/3) | run, no commit
- T-0.6 step-5b — live health sweep (orch/health.sh: litellm UP/0, tutor UP/0, api UNREACHABLE/2, platform n/a/0) | run, no commit

## CARRY
- Phase-0 closeout reconciliation: 4 items vs full DOD — T-0.2 dev+staging split, T-0.3 FRESH multi-provider factory + swap-test, T-0.4 secrets-manager wiring, T-0.5 CI contract-test armed.
- ECC-vs-HS256 auth divergence (isolation logic proven under legacy HS256 verifier; ECC current when legacy revoked) -> T-1.4.
- Dead MOCK_RETRIEVAL switch; api-as-owner; health.sh pending-vs-broken classification; academy naming residue.

## BUGS CLEARED (R36 Tier-1)
1. Tutor health DOWN: healthCheck() probed proxy /health (auth-gated) -> false DOWN. Fix: /health/liveliness (unauth).
2. Missed-grep regression: changed call-path string, missed .test.ts literal -> test red. Caught pre-commit.
3. Hosted PGRST301: hosted ECC current + HS256 legacy rotated. 5a green via legacy verifier.
4. Stale running tutor: committed != running. Restart fixed.
5. Foreground fragility: nohup for probe-survivable services.

## KEY DECISIONS
- 5c destructive from-zero -> T-1.0 (disposable Supabase branch, not shared project). Founder-approved scope.
- 5a is non-destructive by construction (D1 zero migrate-coupling + additive fixtures + teardown).
- 5b gate reading: tutor-chain-green = IS the gate; api-DOWN = honest. No theater.
- Phase-0 gate NOT flipped — closeout reconciliation next window. Conscious, not drift.

## R33 / R36
- R33: v1.7 progress-log this window. NO status flips.
- R36: v0.5 — Tier-1: S-07/S-08/S-09 Phase-0 segment build-out + ECC/HS256 headline. Tier-2 12 lessons. Full promotion deferred to gate.
