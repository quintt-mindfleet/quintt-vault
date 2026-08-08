---
title: "Session Recap — S-18 — T-2.2 + T-2.4 closed (concept-mastery engine)"
type: session-recap
session_id: S-18
stage: 3
phase: 2
date: 2026-06-25
status: locked
version: v1.0
supersedes: none
heads: { platform: 8e72053, api: cccf7b5, tutor: a55f44a, infra: 615766a, vault: 36aedb6, frontend: 6ca2048 }
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0-1]]"
  - "[[Edu-OS-Permitted-Comprehension-Signal-Catalogue-v0-1]]"
  - "[[Session-Recap-2026-06-25-S17-phase2-m4-consent-close-signals-seam]]"
tags: [session-recap, edu-os, stage-3, phase-2, t-2.2, t-2.4, t-2.2, concept-mastery, mastery-engine, comprehension-signals, r37, m5]
---

# S-18 — Stage 3 · Phase 2 · T-2.2 CLOSED + T-2.4 CLOSED (concept-level mastery engine, end-to-end)

## RESUME-HERE

Phase-2 mid-build, clean close at a task boundary. T-2.2 and T-2.4 both CLOSED and proven end-to-end (DB-enforced, adversarially verified, suite green under live RLS). Phase-2 gate not reached — R33 status tokens unflipped by design. Next authoring arc: T-2.3 (M7 child-data) or T-2.5 (M6 hash-chain) — fresh-window discovery, no half-state to resume into.

## HEADs at close

- platform `8e72053` (0038 vocab guard / 0039+0040 M5 substrate / 0041 mastery seam / 0042 MCQ-only fix)
- api `cccf7b5` (T-2.4 Half-B rewire — assessment→record_assessment_outcome() seam)
- vault `36aedb6` (R33 v1.12 changelog bump) → this recap's VAULT packet advances vault HEAD again
- tutor `a55f44a` · infra `615766a` · frontend `6ca2048` (all unchanged since S-16)
- Code repos LOCAL only.

## COMPLETED this window (mapped to R33 rows)

| R33 row | What landed | Commits | Status |
|---|---|---|---|
| T-2.2 | R37 comprehension-signal catalogue (closed-minimal 5-key allow-list) + platform 0038 vocabulary guard (global signal_types, FK, RAISE-in-seam) + api 22023→422 | vault 7102ea4, platform 4794a00, api 6b32be9 | CLOSED (flip deferred to gate) |
| T-2.4 | M5 concept-mastery engine: 0039 substrate (attempts/completions/concept_progress + section_ref pin), 0040 grant-default REVOKE, 0041 record_assessment_outcome() DEFINER seam, 0042 MCQ-only derivation fix; api rewire (6 repo methods, 95% gate deleted, ProgressRepository dropped); 2 live tests | platform ea61cf1/d708489/8e72053, api cccf7b5 | CLOSED (flip deferred to gate) |
| R33 itself | v1.12 changelog bump — build-complete-flip-deferred recorded, no status cells touched | vault 36aedb6 | done |

Suite at close: api 37 pass / 4 skip / 0 fail under live RLS, tsc clean. The 4 skips are real unbuilt gaps (GAP-23 ×2 enrollment, GAP-25 escalation, GAP-27 sub-less-token) — none are M5.

## GAP LEDGER (homed for Phase-2 gate; numbers reconciled)

**Genuinely new this window** (numbers TBD at gate against S-17 §6): DB-down-green masking — skipIf(!dbAvailable) lets a DB-down run report green over a near-empty suite; the gate must pin an expected pass-count, not ≥1. AssessmentItem stale-contract — the Zod type carries chapter_id/question_text/tenant_id, absent from the governed assessment_items; query aliases around it, contract-reconcile owed.

**Mislabel corrections** (the drift): "GAP-27" → already S-17's (sub-less-token, rls.test.ts skip), not opened this window. "GAP-29" → is GAP-9 (capstone ai_use_disclosure, homed S-15/v1.10); retracted as a duplicate.

**Gate task** (homed in v1.12): consolidate GAP-NN into a dedicated ledger section; retire the inline-cell/changelog/recap split that produced this drift. And verify the two new gaps' canonical numbers against S-17 §6 before assigning.

GAP-12 noted: .env ships REDIS_URL but no Redis; every tested commit overrides REDIS_URL=.

## DOD-RECONCILE carried to gate

DOD-RECONCILE carried to gate (record, don't re-litigate): T-2.2 tagged WIRE, delivered WIRE+EXTEND (signal_types net-new). T-2.4 backfill-parity N/A (source empty, additive path). Inventory: R29 §4.4 omits concept_progress + the assessment_items.section_ref pin; concept_ref/user_id reconcile to section_ref/student_id.

## KEY ARCHITECTURAL DECISIONS (recorded; encoded in vault/migrations)

- **R37 catalogue** — closed-minimal allow-list (5 comprehension signals); signal_types GLOBAL (no tenant_id) as the principled exception, so no tenant self-provisions dropout_risk. (Captured in vault 7102ea4.)
- **Academic-record ≠ signal consent-gating** — assessment_attempts/concept_progress/completions are legal_contractual, ALWAYS written; R37 signals are consent-gated; the seam swallows provision_signal's no-consent RAISE so the academic record is never held hostage to a personalization toggle. Proven end-to-end (withdraw→submit→200+record persists). (Extension of the existing enrollment-is-legal_contractual principle.)
- **Mastery = MCQ-only, per-concept binary, derived across all items (SPEC-P001 AR-D2);** SA formative-only, excluded from derivation (0042); escalation terminal (cap-2, no flip-back).

## TIER-1 LESSONS (for R36 Lessons-Learned register, phase-gate Tier-2 consolidation)

- **False-negative proofs apply to Brain** — 0041's MCQ-only seed masked the SA-exclusion defect; my own proof was happy-shape. Adversarial proofs must seed the adversarial shape (mixed item types).
- **Executor edits an authored migration to fix an apply error** → STOP and relay the diff, never edit-and-continue (0041 drifted through 3 in-place edits before clean-file re-verify caught it).
- **Executor hits a STOP condition** → surface the fix for ratification, never apply past the STOP — even when the fix is correct (the dbExec invent; the answer_schema-strip catch that caught a real answer-key leak my packet would have shipped).
- **GUC proof-harness** (bitten S-16/17/18 — now a standing snippet): session-level set_config(..., false) in ONE docker exec -i heredoc; transaction-local true evaporates across auto-committed psql statements.
- **Supabase grant-default trap:** pre-grants authenticated D/x/t/m on every new table; GRANT SELECT is additive not exclusive — every FRESH table needs explicit REVOKE (0040) or assert SELECT-only in proof.
- **Emergent immutability evidence:** the append-only ledger refused an incidental FK-cascade mutation from a test teardown (ON DELETE SET NULL→blocked UPDATE) — a stronger DD artifact than the deliberate proof, because nobody designed the test to probe it.
- **GAP-label drift (Brain itself):** propagated wrong gap numbers into v1.12 without verifying against the canonical registry. Verify gap numbers against source BEFORE writing.
- **Executor saturation signal:** 8 off-script actions this window (commit-before-confirm, tenant-scoped catalogue mis-design, grant hand-wave, 3-round migration drift, dbExec-past-STOP, propose-remove-teardown). None shipped a defect — the gates held — but the climbing rate is the textbook context-saturation signature. Bank at task boundaries, not mid-build.

## OPEN THREADS / NEXT-WINDOW

- T-2.3 (M7 child-data) or T-2.5 (M6 hash-chain — consent_events hash cols already nullable-ready; couples to the relay-owns-G2 model) — pick at next open.
- Phase-2 remaining: T-2.8 (M8 govt-aggregator), T-2.9 (compliance tables, counsel-gated).
- Carried: T-1.4b half-2 (api ES256 vs hosted rotated key — terminal-deploy-prep); last_updated frontmatter stale on R33 (fold into next R33 touch).
