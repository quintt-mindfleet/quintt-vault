---
title: "Session Recap — S-46"
type: session-recap
session_id: S-46
stage: 3
phase: 6
date: 2026-07-01
status: draft
version: v1.0
owner: Anand Ganesan (Founder & MD)
commits_this_window: 3 (2 code + 1 vault recap)
heads_at_close:
  platform: 4e33cbe
  api: faf22ce (unchanged — read-only this window)
  tutor: d7839dd (verified; unchanged — read-only)
  frontend: 586ae6e (unchanged)
  infra: 57e10a2 (last-known S-42, unverified)
  vault: 9cf9724 + this recap (both PUSH PENDING)
push_state: >-
  platform f476639 + 4e33cbe — local, push from Codify terminal.
  vault 9cf9724 (SPEC-P001 §5a, carried from S-45) + this S-46 recap —
  PUSH PENDING from Quintuple KB terminal.
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Session-Recap-S-45]]"
tags: [session-recap, s-46, edu-os, stage-3, phase-6, t-6.9, curriculum-access, moat-proof]
---

# Session Recap — S-46 — Stage 3 · Phase 6 · T-6.9 curriculum-access moat: inert→proven-live

## RESUME-HERE
Next arc = **T-6.10 (the moat loop) — STEP-0 first, no guessing at the engine's shape.**
Two halves: (1) **binary-per-concept engine** (api, M5) — retire 95%-module-average/unbounded-retry
→ per-concept binary verdict (group assessment_items by section_ref; concept mastered iff every item
has a correct best-attempt, SPEC-P001 AR-D2), write via record_assessment_outcome() DEFINER seam;
bounded cycles (cap 2 → escalated, AR-D4). (2) **section-scoped re-teach** (tutor, AR-D3) — governed
POST /v1/tutor/turn scoped to the failed concept's section_ref; this now reads THROUGH the curriculum
wall (student-session retrieval — see finding below), so the **2nd-source cross-subject refusal proof
folds in here**, not as a separate detour.
`resume S-46` → STEP-0 on edu-os-api (assessment engine + record_assessment_outcome current shape) +
edu-os-tutor (does /v1/tutor/turn accept section_ref end-to-end). Then author against locked SPEC-P001.

## DONE THIS WINDOW (mapped to R33 — NO status flips; green only at Phase-6 gate)

| R33 row | What landed | Commit | Build-state |
|---|---|---|---|
| T-6.9 | Root cause of inert moat: ingest.ts:113 hardcoded `agent_scope='global'` → all 381 curriculum chunks matched the policy's global OR-branch, so `can_read_source` was NEVER evaluated. Durable fix: `agentScope = chapterId ? 'tutor' : 'global'` | platform f476639 | build-complete |
| T-6.9 | One-time repair (381 rows global→tutor, reversible); seeded `org_unit(section)+scope_binding` for student A; allocated via governed `allocate_curriculum()` DEFINER seam (dogfood) | DB fixture | demonstrated-local |
| T-6.9 | `proofs/t69_curriculum_access.proof.ts` — 13/13 assertions, self-discovering principals (survives reseed), mirrors production RLS seam (db.context.ts), exits non-zero on any fail | platform 4e33cbe | proof captured |

## PROOF ARTIFACTS (re-runnable: `npx tsx proofs/t69_curriculum_access.proof.ts`)
- **T-6.9 curriculum-access, direct-read plane, 13/13 PASS:** ADMIN 381 · STUDENT-A pre=0 →
  post=381 (THE FLIP, by allocation alone — the positive control that makes it sound) · STUDENT-B 0 ·
  cross-tenant 0 · non-admin allocate → 42501 refused BY THE DB · revoke→0 → re-allocate→381.
- **Scope/honesty limits (on the artifact header):** (1) direct-read plane only — tutor agent-read
  proven in T-6.10; (2) single source ⇒ allocation+tenant refusal proven, cross-SUBJECT NOT (2nd source, T-6.10).

## KEY FINDING (flagged, not yet ratified — confirm at T-6.10)
The as-built tutor retrieval (edu-os-tutor/src/retrieval/db.context.ts) runs under the STUDENT'S OWN
session (individual jwt.claim GUCs + `SET LOCAL ROLE authenticated`), NOT a tenant-wide CapBAC principal
as SPEC-P002 §6 assumed. Consequence: once curriculum chunks are `agent_scope='tutor'`, the curriculum
wall (`can_read_source`) governs the tutor path too — the agent-plane moat is largely ALREADY closed by
design, stronger than the spec. → SPEC-P002 §6 vault-vs-code reconcile likely owed once confirmed.

## VERIFIED-NOT-TRUSTED (S-42 phantoms corrected by reading the running system)
- platform HEAD = 4935042 at window-open (NOT S-42 last-known 4d5d26c); tutor = d7839dd (NOT d8cb63c).
  Both advanced in the unrecoverable S-43/S-44 recap gap.
- 0058/0059/0060/0061/0062 (provision_membership, curriculum_allocations, can_read_source, chunks RLS
  rewrite, allocate_curriculum) all built AND applied to local DB while R33 rows read `planned`.

## TIER-1 LESSONS (→ R36 at Phase-6 gate)
1. **Applied ≠ enforced.** A correct, live RLS policy was a no-op because seed data satisfied an earlier
   OR-branch and the access predicate never ran. Fix the seed seam durably (ingest.ts), not a one-off UPDATE.
2. **`planned` ≠ unbuilt.** Phase-gate status cadence means R33 tells you nothing about code — read the DB.
3. **`tsc --noEmit <file>` bypasses tsconfig (TS5112)** — a check that reads red while testing nothing;
   use `-p .`. The inverse of a false-green.
4. **org_units.unit_type = {dept,cohort,section,program}, not 'class'** — R38/ADR-P005 prose says "class";
   prose-vs-schema drift, reconcile at Phase-6 gate (rostering UI depends on real vocabulary).

## CARRIES / PENDING
- **PUSH (yours):** vault 9cf9724 (SPEC-P001 §5a, from S-45) + this S-46 recap — Quintuple KB terminal.
  platform f476639 + 4e33cbe — Codify terminal.
- **T-6.9 remainder:** cross-subject proof (2nd source) → folds into T-6.10; hosted apply (Mumbai chunks
  RLS + fixture) gated behind batched password rotation (D-2). Local-green ≠ hosted-green.
- **T-6.10 (next):** binary-per-concept engine (api) + section-scoped re-teach (tutor) — the moat loop.
- **SPEC-P002 §6 reconcile:** tutor-plane is student-session, not CapBAC — confirm + amend.
- **Phase-6 gate work (deferred):** R33 T-6.2/6.3/6.9 status flips; R36 Tier-2 consolidation; DOD-reconciles;
  org_unit vocabulary drift note.
- **Prior unchanged:** DB password rotation (batched, D-2); Bedrock bearer rotation; R26/R27 counsel;
  tutor development→main reconcile; system_errors tenant_id FK; T-6.1 decontamination residue; T-6.3
  remainder student stubs (capstone/viva/progress/leaderboard).

## R33 / R36
NO status flips (not at Phase-6 gate — cadence). T-6.9 demonstrated-local; DOD substantially met (un-allocated
DB-refused; allocated reads; non-admin allocate 42501; adversarial proof re-runnable) — cross-subject + hosted
apply outstanding. R36 Tier-1 captured above; Tier-2 owed at the gate.
