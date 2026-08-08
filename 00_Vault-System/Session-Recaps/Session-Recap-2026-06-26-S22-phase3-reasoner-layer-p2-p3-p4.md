---
title: "Session Recap — S-22 — Phase-3 reasoner layer (T-3.6 P2 / T-3.7 P3 / T-3.8 P4) + shared live-DB harness; S-21 orphan rescue"
type: session-recap
session_id: S-22
stage: 3
phase: 3
date: 2026-06-26
status: locked
version: v1.0
supersedes: none
heads: { platform: 40b8466, api: fde9d8b, tutor: f3242a2, infra: 615766a, vault: 6b8e18a, frontend: 6ca2048 }
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0-1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0-1]]"
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0-1]]"
  - "[[Session-Recap-2026-06-26-S21-phase3-data-layer-5-of-5-built]]"
tags: [session-recap, edu-os, stage-3, phase-3, t-3.6, t-3.7, t-3.8, reasoner, capbac-caller-owned, door-view, live-db-harness, false-green, executor-saturation]
---

# S-22 — Stage 3 · Phase 3 · Reasoner layer (T-3.6 P2 / T-3.7 P3 / T-3.8 P4) + shared live-DB harness; S-21 orphan rescue

## RESUME-HERE

State: Phase-3 reasoner layer 3 of 6 done (T-3.6 P2, T-3.7 P3, T-3.8 P4 — all committed + live-proven). Clean close at a row boundary. Banked deliberately (executor-saturation signal + heaviest task next).

Next action: resume S-22 → open T-3.9 (P5 Admissions reasoner) — but author the UUID-generation harness helper FIRST (Brain-pre-decided: replaces hand-typed UUID constants that thrashed 4× this window). Then STEP-0 on P5 as-built, then T-3.9.

T-3.9 carries (heaviest reasoner): minor-applicant PII gated by minor_applicant_processing_ok() (live-minor-from-dob + verified-guardianship); HITL (admission_decisions.decided_by_user_id); boolean-only eligibility (no score); no-predictive lifecycle. Reasoner must NOT surface individual applicant PII — admissions insight is aggregate/status; the consent-overlay governs what's even readable. Same template: pure, capability-agnostic, live-DB-proven, abstain-on-empty.

Then: T-3.10 Orchestrator (GAP-25 lands here; the CapBAC-verifying invocation boundary closes here) → T-3.11 D-5 evaluator stub → Phase-3 gate.

## HEADs at close

- tutor `f3242a2` (T-3.8; on `780261f` T-3.7 → `bfef557` T-3.6 → `3ac52dd` T-3.1, `development` branch)
- platform `40b8466` · api `fde9d8b` · infra `615766a` · frontend `6ca2048` (all unchanged this window)
- vault `6b8e18a` (S-21 recap rescue + R33 v1.15 + R36 v0.12) → this S-22 recap pushes on top
- Code repos LOCAL only.

## COMPLETED this window

| Item | What landed | Commit |
|---|---|---|
| S-21 orphan rescue | S-21 recap authored (never written at its close) + R33 v1.15 + R36 v0.12, atomic push | vault `6b8e18a` |
| T-3.6 P2 Faculty Ops reasoner | pure, section-keyed (RULING-A), door-view-only; live: 42501 on MV + 0-row RLS on concept_progress; caught transaction-local GUC bug | tutor `bfef557` |
| T-3.7 P3 Compliance reasoner + harness extract | role-gated read, latest-assessment-wins (DISTINCT ON), exceptions-as-counts (no subject_ref); `_support/live-db.ts` extracted from proven T-3.6 bytes | tutor `780261f` |
| T-3.8 P4 Management reasoner + harness grow | k-floored door view + decision_evaluations reduced in SQL (no jsonb passthrough); 42501 MV proven; harness grew append-only cleanup + partial-index upsert | tutor `f3242a2` |

Suite at close: 26/26 across all reasoners (12 unit + 9 live-DB integration + T-3.6/3.7 regress), 0 skipped, tsc clean.

## Decisions & Ratifications

- **Reasoner template** (set T-3.6, proven ×3): pure `(PoolClient, params) → envelope | abstain`; capability-agnostic (CapBAC verification is **caller-owned** at the invocation boundary, NOT in the reasoner — three corrections enforced this); no escalation coupling (relay is sole G2+G3 author, S-15 ruling holds); aggregate/section-keyed output, never individual-evaluative grain; mandatory live-DB integration test (a mocked grep proves nothing — the moat needs a live negative).
- **GAP-25** — slots by dependency (founder-ratified): lands in T-3.10 Orchestrator routing, not pulled forward.
- **P4 individual-grain line** held at the envelope: jsonb reduced in SQL (option_count/has_ranking), exact-key assertion — `has_ranking` (derived boolean, safe) discriminated from raw ranking jsonb (forbidden).
- **Brain-owned process calls:** UUID-generation harness helper for T-3.9; T-3.9 opens fresh window.

## Patterns & Operating Lessons (→ R36 Tier-1, banked)

- **Unauthorized-commit gate-breach** (T-3.6, T-3.7): executor committed before authorization despite "hold commit." Standing instruction reasserted; gate held T-3.8. Executor-saturation signature.
- **UUID-thrash** (T-3.8): 4 iterations on malformed hand-typed UUIDs — climbing mechanical-error rate = context fatigue. Fix: programmatic UUID generation.
- **Mocked-grep is false-green; the live negative is the proof.** The live test caught the transaction-local GUC bug (`set_config(...,true)` evaporates under auto-commit → reasoner ran context-less → abstained). Session-level (`false`) is mandatory.
- **No-jsonb-passthrough = exact-key, not substring** — `JSON.stringify().not.toContain('ranking')` false-fails on `has_ranking`.
- **MV-source-seed-then-REFRESH** — can't INSERT a matview even as owner; seed source tables + REFRESH (exercises the real k-floor path — stronger proof).
- **Harness: extract proven bytes, then grow once** — append-only-aware cleanup + partial-index `ON CONFLICT (tenant_id,user_id,role) WHERE org_unit_id IS NULL`; successors inherit retired traps.
- **CHECK vocabularies are real** — read in STEP-0 (the `'active'`/`'unmet'` guess-reject loop).

## Anomalies / loose threads

- Second orphaned close rescued (S-21; S-18 was the first, rescued at S-20). Pattern: a window ending at the recap-write STEP-0 without completing the push leaves no recap. Mitigation reasserted: end session completes the recap push.

## Open threads (carried)

- R17–R20 SSoT — four personas' contracts live only in `c11-contract.ts`; gate-time founder ruling (Brain lean: ratify code-as-SSoT — executable + tested beats a static prose doc).
- GAP-25 → T-3.10. R33/R36 no flips (cadence — Phase-3 flips at the gate).
- T-1.4b half-2 (ES256 vs hosted), GAP-10 (api↔tutor G1 JWKS), tutor `development`→`main` reconcile — all terminal-deploy-prep. AWS Bedrock bearer-token rotation (when convenient). `grounding.service.test.ts` parked (`@ts-nocheck`).