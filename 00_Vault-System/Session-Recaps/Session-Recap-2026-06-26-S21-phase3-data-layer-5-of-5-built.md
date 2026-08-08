---
title: "Session Recap — S-21 — Phase-3 data layer complete (T-3.1 CapBAC + T-3.2–T-3.5 P2–P5 domains)"
type: session-recap
session_id: S-21
stage: 3
phase: 3
date: 2026-06-26
status: locked
version: v1.0
supersedes: none
heads: { platform: 40b8466, api: fde9d8b, tutor: 3ac52dd, infra: 615766a, frontend: 6ca2048 }
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0-1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0-1]]"
  - "[[Session-Recap-2026-06-25-S20-phase2-t2.8-govt-aggregator-gate-green]]"
tags: [session-recap, edu-os, stage-3, phase-3, t-3.1, t-3.2, t-3.3, t-3.4, t-3.5, door-view, gap-25, capbac]
---

# S-21 — Stage 3 · Phase 3 · Data layer complete (T-3.1 CapBAC + T-3.2–T-3.5 P2–P5 domains)

## RESUME-HERE

→ T-3.6 (P2 Faculty Ops reasoner, tutor lane). Deps T-3.2 ✓ + T-3.1 ✓ both met → immediately buildable, no blocker. Consumer-side: Faculty Ops reasoner invokes the P2 tables via CapBAC, instantiates the ADR-P003 eight-field C11 contract, and does not extend schema. Verified faculty_ops_analytics_mv input shape: `(tenant_id, teacher_user_id, org_unit_id, concept_mastery_distribution jsonb, content_coverage, assessment_outcome_aggregate)` — aggregate-only, comprehension-only, k-floored, no perf-score column (RULING A proven structurally). The entire remaining Phase-3 batch (T-3.6–T-3.9 reasoners, T-3.10 orchestrator, T-3.11 evaluator-stub) is tutor-lane, consumer-side — no schema extension.

## HEADs at close

- platform `40b8466` (T-3.5, P5 Admissions — latest)
- tutor `3ac52dd` (T-3.1 CapBAC, on `development` branch; main reconcile homed to terminal-deploy-prep)
- api `fde9d8b` · infra `615766a` · frontend `6ca2048` (untouched this window)
- Code repos LOCAL only.

## COMPLETED this window

| Item | What landed | Proof |
|---|---|---|
| R29 §4.4 built-reconcile | vault `5c35fa6` — §4.4 grain drift corrected byte-true; concept_progress + section_ref pin + user_id→student_id, concept_ref→section_ref, read-scope guardian limb (+0044). | 11 Phase-3 cells still `planned` |
| T-3.1 CapBAC seam | tutor `3ac52dd` — HMAC-SHA256 mint/verify, 4 error classes, 9/9 tests incl cross-tenant refusal + forged-signer; plane-distinct-from-JWT (merging fails G5). | test suite |
| T-3.2 P2 Faculty Ops | platform 0047/0048 (`60ab8f6`) — 3 RLS authoring tables + faculty_workload_mv + faculty_ops_analytics_mv + 2 door views + refresh fn; **door-view-over-MV** house pattern established; seeded k-floor + door-bypass proof. | RLS gate + door proof |
| T-3.3 P3 Compliance | platform 0049 (`344688d`) — 4 tables S4; compliance_assessments append-only via 2-layer proof (grant-layer + learning_state_no_mutate trigger-layer). | append-only dual proof |
| T-3.4 P4 Management | platform 0050/0051 (`dd641e7`) — kpi_aggregates_mv (generic long-format KPI cells per SPEC-P008 §5.3) + door view + decision_criteria + decision_evaluations (append-only) + management_views; no-individual-lane proven structurally (no individual-id column) + behaviourally (management reads aggregate cells, ZERO from concept_progress/enrollments). | structural + behavioural |
| T-3.5 P5 Admissions | platform 0052 (`40b8466`) — 5 tables S2/S4 + minor_applicant_processing_ok() DEFINER helper (dob→minor, verified-guardianship gate, DPDP §9 Model A); HITL (decided_by_user_id NOT NULL FK users); eligibility boolean-only; lifecycle no-predictive. | consent-overlay dual proof |
| R33 v1.15 + R36 v0.12 | vault registers — Phase-3 interim segment. | §13 GAP ledger carried |

Phase 3: **5 of 11 rows build-complete**. Entire data layer done. Remaining 6 rows (T-3.6–T-3.9 reasoners, T-3.10 orchestrator, T-3.11 evaluator-stub) all tutor-lane, consumer-side.

## Decisions & Ratifications

- **Door-view-over-MV house pattern** — MVs cannot carry RLS, so REVOKE ALL FROM authenticated and expose access only via a plain VIEW running OWNER-rights with an in-view `current_tenant_id()` predicate. Precedent established on P2, reused on P4. (Diverges from `current_consent_state` which is `security_invoker` because its source is RLS-bearing — correct by construction.)
- **consent-overlay-as-RLS-mechanism** — the T-3.5 "consent-overlay table (6 total)" is a RELATIONSHIP, not a relation. The overlay resolves through EXISTING R26 consent/guardianship infra via the DEFINER helper; no 6th P5 table exists. R29 §2 enumerates 5 FRESH P5 tables. Cell text to reconcile at gate.
- **compliance_exceptions mutable** (open→resolved) — R33 DOD governs over SPEC-P007 §6 "append-only."
- **HITL by construction** — `admission_decisions.decided_by_user_id` NOT NULL FK `users(id)`, insert bound to authenticated self.
- **No-individual-lane (P4)** — proven at two layers: structurally (no individual-id column on aggregate objects) + behaviourally (management SELECT on aggregate cells returns rows, SELECT on concept_progress/enrollments returns zero).
- **GAP-25 carried, slots by dependency** — escalation/G3 demo-load-bearing path fits naturally with T-3.10 orchestrator routing; T-3.6–T-3.9 are unblocked and buildable now.

## Patterns & Operating Lessons (→ R36 v0.12, banked)

- **Seed as owner, assert as the principal** (the grant-trap, T-3.2). A test-seeding convenience must never drive a production grant. When a seed needs a row a governed table forbids, write it through an owner pool — every ASSERTION still runs through the authenticated client against live RLS.
- **Read the SPEC §5 inventory verbatim before any FRESH DDL.** The design instinct invents a plausible-but-wrong column shape (kpi_aggregates wide-jsonb near-miss, T-3.4). Generalises §4.4 from built-vs-inventory to design-vs-SPEC.
- **Fixture values must satisfy production CHECKs** (unit_type='class' violation, T-3.4). A fixture-constraint violation silently cascades and can read as a governance-proof FAILURE.
- **Two-layer append-only is two proofs, not one** — grant-layer (compromised-session) + trigger-layer (future-mistaken-GRANT) protect different failure modes (T-3.3).
- **A consent/RLS gate enforces on the write-path read too** — a gated row is invisible immediately post-INSERT; design the test as INSERT-without-read-back (T-3.5).
- **Pre-commit integrity sweep, calibrated to the baseline** — tsc + scope-isolated decl-counts + debug-scaffolding sweep. Calibrate expected count to actual suite count; read the VERBATIM list, not the count.

## Anomalies / loose threads

- All caught, all documented in R36 v0.12 Tier-1/Tier-2 entries. No silent defects.

## Open threads (carried)

- GAP-25 (escalation/G3, demo-load-bearing) — slots by dependency; founder slot-ruling pending (ride T-3.10 or standalone before gate).
- T-3.5 "6 total / consent-overlay table" cell-text → reconcile at Phase-3 gate.
- §5 persona-DDL inventory drift — gate-time reconcile owed.
- Consent model (B) guardian-granted-consent-event — additive, deferred to R26 minor-admissions-purpose wiring.
- tutor `development`→`main` branch reconcile — terminal-deploy-prep.
- T-1.4b half-2 (api ES256 vs hosted rotated key) — terminal-deploy-prep.
- GAP-35/GAP-36 (tutor pre-existing harness reds) — carried, proven not-regressions.
- AWS Bedrock bearer token rotation — when convenient.
