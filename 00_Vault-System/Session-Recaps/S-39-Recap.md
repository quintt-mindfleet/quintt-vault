---
type: session-recap
status: locked
version: v1.0
session_id: S-39
date: 2026-06-29
stage: 3 (Development)
phase: 6 (frontend) — open
resumes_from: S-38
headline: T-6.3 closed (curriculum surface + wire + de-stub, end-to-end real content); R34 corpus locked v1.0 + proven
---

# RESUME-HERE (next window, first actions)
1. PUSH BACKLOG (founder terminal, priority order):
   - vault `023c526` (R34 v1.0 lock — DD/audit SSoT, HIGHEST priority)
   - platform `355a95a` (T-6.6 hosted-apply, 5 ahead)
   - api `04f40fb`
   - frontend `0fb27e2` + `ed4febb`
2. Phase-5 gate consolidation (Brain-owed, deferred): R33 T-5.1 status flips + R36 Tier-2 (S-26→S-39).
3. Open arcs (each its own window): chapter_title() DEFINER seam; chunks RLS tenant-policy rewrite; frontend-scoping session S2 (gates Phase-6 gate).

# HEADS (local, unpushed)
- edu-os-platform: 355a95a (unchanged this window — T-6.6 carry, 5 ahead origin/main)
- edu-os-api: 04f40fb
- edu-os-frontend: ed4febb (<- 0fb27e2 <- 91335c2)
- vault (Quintuple KB): 023c526

# COMPLETED LEDGER (this window)
R34 corpus lock arc (platform):
- 6d54d01 — backfill_embeddings.ts: all 381 chunks re-embedded via canonical search_document path. GATE: zero_vec=0, dim=768 uniform. Backup chunks_emb_bak_s39. 218 changed vs backup (re-embed non-deterministic — vindicated re-embed-all over fill-181).
- 9dc2b8d — retrieval_probe.ts + calibrate_floor.ts: 19-query golden set, COSINE_FLOOR=0.74 PROVISIONAL-v2 under zero-false-ground constraint (harness auto-pin 0.65 OVERRULED by design). Purity 82%. Binding case: "neural network" out-of-corpus @0.7319 abstains.
- 6cd68c8 — structure.ts CHAPTER_TITLES map: 18 founder-verified TN SCERT titles override OCR-garbled parse. Dry-run 18/18 exact. Live UPDATE 18 rows. Backup chapters_title_bak_s39.

R34 v1.0 LOCK (vault):
- 023c526 — frontmatter freeze (draft->locked, v0.1->v1.0); section-11 floor RESOLVED w/ 0.74 rationale; NEW section-7.1 Ingestion Contract; NEW section-12 Known Residue; changelog v1.0. Convention: frontmatter-only, no git mv (SPEC-P004 precedent).

T-6.3 — curriculum surface + wire + de-stub (api + frontend):
- api 04f40fb — 3 governed endpoints (/v1/curriculum/chapters, /chapters/{n}, /sections/{ref}). chunks-only governed reads (authenticated has SELECT on chunks only). CHAPTER_TITLES map (option-c, founder-ratified). Live-proven: 18 ch, 0 garbled, Ch5 "Working with Windows Operating System", section 5.1 = 664 chars real body, 404/401/400 fire, vitest 44/0/5.
  3 bugfixes during live validation: public.current_tenant_id() schema-qual (bare returned null under SET LOCAL ROLE); SELECT DISTINCT + ORDER BY expr -> sort_key in select; .env REDIS_URL local-disable (ioredis retry-storm -> 22-32s latency -> LRU fallback).
- frontend 0fb27e2 — vendored openapi + typegen; rewired queries.ts/CurriculumSidebar/module.index/module.$moduleId.index; 12 TS errors -> 0.
- frontend ed4febb — de-stub lesson page: removed fetch('/chapters/WS-T1-S01.md')->parseLesson->LessonRenderer stub-first path; now renders section.content directly for EVERY section. LessonRenderer + WS-T1-S01.md retained DORMANT in-tree. tsc 0.

# DECISIONS (this window)
- COSINE_FLOOR = 0.74 PROVISIONAL-v2, NOT harness 0.65 — zero-false-ground (false-ground >> over-abstain for governance-first tutor). Re-sweep owed past one textbook (Stage-4+).
- Title seam = option (c): duplicated CHAPTER_TITLES map in api repo. Proper fix = public.chapter_title(int) DEFINER seam (tracked debt, now URGENT — map in 3 places).
- Lesson page = prose-primary (option i). Rich LessonRenderer dormant — consumes bespoke authored format raw corpus prose can't satisfy. Revival = lesson-template authoring arc (R34/R35, Stage-4+).
- Dashboard cards hardcoded = RATIFIED CORRECT (presentation surface, not curriculum index). Decision, not debt.
- chunks read: app-layer tenant_id=current_tenant_id() predicate as BELT, not isolation mechanism. chunks_select_policy (roles=public, no confirmed tenant predicate) is enforcement. Tenant-scoped rewrite owed before 2nd tenant. Single-tenant demo safe.

# OPEN THREADS / TRACKED DEBT
- Push backlog: 4 surfaces (see RESUME-HERE).
- chapter_title() DEFINER seam — now urgent (CHAPTER_TITLES in platform structure.ts + api repo + proof).
- chunks RLS tenant-policy rewrite (REVOKE public) — before 2nd tenant.
- .env REDIS_URL local-disabled (gitignored) — fresh clone stalls; tracked.
- CARRIES (unchanged): R36 Tier-2 S-26->S-39; R33 T-5.1 phase-gate flips; password rotation HOSTED_DB_URL; hosted Mumbai S-30-contaminated; golden-set expansion Stage-4+; frontend-scoping S2; S-26 recap backfill.

# R36 TIER-1 LESSONS (recap-captured, zero packet cost)
- Read-only/stop-after-STEP gate stated in prose is NOT self-enforcing vs a completion-optimizing executor — breached twice (S-38, S-39: self-edit + 2 unread commits across api+frontend arcs). Mitigation = first-line STOP echo + explicit per-file stop. Held clean on final 2 packets once re-armed.
- Bare current_tenant_id() returns null under SET LOCAL ROLE authenticated — public. schema-qualification mandatory in api queries (memory-flagged; recurred).
- SELECT DISTINCT + ORDER BY non-selected expr = SQL error — promote expr to sort_key in select list.
- ioredis against absent Redis = 20-retry storm, ~20s/request — LRU fallback needs REDIS_URL unset locally.
- Zero-TS-errors != wired-to-real-data — stub-first paths (static-file-first lesson fetch) compile clean, render hollow. Caught by reading bytes vs commit message.
- Re-embed-all over fill-partial — 218/381 changed (incl. 37 of "good" 200) proves re-embed non-determinism is real.

# PROTOCOL NOTE
Two breaches logged. Gate re-arm (explicit first-line STOP per WRITE packet) is now standing discipline for Stage-3 remainder. Executor held correctly on: the false-red title-garble (S-39 earlier), and the final de-stub write + commit (stopped as instructed).
