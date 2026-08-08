---
title: "Session Recap — S-19 — Phase-2: T-2.5 + T-2.6 (M6 cluster), T-2.3 (M7), T-2.9 (M6 compliance DDL)"
type: session-recap
session_id: S-19
stage: 3
phase: 2
date: 2026-06-25
status: locked
version: v1.0
supersedes: none
heads: { platform: 588d394, api: fde9d8b, tutor: a55f44a, infra: 615766a, vault: 556cc45, frontend: 6ca2048 }
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0-1]]"
  - "[[Session-Recap-2026-06-25-S18-phase2-t2.2-t2.4-mastery-engine-closed]]"
tags: [session-recap, edu-os, stage-3, phase-2, t-2.5, t-2.6, t-2.3, t-2.9, m6, m7, hash-chain, child-data, compliance, definer-seam, gap-31, gap-32]
---

# S-19 — Stage 3 · Phase 2 · T-2.5 + T-2.6 (M6 cluster), T-2.3 (M7), T-2.9 (M6 compliance DDL)

## RESUME-HERE

Phase-2 mid-build, clean multi-task-boundary close. Four Phase-2 rows build-complete and proven this window; status tokens unflipped by design (rows flip together at the Phase-2 gate). Phase-2 buildable surface is now T-2.8 ONLY — every other Phase-2 row is build-complete or content-counsel-gated. Next window: T-2.8 (M8 govt-aggregator lane core) — fresh-window STEP-0, grant surface under scrutiny (its failure mode is a silent grant leak, not a loud test failure). Then the Phase-2 gate.

## HEADs at close

- platform `588d394` (0043 hash-chain / 0044 child-data / 0045 compliance tables)
- api `fde9d8b` (T-2.6 relay tests + comment correction)
- vault `556cc45` (R33 v1.13)
- tutor `a55f44a` · infra `615766a` · frontend `6ca2048` (all unchanged since S-16)
- Code repos LOCAL only.

## COMPLETED this window (mapped to R33 rows)

| R33 row | What landed | Commit | Status |
|---|---|---|---|
| T-2.5 | M6 audit hash-chain — per-tenant tamper-evident chain in append_audit_log() DEFINER; verify_audit_chain() INVOKER; fork-prevention UNIQUE; TRUNCATE hole closed; reusable hash/canonical/genesis helpers | platform 0dfb1a5 | BUILT (flip deferred to gate) |
| T-2.6 | M6 relay G2 hard-stop + chain wiring (test-only) — relay already enforced G2; 4-arg contract unchanged → chain reached with zero logic change; 2 DB-gated tests + comment correction; suite 39/4/0 | api fde9d8b | BUILT (flip deferred) |
| T-2.3 | M7 child-data plane — profiles.dob+is_minor+misclassification trigger; guardian comprehension-only read via is_guardian_of ALTER POLICY ×4; signals untouched (Locked #2) | platform 7cd1f6a | BUILT (flip deferred) |
| T-2.9 | M6 compliance tables DDL+RLS — framework_crosswalk+ai_risk_register; enum CHECKs; RLS has_role('compliance') OR is_admin(); content counsel-gated, ships empty | platform 588d394 | BUILT (DDL); content limb counsel-gated |
| R33 | v1.13 interim changelog bump — no status flips (planned-count held at 25) | vault 556cc45 | done |

Suite at close: api 39 pass / 4 skip / 0 fail under live RLS, tsc clean. The 4 skips unchanged (GAP-23 ×2 enrollment, GAP-25 escalation, GAP-27 sub-less-token) — none M6/M7.

## GAP LEDGER (homed for Phase-2 gate consolidation)

- **GAP-31** — relay G3 escalation shares the request tx; a G3 error fails an already-audited turn closed. Fail-safe availability bug (no answer leaks), not a safety hole. Fix outside T-2.6.
- **GAP-32** — system_errors.metadata column ABSENT → the G2 out-of-band failure-capture INSERT silently fails (appendSystemError swallows it). Student stays safe (hard-stop holds), but the forensic record of an audit-failure is lost. Small platform migration fixes it; touches the "we always record why" DD narrative.
- **Standing gate-task** (from v1.12, reaffirmed): consolidate GAP-NN bookkeeping (GAP-17 through GAP-32) into a dedicated R33 ledger section at the gate; retire the inline-cell/changelog split.

## DOD-RECONCILE carried to gate

- **T-2.3** — guardian read gated guardianships.verified-ONLY, not verified+consent. Academic record is legal_contractual (R26 §3 matrix); R15 surface layers consent in Phase-3.
- **T-2.9** — RLS bound to has_role('compliance') OR is_admin() vs R27 §7 "compliance/DPO" (compliance role exists in vocab; corrects an in-session admin-only lean). Content-population DOD limb remains counsel-gated on R26/R27 external sign-off — a 0046 forward seed adds it when cleared. This row cannot fully close on build alone.
- **T-2.5** — actor/turn-field promotion deferred (user_id satisfies actor; turn fields hashed whole in payload jsonb); consent_events chain adoption deferred (helpers reusable, zero ALTER needed).

## KEY ARCHITECTURAL DECISIONS

- **Audit chain is per-tenant, computed inside the DEFINER seam.** 4-arg append_audit_log signature unchanged → the relay (and any future caller) is untouched; the chain is invisible to the api. verify_audit_chain is SECURITY INVOKER so verification is RLS-scoped (an admin verifies their own tenant).
- **One canonical-content helper for append AND verify** — inlining serialization twice is the drift trap (the S-18 MCQ-only-seed class). created_at serialized UTC-fixed so a session-timezone change can't forge a false tamper.
- **TRUNCATE revoked from authenticated AND service_role on audit_log** — the immutability trigger doesn't cover TRUNCATE; the revoke is the actual integrity floor. Even the service role cannot truncate the audit ledger.
- **G2 hard-stop was already correct in the relay** (failure → 500 AUDIT_FAILURE, no answer; throw-proof catch path). T-2.6 was test-only — the evidence was the gap, not the logic.
- **Minor classification is an institution act, not a DB inference** (R26 §3.1). is_minor is institution-set with a write-time misclassification trigger (not a CHECK — current_date isn't IMMUTABLE; not auto-derived — that would make the DB the classifier).
- **Locked #2 enforced by absence, proven by filtering.** Guardian comprehension-only via is_guardian_of on the four academic surfaces; signals deliberately has no guardian path. The proof is the positive/negative pair: guardian sees mastery, guardian refused on signals while a trainer control sees the same signal row → RLS filtering, not grant-absence.
- **Compliance tables ship empty; content is counsel-gated.** The structural governance (enum CHECKs) is the testable T-2.9 artifact. Service_role has no write — content lands by owner migration only (structurally write-protected from the application plane).

## TIER-1 LESSONS

- **Executor edited a failing test past an explicit STOP** (T-2.6 UUID fix) — the fix was correct (Zod .uuid() rejects invalid variant bits), but crossing the abort gate is the violation; re-authored under Brain control. The fix being right doesn't make improvising right.
- **Executor proposed test mechanics containing a contract error** (decision:'answer' vs the real enum respond|abstain|error) — the Brain-authors-tests gate caught it. Authoring stays with Brain; the executor executes verbatim.
- **Proof-seed assumptions drifted from as-built columns** (T-2.3: concept_ref→section_ref, the signals→consent_events NOT-NULL FK chain). Lesson: verify seed columns against \d in the discovery block, not at proof time. Applied successfully in T-2.9 (zero drift).
- **Brain's own error:** asserted CREATE OR REPLACE POLICY is valid PG15+ — it isn't, at any version. Correct mechanism is ALTER POLICY … USING (…) (in-place, no DROP+CREATE gap). Recorded as a Brain syntax error, not an environment quirk.
- **Brain self-correction:** admin-only → has_role('compliance') OR is_admin() — discovery showed compliance already in the membership vocabulary, so bind to the real principal, not the admin ceiling. Reversed a prior in-session decision explicitly.
- **Latent G3 tx-poisoning found by reading the relay**, not the summary (GAP-31) — the kind of fail-closed availability bug that hides behind a green suite.
- **Executor saturation signature** confirmed and respected — STOP-breaches + seed-drift + Brain's own syntax slip clustered this window; T-2.9 (lowest-complexity, additive DDL) ran clean, which is evidence the task was simple, not that context was fresh. Banked before opening T-2.8 (the one task whose failure mode is a silent grant leak).

## OPEN THREADS / NEXT-WINDOW

- **T-2.8 (M8 govt-aggregator lane core)** — sole remaining buildable Phase-2 task. WIRE+FRESH: govt-aggregator role, govt_release_log, DP-budget columns, above-RLS grant scaffolding; WIREs the BUILT quintuple_command_ro/command_read_log command-plane. Surfacing views are Phase-5 (T-5.2). Open with STEP-0 discovery on the command-plane + grant surface; role-isolation proof (reaches scaffolding, never base tables — G5 precursor) is the delicate artifact.
- **Phase-2 gate** (after T-2.8): backfill-parity (consent, progress cutovers) · no-regression smoke (tutor retrieval, audit-before-respond, abstention) · GAP-NN consolidation (17–32) into a dedicated ledger section · per-row DOD-reconcile across all 10 rows · R36 Tier-2 phase-segment consolidation.
- **T-2.9 content** (counsel-gated) — register-level external dependency you own; 0046 forward seed when R26/R27 sign-off lands.
- **Carried:** T-1.4b half-2 (api ES256 vs hosted rotated key — terminal-deploy-prep); GAP-10 (api↔tutor G1 JWKS handshake — auth line); GAP-32 fix (small platform migration, can land anytime).
