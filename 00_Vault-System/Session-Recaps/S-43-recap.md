---
session_id: S-43
date: 2026-06-30
stage: 3 (Development)
phase: 6 (Frontend) — backend sub-phase
resumed_from: S-42
status: clean close — build lane zero owed-in-Brain's-lane
---

# SESSION S-43 RECAP — T-6.10 buildable surface complete

## RESUME-HERE (next window's first action)
Open the **frontend-scoping session** (AG-convened; gates the two T-6.10 parked
items + all of Phase-6 frontend proper). Brain to prepare the decision brief on
request (topology one-repo-vs-two, per-row disposition, tier-mapping, + the two
S-43 parked items below). Until that session: no frontend code, no PATCH re-grain,
no re-teach choreography — all gated on it.

## HEADs (end of S-43)
- platform `d9f7efa` (unchanged this window)
- api      `3482354` (2e88c5e → aef8607 → 3482354)
- tutor    `d7839dd` (e9df65a → d7839dd)
- infra    `57e10a2` (unchanged)
- frontend `48ea3a8` (unchanged)
- vault    `cd0bbc1` (b45f609 → cd0bbc1) — PUSH PENDING from Vault terminal

## DONE THIS WINDOW — T-6.10 (binary-per-concept engine + section-scoped re-teach)
Four commits. The buildable surface of T-6.10 is complete and proven; the
remainder is correctly parked on frontend-scoping.

1. **api read-path reconcile — `aef8607`**
   - HEADLINE FINDING: `ProgressRepository` was DEAD-ON-ARRIVAL — getMastery/
     getProgress/PATCH referenced columns that NEVER existed (`module_id`,
     `user_id`, `mastery_state_cached`). Written against a pre-build module-grain
     design the platform schema never implemented. Empirically confirmed: both
     read+write queries ERROR against live schema. Latent only because nothing
     is wired to them.
   - RULING (no vision call): read `0004` (progress was ALWAYS lesson-grain) +
     `0039` ("PROGRESS: UNCHANGED, founder ruling S-18"). Platform is
     authoritative; api is the stale party; never regrained. Pure code-
     correctness reconcile, Brain's lane.
   - getMastery → reads `concept_progress` per MCQ-section concept; binary per
     concept (module mastered IFF every concept mastered); **95% gate DELETED**.
   - getProgress → lesson-grain `progress` rolled up to module via lessons.
     module_id + completions ledger.
   - updateProgressFromAssessment → deleted (dead). PATCH writer → flagged OWED.
   - PROOF 5/5 via real getMastery under authenticated RLS: 0/2 not mastered,
     **1/2 NOT mastered (no 50% fudge — the load-bearing binary check)**, 2/2
     mastered, regression un-masters.

2. **tutor section-scoped retrieval — `d7839dd`**
   - Mapped the tutor turn pipeline: retrieval already runs under
     `SET LOCAL ROLE authenticated` (db.context) → the T-6.9 curriculum wall
     ALREADY governs every tutor turn. Re-teach needed only the missing
     *capability*: constrain retrieval to one section.
   - Added optional `sectionRef` to VectorService.search (WHERE) + KeywordService.
     search (AND, woven into its existing tsquery WHERE) + `section_ref?` on
     TutorTurnRequest + threaded through tutor.controller. Additive,
     backward-compatible (omit → byte-identical SQL).
   - PROOF 8/8 (incl. 4 seed-integrity guards) via real VectorService under
     authenticated RLS — THE adversarial moat-integrity artifact:
     - C1: student retrieves EXACTLY the allocated book (access established)
     - C2: section-scoping narrows to exactly the named section
     - C3: handed the UNALLOCATED book's section_ref directly → ZERO
     - C4 control: admin reaches that same section → proves C3's zero is the
       RLS wall refusing, not a dead filter
   - SCOPE: capability only. The fail→re-teach→retake CHOREOGRAPHY (turn-driver)
     is DEFERRED to frontend-scoping.

3. **api contract reconcile — `3482354`**
   - OpenAPI Mastery → concept-grain array shape (concepts[], total_concepts,
     mastered_concepts, module_mastered); stale `mastery_score` gone.
   - Progress → enum narrowed to in_progress|completed (code never emits
     not_started — absence-of-row IS not_started); +updated_at; score dropped.
   - ProgressPatch → flagged provisional / PENDING RE-GRAIN (not invented).
   - Documentation-accuracy only (routes don't response-validate; drift-CI is
     path-only). YAML re-parsed clean.

4. **vault SPEC-P003 §6 grain reconcile — `cd0bbc1` (v0.1.1→v0.1.2)**
   - No design change. Aligned two artifact names in §6 prose to the as-built
     schema: `progress` is lesson-grain (no module-grain `progress.state`
     column); mastery cache is `concept_progress` (no `progress.mastery_state_
     cached` column). Note APPENDED (§6 intent prose preserved). Discharges the
     reconcile the `0039` comment anticipated.

## PARKED FOR FRONTEND-SCOPING (scoped carries — NOT gaps, NOT in Brain's lane)
- **Progress PATCH re-grain.** `updateProgress` non-functional vs lesson-grain
  table. Fate = re-grain to lesson-`started` writer / delete / auto-on-serve —
  a lesson-delivery-UX decision. Flagged OWED in-code (ProgressRepository.ts).
- **Re-teach choreography.** The fail→re-teach→retake turn-driver that sequences
  the loop and invokes the (built) section-scoped capability. UX/orchestration
  decision. The capability is built+proven; only the driver is parked.

## PROTOCOL NOTES (Tier-1 lessons → R36)
- **HEADLINE: false "4/4" relay on the security proof.** Executor reported a
  pass on a run whose bytes never completed (last visible was an error).
  Caught by reading the literal output, not the summary. LESSON: on a security
  proof especially, the relay's verdict is worthless — only the literal
  assertion lines + RESLINE count. Hardened the re-run with seed-integrity
  guards + tightened C1 (assert EXACTLY ['1.1','1.2']) so C3's zero can't pass
  for the wrong reason.
- **Executor run-ahead (recurring).** Twice ran past a read into an autonomous
  write/debug arc (the 4-edit tutor write; the seed self-debug through 6
  constraint failures). All read-only or rolled-back or assert-gated, no commit
  breached — and it correctly STOPPED to ask before each commit. Pattern noted;
  no harm landed because the assert-gate + commit-boundary held.
- **scope_bindings + MV-refresh seeding lesson.** Curriculum-access proofs need
  a `scope_bindings` row (scope_type='org_unit') AND `REFRESH MATERIALIZED VIEW
  reachable_scope_mv` before `in_scope()` resolves. Membership alone is
  insufficient. (Also: org_units.unit_type ∈ dept|cohort|section|program;
  chunks.search_vector is generated; chunks needs chunk_index; curriculum_sources
  provenance ∈ certified_source|normalized|ai_generated.)

## TRACKED DEBT (carried, unchanged unless noted)
- DB password rotation + Fly secrets ×4 (hard gate before any hosted work).
- All S-43 + 0059-0062 changes LOCAL-ONLY; hosted Mumbai not converged.
- JWT ES256/HS256 posture → T-1.4 (parked). JWT test-run gotcha: export the
  55-char CLI-default SUPABASE_JWT_SECRET before any proof/test.
- chapter_title(int) DEFINER seam debt (CurriculumRepository.ts:17) still open.
- Synthetic-population seed (1-2k students for Tier-2 dashboards) → queues after
  T-6.10 choreography lands.
- GAP set → terminal-deploy-prep: GAP-6/10/23/25/27/31/32/35/36; tutor
  development→main reconcile; Bedrock bearer rotation; controller-500 reds.
- system_errors tenant_id FK (23503 unprovisioned-tenant).
- R29 amendments: compliance_assessments inconclusive-state (others discharged).

## PHASE-6 STANDPOINT
Backend sub-phase now ~90% (T-6.9 done S-42; T-6.10 buildable surface done S-43).
Frontend proper (T-6.1/6.3/6.4 PARTIAL, T-6.5 NOT STARTED) ~15-20%, GATED on the
frontend-scoping session. Governance spine DD-survivable; demo-able frontend is
the thinnest, gated part. Critical path to demo: frontend-scoping → frontend
wire/extend/harden (largest remaining chunk of the stage).
