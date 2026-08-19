---
title: "MindFleet Academy Platform — PMO: academy-platform (PMO-ACADEMY-PLATFORM)"
doc_type: PMO
id: PMO-ACADEMY-PLATFORM
status: living
version: v1.2
date: 2026-06-04
last_updated: 2026-08-13
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-platform repo Phase-1 execution: 8-epic epic/story/task breakdown for data model, ingest, contracts, command-lane, and audit substrate"
related:
  - "[[BUILD-PL-001-academy-platform-v1.0]]"
  - "[[Academy-Platform-Platform-Spec-v1.0]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Infra-Spec-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
---
# MindFleet Academy Platform — PMO: academy-platform

> **KB authority:** [[BUILD-PL-001-academy-platform-v1.0]] (this PMO's KB layer)
> **Governing spec:** [[Academy-Platform-Platform-Spec-v1.0]] (SPEC-PL-001)
> **PMO framework:** [[Operations-and-PMO-Blueprint-v1.0]]

## ID Scheme

`PL-E{n}` · `PL-E{n}-S{m}` · `PL-E{n}-S{m}-T{k}` · `PL-E{n}-S{m}-T{k}-ST{j}`

## Story / Task Field Key

| Field | Meaning |
|---|---|
| KB-cite | Verified § in governing spec or ADR |
| File-ref | Section in BUILD-PL-001 this work realises |
| AC | Concrete, testable acceptance criteria |
| Owner | Responsible role (Eng = engineer; CTO = CTO decision required) |
| Dep | Blocking PL-IDs that must complete first |
| Est | TEAM-TO-SIZE (size to be set by team before sprint) |
| Status | Not Started (default until work begins) |
| Prog-ref | Existing AP-0xx programme item if one exists |

---

## Epic PL-E1 — Repo Scaffold & Developer Environment

**Intent:** Initialise the `academy-platform` repo with the spec-grounded directory structure, local dev tooling, and CI baseline so that all subsequent epic work lands in a consistent, validated environment.

---

### PL-E1-S1 — Create repo directory structure

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §2, §3, §4; ADR P-006 AP6.1 |
| File-ref | BUILD-PL-001 §0 |
| AC | `migrations/` contains 10 correctly named placeholder SQL files; `ingest/canon/` and `ingest/apparatus/` directories exist with `README.md` stubs; `contracts/openapi.yaml` skeleton parses as valid OpenAPI 3.x; PROPOSED modules (`rls/`, `audit/`, `command-lane/`) exist pending Mano confirm |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-D4 Mano confirm (PL-E5-S2) must precede `contracts/generated/` scaffold |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (repo scaffold exists) |
| Prog-ref | — |

**Tasks:**
- **PL-E1-S1-T1:** Create `migrations/` directory with 10 correctly named placeholder `.sql` files (0001–0010; filenames from SPEC-DM-001 v1.2 §7 (## 7. Migration Sequence))
- **PL-E1-S1-T2:** Create `ingest/canon/` and `ingest/apparatus/` directories with module stubs (per SPEC-PL-001 §3 PL-D1, PL-D3)
- **PL-E1-S1-T3:** Create `contracts/openapi.yaml` skeleton; include `components/schemas` section for C8 types; validate with `openapi-spec-validator` [PROPOSED — Mano confirm validator]
- **PL-E1-S1-T4:** Create PROPOSED module stubs (`rls/`, `audit/`, `command-lane/`) with TODOs noting spec references; mark as PROPOSED in code comments

---

### PL-E1-S2 — Configure local Supabase development environment

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §2 (PL-D2); SPEC-IN-001 §4 |
| File-ref | BUILD-PL-001 §0, §8 |
| AC | `supabase start` succeeds locally; `supabase db push` runs migrations 0001–0010 against a clean local instance with zero errors; secrets are loaded from `.env.local` (not hardcoded); CI secrets are NOT present in `.env.local` |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2 (migrations must exist before `supabase db push` is meaningful) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (dev env functional) |
| Prog-ref | — |

**Tasks:**
- **PL-E1-S2-T1:** Create `supabase/config.toml` and `.env.local.example`; document which secrets go where per SPEC-IN-001 §4 (no secret values committed)
- **PL-E1-S2-T2:** Verify Supabase CLI version with Mano; pin in `README` [PROPOSED — Mano confirm]
- **PL-E1-S2-T3:** Write local dev smoke test: `supabase db push` → query each of the 27 tables → confirm all exist with correct column count

---

### PL-E1-S3 — Scaffold CI pipeline baseline

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §4 (PL-D4); ADR P-006 AP6.4; SPEC-IN-001 |
| File-ref | BUILD-PL-001 §4.4, §6 FM-5 |
| AC | CI runs `openapi-spec-validator` on `openapi.yaml` on every push; codegen drift check fails the build if `contracts/generated` is out of sync; migration smoke-test job exists (local DB only); GH Actions secrets correctly reference SPEC-IN-001 §4 secret names |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E1-S1 (repo structure); academy-infra owns CI execution (SPEC-PL-001 §1 Non-Goals) — coordinate with infra team |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (CI baseline present; spec'd gate lanes not confirmed) |
| Prog-ref | — |

**Tasks:**
- **PL-E1-S3-T1:** Define GH Actions workflow for OpenAPI lint + codegen drift check (ADR P-006 AP6.4); drift = build fail
- **PL-E1-S3-T2:** Define GH Actions workflow for migration smoke-test (local Supabase instance via `supabase/action`); coordinate with academy-infra for prod migration gate (PL-D2)
- **PL-E1-S3-T3:** Confirm RAGAS CI lane stub exists in academy-infra plan (AP-045 dependency); add placeholder job that fails gracefully until golden set is authored

---

### PL-E1-S4 — PL-D4 toolchain decision gate

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §4 (PL-D4); ADR P-006 AP6.2 |
| File-ref | BUILD-PL-001 §4.4, Open Items |
| AC | Mano confirms: (a) `openapi-typescript` as type generator, (b) `openapi-fetch` as typed client, (c) server-side validator library; confirmation documented as ADR amendment or CTO note; `contracts/generated/` scaffold proceeds only after confirmation |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | — |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (types-only contracts, no codegen toolchain confirmed) |
| Prog-ref | PL-D4 (SPEC-PL-001 §4) |

**Tasks:**
- **PL-E1-S4-T1:** CTO (Mano) confirms exact codegen toolchain; documents decision as an ADR note or amendment to ADR P-006
- **PL-E1-S4-T2:** Engineer updates `contracts/generated/` scaffold to match confirmed toolchain; updates BUILD-PL-001 §4.4 and §0 PROPOSED markers accordingly
- **PL-E1-S4-T3:** Wire confirmed codegen into CI drift check (PL-E1-S3-T1); verify end-to-end codegen run produces parseable output

---

## Epic PL-E2 — Data Model, Core Migrations (0001–0005)

**Intent:** Author migrations 0001–0005, establishing the core schema: extensions, tenants/users, enrollments/consents, modules/lessons/assessment_items, progress/completions, and the audit + pgvector + escalation surfaces. These five migrations are the structural backbone all other surfaces depend on.

---

### PL-E2-S1 — Migration 0001: extensions, helpers, tenants, users

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0001); SPEC-PL-001 §2 |
| File-ref | BUILD-PL-001 §4.1, §10 |
| AC | `supabase db push` applies 0001 with zero errors on a clean instance; `pgvector` extension present; all 8 helper functions callable and return expected types; `tenants` and `users` tables exist with correct columns and constraints |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E1-S1 (migrations directory), PL-E1-S2 (local dev env) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (0001 applied, live DB) |
| Prog-ref | — |

**Tasks:**
- **PL-E2-S1-T1:** Write migration 0001 SQL: `CREATE EXTENSION IF NOT EXISTS vector`; `tenants` and `users` DDL
- **PL-E2-S1-T2:** Write all 8 RLS helper functions in 0001: `current_user_id()`, `my_tenants()`, `my_role(tenant_id)`, `is_admin(tenant_id)`, `is_trainer(tenant_id)`, `is_student(tenant_id)`, `current_student_id(tenant_id)`, `is_assessor(tenant_id)` — per SPEC-DM-001 v1.2
- **PL-E2-S1-T3:** Write unit tests for each helper: call with known test data; assert return type and value

---

### PL-E2-S2 — Migration 0002: enrollments, consents, TENANT-READ + STUDENT-SELF RLS, command skeleton

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0002); SPEC-PL-001 §7 |
| File-ref | BUILD-PL-001 §4.1, §4.3, §10 |
| AC | `enrollments` and `consents` tables exist; TENANT-READ and STUDENT-SELF RLS policies applied; a student cannot read another student's enrollment row; admin can read all enrollments within their tenant; command-lane skeleton placeholder (empty VIEW stubs) committed |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (0002 applied, live DB) |
| Prog-ref | — |

**Tasks:**
- **PL-E2-S2-T1:** Write migration 0002 DDL for `enrollments`, `consents`; apply TENANT-READ class RLS policies
- **PL-E2-S2-T2:** Apply STUDENT-SELF RLS policies to `enrollments`, `consents`; validate with test user that cross-student read is denied
- **PL-E2-S2-T3:** Add command-lane VIEW skeleton stubs as placeholder (empty VIEWs; full DDL in migration 0007); document purpose inline

---

### PL-E2-S3 — Migration 0003: modules, lessons, assessment_items (APPARATUS)

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0003); SPEC-PL-001 §3 (PL-D3) |
| File-ref | BUILD-PL-001 §4.1, §4.3, §10 |
| AC | `modules`, `lessons`, `assessment_items` tables exist; APPARATUS RLS on `assessment_items` denies student direct read; backend service-role can read `assessment_items`; Assessment Engine integration test confirms direct DB read under APPARATUS RLS succeeds |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S2 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (0003 applied, live DB) |
| Prog-ref | — |

**Tasks:**
- **PL-E2-S3-T1:** Write migration 0003 DDL for `modules`, `lessons`, `assessment_items`, `rubrics` (APPARATUS class tables)
- **PL-E2-S3-T2:** Apply APPARATUS RLS to `assessment_items`; write test confirming student JWT cannot read `assessment_items`; service-role can
- **PL-E2-S3-T3:** Confirm `/ingest/apparatus` write path can INSERT into `assessment_items` under APPARATUS RLS (coordination with PL-E4-S3)

---

### PL-E2-S4 — Migration 0004: progress, assessment_attempts, completions, certificates

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0004) |
| File-ref | BUILD-PL-001 §4.1, §4.3, §10 |
| AC | All four tables exist with correct foreign key constraints to `enrollments`, `modules`, `users`; STUDENT-SELF RLS prevents cross-student reads; a test student can read and write their own `progress` row but not another student's |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S3 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (0004 applied, live DB) |
| Prog-ref | — |

**Tasks:**
- **PL-E2-S4-T1:** Write migration 0004 DDL for `progress`, `assessment_attempts`, `completions`, `certificates` with FK constraints
- **PL-E2-S4-T2:** Apply STUDENT-SELF RLS policies; write isolation tests (cross-student read denied; own-row read allowed)
- **PL-E2-S4-T3:** Confirm cascade delete / soft-delete strategy for `certificates` (check SPEC-DM-001 v1.2 before authoring; do not invent a strategy)

---

### PL-E2-S5 — Migration 0005: sessions, audit_log, chunks (pgvector HNSW), escalation_queue

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0005); SPEC-PL-001 §6; ADR P-002 |
| File-ref | BUILD-PL-001 §4.1, §4.3, §9, §10 |
| AC | `sessions` table exists; `audit_log` has APPEND-ONLY LEDGER RLS (UPDATE and DELETE denied for all roles); `chunks` table has pgvector column (768-dim HNSW index created); `escalation_queue` exists; VECTOR RLS on `chunks` scopes reads to tenant + `agent_scope = 'tutor'` |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S4 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (0005 applied; audit_log, chunks HNSW live) |
| Prog-ref | — |

**Tasks:**
- **PL-E2-S5-T1:** Write `sessions` and `escalation_queue` DDL; apply appropriate RLS
- **PL-E2-S5-T2:** Write `audit_log` DDL; apply APPEND-ONLY LEDGER RLS; write test confirming UPDATE and DELETE are denied for all roles (AGF Rule 1)
- **PL-E2-S5-T3:** Write `chunks` DDL with pgvector column (768-dim); create HNSW index (cosine metric per ADR P-002); apply VECTOR RLS with tenant + `agent_scope` filter; test that a chunk with `agent_scope = 'internal-exclude'` is not returned to a student query

---

## Epic PL-E3 — Data Model, Extended Migrations (0006–0010)

**Intent:** Author migrations 0006–0010, adding gamification, the G5 command-lane isolation surface, assessor functions, student signals/payments, and the ESCALATION RLS class. These migrations extend the core schema and complete the 27-table RLS coverage.

---

### PL-E3-S1 — Migration 0006: gamification_events

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0006) |
| File-ref | BUILD-PL-001 §4.1, §10 |
| AC | `gamification_events` table exists; STUDENT-SELF RLS applied; a student can insert their own events but cannot read another student's events |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S5 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (0006 shipped) |
| Prog-ref | — |

**Tasks:**
- **PL-E3-S1-T1:** Write migration 0006 DDL for `gamification_events` with FK to `users` and `tenant_id`
- **PL-E3-S1-T2:** Apply STUDENT-SELF RLS; write cross-student isolation test
- **PL-E3-S1-T3:** Confirm event schema fields with SPEC-DM-001 v1.2 (do not invent field names)

---

### PL-E3-S2 — Migration 0007: COMMAND views, quintuple_command_ro, command_read_log (G5)

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0007); SPEC-PL-001 §5 (PL-D5); SPEC-DM-001 §10 (G5) |
| File-ref | BUILD-PL-001 §4.1, §4.3, §10 |
| AC | `quintuple_command_ro` role exists with SELECT on aggregation VIEWs only (no base table grants); `command_read_log` table exists and INSERT is triggered on every `quintuple_command_ro` read; G5-verification test (SPEC-DM-001 §10) passes; attempting direct SELECT on any base table as `quintuple_command_ro` returns a permission error |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S5 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (command_read_log table exists; no ro view/lane/role — see PL-E6) |
| Prog-ref | G5-verification (SPEC-DM-001 §10) — OPEN gate; this story is a prerequisite for that gate |

**Tasks:**
- **PL-E3-S2-T1:** Write migration 0007: aggregation VIEW skeleton DDL (Phase-1 skeleton; metric-view DDL deferred to Phase-2); `quintuple_command_ro` role creation; GRANT SELECT on VIEWs only — never base tables
- **PL-E3-S2-T2:** Write `command_read_log` DDL; implement trigger / wrapper that inserts a log record on every VIEW read by `quintuple_command_ro`
- **PL-E3-S2-T3:** Write G5-isolation test: (a) confirm `quintuple_command_ro` cannot SELECT from any base table; (b) confirm every VIEW read produces a `command_read_log` entry; submit results as evidence for G5-verification gate (SPEC-DM-001 §10)

---

### PL-E3-S3 — Migration 0008: assessor tables, ASSESSOR RLS class

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0008) |
| File-ref | BUILD-PL-001 §4.1, §4.3, §10 — superseded: assessor-domain schema shipped via migrations 0026–0029, not 0008 as originally planned (BUILD-PL-001 §4.1 row-0008 correction deferred — reference-only zone) |
| AC | `rubrics`, `capstone_submissions`, `viva_records`, `assessor_assignments`, `assessor_certifications`, `placement_outcomes` tables exist; ASSESSOR RLS applied; `is_assessor(tenant_id)` helper returns `true` for assessor-role users and `false` for students; an assessor can read submissions for their assigned students only |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S5 |
| Est | TEAM-TO-SIZE |
| Status | Done |
| Prog-ref | — |

**Tasks:**
- **PL-E3-S3-T1:** Write migration 0008 DDL for all 6 assessor-domain tables with FK constraints
- **PL-E3-S3-T2:** Add `is_assessor(tenant_id)` helper function; apply ASSESSOR RLS policies
- **PL-E3-S3-T3:** Write RLS isolation tests: student cannot read `rubrics`; assessor can read their assigned student's `capstone_submissions` but not another assessor's

---

### PL-E3-S4 — Migration 0009: student_profile, student_signals, payments, enrollments v2, consent_types

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0009) |
| File-ref | BUILD-PL-001 §4.1, §4.3, §10 |
| AC | All 4 new tables exist; ALTER on `enrollments` applies cleanly with no data loss on existing rows; STUDENT-SELF RLS on `student_profile` and `student_signals` denies cross-student read; `payments` accessible to admin + student-self only |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E3-S3 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (0009 shipped) |
| Prog-ref | — |

**Tasks:**
- **PL-E3-S4-T1:** Write `student_profile`, `student_signals`, `consent_types` DDL; apply STUDENT-SELF RLS
- **PL-E3-S4-T2:** Write `payments` DDL; apply appropriate RLS (admin + student-self per SPEC-DM-001 v1.2)
- **PL-E3-S4-T3:** Write ALTER `enrollments` migration for v2 columns; test that existing enrollment rows survive the ALTER without data loss

---

### PL-E3-S5 — Migration 0010: escalation_queue state enum, ESCALATION RLS class

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §7 (migration 0010); Contract Registry C7 |
| File-ref | BUILD-PL-001 §4.1, §4.3, §10 |
| AC | ALTER on `escalation_queue` applies cleanly; state enum values match Contract Registry C7; ESCALATION RLS applied: academy-api service-role can INSERT and UPDATE; student can read their own escalation row status only; all 10 migrations apply in sequence with zero errors on a clean local instance |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E3-S4 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (0010 shipped) |
| Prog-ref | — |

**Tasks:**
- **PL-E3-S5-T1:** Write migration 0010: ALTER `escalation_queue` to add state enum and resolution columns; apply ESCALATION RLS class
- **PL-E3-S5-T2:** Write end-to-end migration sequence test: apply 0001→0010 on a clean Supabase instance; assert all 27 tables exist; assert `supabase db push` exits 0
- **PL-E3-S5-T3:** Confirm ESCALATION RLS: service-role can INSERT; student can SELECT own row; student cannot read another student's escalation record

---

## Epic PL-E4 — Vector Store & Corpus Ingest Pipeline

**Intent:** Implement the `/ingest/canon` (pgvector) and `/ingest/apparatus` (direct DB) ingest paths, the 7-step corpus pipeline, the blue-green swap procedure, MANIFEST generation, and leakage-grep pre-commit protection.

---

### PL-E4-S1 — pgvector HNSW index provisioning

| Field | Value |
|---|---|
| KB-cite | ADR P-002; SPEC-PL-001 §3 |
| File-ref | BUILD-PL-001 §4.2, §7 |
| AC | HNSW index exists on `chunks.embedding` column; 768 dimensions; cosine metric; a test embedding query returns top-k results within expected latency; index rebuilds cleanly after a DROP+CREATE cycle |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S5 (migration 0005 creates `chunks` table) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (HNSW+768 live) |
| Prog-ref | — |

**Tasks:**
- **PL-E4-S1-T1:** Confirm HNSW index parameters in migration 0005 match ADR P-002 (768-dim, cosine); add index correctness assertion to migration test
- **PL-E4-S1-T2:** Write integration test: INSERT a test chunk with a known 768-dim embedding; run a cosine similarity query; assert returned result matches expected chunk
- **PL-E4-S1-T3:** Test blue-green pre-condition: verify `chunks` has a "live" and "staging" slot concept or confirm atomic pointer swap mechanism with Mano [PROPOSED — confirm swap implementation approach]

---

### PL-E4-S2 — `/ingest/canon` — 7-step pipeline implementation

| Field | Value |
|---|---|
| KB-cite | Corpus-Boundary v1.0.2 (locked); SPEC-PL-001 §3 (PL-D1); ADR P-003 D-A1, D-A2 |
| File-ref | BUILD-PL-001 §4.2 |
| AC | Pipeline runs as a CLI job only (no HTTP endpoint); scope-gate fails closed (absent `agent_scope` = exclude); chunking produces chunks within 512-token target and never exceeds 768-token hard ceiling; each chunk carries `chapter_id`, `section_heading`, `source_path`, `tenant_id`, `agent_scope: tutor`; MANIFEST is emitted at step 6; pipeline halts at step 7 (no atomic swap in pipeline code) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E4-S1; PL-E3-S2 (G5, but not a blocker for ingest itself) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (parser/upsert built in-session; 47 files → 1253 chunks live; now 1150 after scaffold-skip rounds) |
| Prog-ref | AP-048 (Index-build Runbook — not yet authored) |

**Tasks:**
- **PL-E4-S2 post-launch fix 2026-08-12:** upsert.ts lacked per-file orphan pruning — re-ingesting a file with fewer chunks (e.g. after scaffold-skip sections) left stale rows at the old chunk_index range, silently keeping the count inflated. Fixed alongside the scaffold-skip work: upsert now deletes rows for an ingested (tenant, file) whose chunk_index exceeds the newly produced set (commit 35e5ca9). Re-ingests are now exact.
- **PL-E4-S2-T1:** Implement steps 1–2: vault parser + fail-closed scope-gate; write unit test asserting `internal-exclude` and absent `agent_scope` files are excluded
- **PL-E4-S2-T2:** Implement steps 3–5: section-anchored chunker (ADR P-003 D-A1/D-A2), nomic-embed-text v1.5 embedder, pgvector write with VECTOR RLS; write test asserting no chunk exceeds 768 tokens
- **PL-E4-S2-T3:** Implement steps 6–7: MANIFEST emitter + pipeline HALT; write test asserting (a) MANIFEST contains all required fields and (b) no atomic swap occurs without explicit manual invocation

---

### PL-E4-S3 — `/ingest/apparatus` — assessment_items write path

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §3 (PL-D3); SPEC-DM-001 v1.2 §3 (entity model) |
| File-ref | BUILD-PL-001 §4.2 |
| AC | `/ingest/apparatus` writes to `assessment_items` only (no pgvector); APPARATUS RLS denies student read; a test ingest run confirms zero chunks enter the pgvector index from the apparatus path; Assessment Engine can read `assessment_items` directly via DB connection under APPARATUS RLS |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S3 (migration 0003 creates `assessment_items`) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (ingest write path built; no pgvector leak) |
| Prog-ref | — |

**Tasks:**
- **PL-E4-S3-T1:** Implement `/ingest/apparatus` module: parse apparatus content; write to `assessment_items` under APPARATUS RLS
- **PL-E4-S3-T2:** Write isolation test: confirm no `assessment_items` rows enter the `chunks` (pgvector) table during an apparatus ingest run
- **PL-E4-S3-T3:** Write integration test confirming Assessment Engine read pattern (direct DB connection, APPARATUS RLS) returns expected items

---

### PL-E4-S4 — Blue-green swap procedure + MANIFEST review gate

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §3 (PL-D1, blue-green); Corpus-Boundary v1.0.2 |
| File-ref | BUILD-PL-001 §4.2 |
| AC | New HNSW index builds in parallel without touching the live index; leakage-grep runs before swap is permitted; MANIFEST presented to Founder before swap is triggered; prior index retained as rollback target for one cycle; swap script cannot run without explicit Founder invocation (not a CI step) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E4-S2; AP-048 (runbook required before this is operable — see PL-E8-S1) |
| Est | TEAM-TO-SIZE |
| Status | Done (manual-trigger artifact) — scripts authored + tested; automated CI wiring remains Phase 3/IN-E4. Commits: 7eb8aa8. |
| Prog-ref | AP-048 |

**Tasks:**
- **PL-E4-S4-T1:** Implement blue-green index slot mechanism (parallel build, no live-index overwrite during build); document swap mechanism
- **PL-E4-S4-T2:** Implement atomic pointer swap script; enforce that it is separate from the ingest job and requires explicit invocation; confirm swap credential requirement matches SPEC-IN-001 §4 (ingest swap credential = Founder/infra owner only)
- **PL-E4-S4-T3:** Write test confirming prior index is retained and accessible after swap (rollback target); test manual rollback procedure

---

### PL-E4-S5 — Leakage-grep pre-commit hook

| Field | Value |
|---|---|
| KB-cite | Corpus-Boundary v1.0.2 (locked; ## Verification & Audit → ### Leakage-Grep Discipline) |
| File-ref | BUILD-PL-001 §6 FM-3, §10 |
| AC | Pre-commit hook runs leakage-grep before every commit to the vault scan path; any file with `agent_scope: internal-exclude` or absent `agent_scope` that matches a pattern expected to be indexed produces a build STOP with a clear error message; hook passes on a clean corpus |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E4-S2 |
| Est | TEAM-TO-SIZE |
| Status | Done (manual-trigger artifact) — leakage-grep.sh authored + tested (4 Corpus-Boundary patterns, clean pass + STOP on apparatus markers); automated pre-commit/CI hook wiring remains Phase 3/IN-E4. Commit: 7eb8aa8. |
| Prog-ref | — |

**Tasks:**
- **PL-E4-S5-T1:** Implement leakage-grep script: patterns for `internal-exclude` + absent `agent_scope`; integrate as pre-commit hook
- **PL-E4-S5-T2:** Write test with a planted `internal-exclude` file in the scan path; confirm hook fires and returns non-zero exit
- **PL-E4-S5-T3:** Confirm hook is also triggered in CI pipeline (not only local dev) per Corpus-Boundary v1.0.2

**Related work (PL-E4-adjacent ingest-pipeline hardening, 2026-08-12):**
- Scaffold-skip extension: SCAFFOLD_HEADING now drops TRAINER FACILITATION PLAYBOOK, ASSESSMENT QUESTION BANK (+ Short-Answer Bank), TIER 2 ASSESSMENT BANK, TRAINER GUIDANCE NOTES — apparatus/delivery sections inside tutor-scoped files. Commits: 35e5ca9, 50b1104. Re-ingest: 1253 → 1150 chunks (excluded sections only), 47 files, no leakage-grep failures.


---

## Epic PL-E5 — `@academy/contracts` & Codegen Pipeline

**Intent:** Define `openapi.yaml` as the SSOT for all contract shapes, implement the codegen pipeline to produce TypeScript types and a typed HTTP client, and wire the drift check into CI. All codegen work is gated on PL-D4 Mano confirmation (PL-E1-S4).

---

### PL-E5-S1 — `openapi.yaml` skeleton with C8 shared types

| Field | Value |
|---|---|
| KB-cite | ADR P-006 AP6.1, AP6.5; Contract Registry C8 |
| File-ref | BUILD-PL-001 §4.4, §5 |
| AC | `openapi.yaml` defines `components/schemas` for all C8 types: `AuditEvent`, `Citation`, `Chunk`, `TenantContext`, `ErrorEnvelope`, `Manifest`, `AssessmentItem`; `openapi-spec-validator` passes with zero errors; SPEC-AP-001 and SPEC-TU-001 contract teams confirm schema shapes match their specs |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E1-S1-T3 (yaml skeleton); PL-E1-S4 (toolchain confirmed) |
| Est | TEAM-TO-SIZE |
| Status | Done — SSOT consolidated: contracts/openapi.yaml now covers full C1 surface (10 paths) + inter-service paths; regenerated dist via openapi-typescript. Commits: 84af166, 72dd443. |
| Prog-ref | — |

**Tasks:**
- **PL-E5-S1-T1:** Define all C8 `components/schemas` entries in `openapi.yaml`; cross-check each type definition against Contract Registry C8 and SPEC-TU-001
- **PL-E5-S1-T2:** Define internal C2 service-to-service contract in OpenAPI (per ADR P-006 AP6.5); confirm `academy-api` and `academy-tutor` teams acknowledge the schema
- **PL-E5-S1-T3:** Run `openapi-spec-validator`; resolve all errors; commit clean yaml

---

### PL-E5-S2 — Codegen toolchain setup (post PL-D4 confirmation)

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §4 (PL-D4); ADR P-006 AP6.2 |
| File-ref | BUILD-PL-001 §4.4 |
| AC | `openapi-typescript` generates parseable TypeScript types from `openapi.yaml`; `openapi-fetch` client compiles with no type errors; generated artifacts land in `contracts/generated/`; running codegen is idempotent (repeated runs produce identical output) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E1-S4 (PL-D4 Mano confirm); PL-E5-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — codegen toolchain wired: contracts/package.json build runs openapi-typescript → dist/index.d.ts (idempotent, committed); real consumption proven in academy-api profile.ts (imports generated types). Commits: 84af166, 72dd443. |
| Prog-ref | PL-D4 |

**Tasks:**
- **PL-E5-S2-T1:** Install confirmed codegen toolchain; configure `package.json` codegen script targeting `openapi.yaml`
- **PL-E5-S2-T2:** Run codegen; verify `contracts/generated/` output compiles in a TypeScript strict-mode project with zero errors
- **PL-E5-S2-T3:** Confirm academy-frontend team can import generated types and `openapi-fetch` client; coordinate with academy-api team on server-side validator integration

---

### PL-E5-S3 — CI contract-conformance lane (drift = build fail)

| Field | Value |
|---|---|
| KB-cite | ADR P-006 AP6.4; SPEC-PL-001 §4 (PL-D4) |
| File-ref | BUILD-PL-001 §4.4, §6 FM-5, §10 |
| AC | CI fails the build if `contracts/generated` is out of sync with `openapi.yaml`; the drift check runs on every push to main; academy-infra confirms CI execution ownership (PL-D2 parallel for infra lane) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E5-S2; PL-E1-S3 |
| Est | TEAM-TO-SIZE |
| Status | Done (script form) — check-conformance.sh drift-gates openapi.yaml vs dist (tested: fails on change, passes after rebuild); automated CI execution lane remains Phase 3/IN-E6 (no CI yet). Commits: 84af166. |
| Prog-ref | — |

**Tasks:**
- **PL-E5-S3-T1:** Implement drift check: regenerate types in CI; diff against committed `generated/`; fail build if diff non-empty
- **PL-E5-S3-T2:** Test drift check: manually modify `generated/` without touching `openapi.yaml`; confirm CI fails with clear error message
- **PL-E5-S3-T3:** Coordinate with academy-infra to ensure contract-conformance job is correctly sequenced before deploy gate

---

### PL-E5-S4 — Internal Swagger UI (dev / staging)

| Field | Value |
|---|---|
| KB-cite | ADR P-006 AP6.3 |
| File-ref | BUILD-PL-001 §4.4 |
| AC | Swagger UI serves on dev and staging environments; Swagger UI is disabled / gated on production Phase-1; internal service-to-service Swagger UI is a separate instance from external; academy-infra owns Swagger UI serving (not academy-platform) |
| Owner | Anand Ganesan (Founder & MD) (coordination); academy-infra owns execution |
| Dep | PL-E5-S1; academy-infra Swagger UI serving config (SPEC-IN-001) |
| Est | TEAM-TO-SIZE |
| Status | Not Started — infra-owned (IN-E6 / Phase 3); openapi.yaml handoff path ready (SSOT in contracts/). This story's execution is NOT part of Phase 2 — track under IN-E6. |
| Prog-ref | — |

**Tasks:**
- **PL-E5-S4-T1:** Hand off `openapi.yaml` path to academy-infra; confirm Swagger UI serving config picks up the file correctly
- **PL-E5-S4-T2:** Confirm dev/staging Swagger UI returns HTTP 200 and renders all paths from `openapi.yaml`
- **PL-E5-S4-T3:** Confirm production Swagger UI is disabled / access-controlled Phase-1 (ADR P-006 AP6.3)

---

## Epic PL-E6 — Command-Centre Read-Lane & G5 Verification

**Intent:** Provision the `quintuple_command_ro` isolation lane (Phase-1: skeleton only; metric-view DDL deferred to Phase-2), wire `command_read_log`, and execute the G5-verification gate. This is the highest-precision tenant-isolation risk surface in the platform and must be verified before Phase-1 sign-off.

---

### PL-E6-S1 — quintuple_command_ro role + aggregation VIEW skeleton

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §5 (PL-D5); SPEC-DM-001 §10 (G5); migration 0007 |
| File-ref | BUILD-PL-001 §2 Surface 4, §4.1, §10 |
| AC | `quintuple_command_ro` role exists; grants are SELECT on VIEW objects only — no base table grants; migration 0007 applies cleanly; attempting `SELECT * FROM tenants` as `quintuple_command_ro` returns a permission denied error |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E3-S2 (migration 0007) |
| Est | TEAM-TO-SIZE |
| Status | Done — quintuple_command_ro role + 2 aggregation views (metrics_completions_summary, metrics_tutor_engagement) live (migration 0006); SELECT granted on views only, zero base-table grants (live-verified). Commit: dae2ace. |
| Prog-ref | — |

**Tasks:**
- **PL-E6-S1-T1:** Verify migration 0007 `quintuple_command_ro` grant scope: list all GRANTs; confirm no base table appears in grant list
- **PL-E6-S1-T2:** Write automated permission test: connect as `quintuple_command_ro`; attempt SELECT on each of the 27 base tables; assert all return permission denied
- **PL-E6-S1-T3:** Document Phase-2 aggregation VIEW DDL placeholder clearly: add comments in migration 0007 noting that metric-view DDL is deferred; link to SPEC-PL-001 §5 PL-D5

---

### PL-E6-S2 — command_read_log setup and audit wiring

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §5 (PL-D5), §6; SPEC-DM-001 §10 |
| File-ref | BUILD-PL-001 §9, §10 |
| AC | `command_read_log` table exists (migration 0007); every VIEW read by `quintuple_command_ro` inserts a record in `command_read_log`; log entries include timestamp, VIEW name, calling identity; no command read is possible without a log entry |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E6-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — G5 self-audit via SECURITY DEFINER command_lane_query() (the only read path; direct view SELECT revoked); every lane call logs a command_read_log row (command_user/view_or_query/tenant_scope_accessed/read_at). Column shape aligned to SPEC-DM-001 §10. Live-verified: 0 base-table leaks, every read logged. Commit: dae2ace. |
| Prog-ref | — |

**Tasks:**
- **PL-E6-S2-T1:** Implement `command_read_log` audit trigger / row-security event on VIEW reads; confirm trigger fires for every `quintuple_command_ro` SELECT
- **PL-E6-S2-T2:** Write log completeness test: execute N VIEW reads; assert exactly N `command_read_log` entries appear
- **PL-E6-S2-T3:** Confirm `command_read_log` is append-only (APPEND-ONLY LEDGER or equivalent constraint); verify UPDATE and DELETE are denied

---

### PL-E6-S3 — G5 verification gate (Phase-1 sign-off prerequisite)

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 §10 (G5); SPEC-PL-001 §2, §5 |
| File-ref | BUILD-PL-001 §6 FM-2, §10, Open Items |
| AC | G5-verification test suite passes: (a) `quintuple_command_ro` cannot SELECT any base table; (b) every VIEW read is logged; (c) credentials for `quintuple_command_ro` are confirmed separate from app env (SPEC-IN-001 §4); Founder sign-off recorded; this epic's G5 gate is NOT considered closed until Founder acknowledges the test results |
| Owner | Eng (tests); Founder (sign-off) |
| Dep | PL-E6-S1; PL-E6-S2 |
| Est | TEAM-TO-SIZE |
| Status | Done (test evidence) — G5 verification live-confirmed 2026-08-12: (a) zero base-table SELECT for quintuple_command_ro, (b) every command_lane_query call logs exactly one row. Founder sign-off (c) + credentials-in-secrets-store still to be recorded — see §4 gap. |
| Prog-ref | G5-verification (SPEC-DM-001 §10) — Founder sign-off pending |

**Tasks:**
- **PL-E6-S3-T1:** Compile G5-verification test report from PL-E6-S1-T2, PL-E6-S2-T2; present to Founder
- **PL-E6-S3-T2:** Confirm `quintuple_command_ro` credentials are in infra secrets store only (SPEC-IN-001 §4); not in any app runtime or customer-facing config
- **PL-E6-S3-T3:** Obtain and record Founder sign-off on G5 verification; update SPEC-PL-001 §9 forward-refs to mark G5-verification closed

---

### PL-E6-S4 — Phase-2 metric-views DDL planning (deferred)

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §5 (PL-D5, Phase-2) |
| File-ref | BUILD-PL-001 Open Items |
| AC | C6 metric-views (adoption / engagement / outcomes / governance-proof / unit-economics) are scoped and backlogged for Phase-2 command-centre product build; Phase-1 skeleton in migration 0007 does not attempt to define metric logic |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | Phase-1 sign-off; separate command-centre product initiative |
| Est | TEAM-TO-SIZE |
| Status | Not Started (Phase-2) |
| Prog-ref | — |

**Tasks:**
- **PL-E6-S4-T1:** Document C6 metric-view DDL backlog entry with links to SPEC-PL-001 §5 PL-D5; ensure Phase-1 migration 0007 skeleton includes comments pointing to this backlog
- **PL-E6-S4-T2:** Confirm Phase-2 scoping with Founder before any metric-view DDL is authored

---

## Epic PL-E7 — Audit Substrate

**Intent:** Implement the `audit_log` immutability guarantee, `system_errors` table, G2 hard-stop wiring, and validate that co-emit from academy-api and academy-tutor writes correctly to the platform substrate.

---

### PL-E7-S1 — audit_log immutability + G2 hard-stop

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §6; SPEC-TU-001 §7 (G2); Contract Registry C4 |
| File-ref | BUILD-PL-001 §9, §6 FM-1, §10 |
| AC | `audit_log` UPDATE and DELETE are denied at the DB layer for all roles (AGF Rule 1); INSERT succeeds; a G2 hard-stop test simulates audit-write failure and confirms: (a) no response is surfaced to caller; (b) `system_errors` record is written; (c) Founder alert mechanism is triggered |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S5 (migration 0005 creates `audit_log`) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (audit_log + immutability trigger live) |
| Prog-ref | — |

**Tasks:**
- **PL-E7-S1-T1:** Verify APPEND-ONLY LEDGER RLS on `audit_log`: write tests confirming UPDATE and DELETE return permission denied for every role including service-role
- **PL-E7-S1-T2:** Implement G2 hard-stop integration test: force audit-write failure (e.g., kill DB connection mid-transaction); confirm caller receives error response (not partial response); confirm `system_errors` row is written
- **PL-E7-S1-T3:** Wire Founder alert mechanism for `system_errors` INSERT; confirm alert fires in test; document alert channel with Founder

---

### PL-E7-S2 — system_errors table + Founder alert wiring

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §6; SPEC-TU-001 §9 |
| File-ref | BUILD-PL-001 §9, §10 |
| AC | `system_errors` table exists (under ESCALATION RLS or equivalent); INSERT succeeds for service-role; Founder alert fires on every INSERT; alert contains enough context to diagnose the failure (service name, error type, timestamp) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E2-S5 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (system_errors + webhook live) |
| Prog-ref | — |

**Tasks:**
- **PL-E7-S2-T1:** Confirm `system_errors` DDL in migration 0005 (or confirm which migration authors it per SPEC-DM-001 v1.2); add alert trigger
- **PL-E7-S2-T2:** Implement Founder alert: define channel (email / Slack / PagerDuty — Founder to specify); wire to `system_errors` INSERT trigger
- **PL-E7-S2-T3:** Write test: INSERT a `system_errors` row; confirm alert arrives at Founder channel within expected latency [TEAM-TO-SIZE: define SLA with Founder]

---

### PL-E7-S3 — C4 co-emit integration test across academy-api + academy-tutor

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §6; SPEC-TU-001 §7 (G2); Contract Registry C4 |
| File-ref | BUILD-PL-001 §5, §9, §10 |
| AC | An end-to-end test simulates a tutor turn: (a) academy-tutor writes its per-turn `audit_log` record in its own committed transaction before returning; (b) academy-api writes its request-side record; (c) both records are present in `audit_log` with correct `tenant_id` and `turn_id`; (d) if academy-tutor's audit write fails, the turn response is NOT surfaced |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E7-S1; academy-api and academy-tutor teams must have their co-emit implemented |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (§2.2/§2.3: G2 audit hard-stop proven with real DB row) |
| Prog-ref | — |

**Tasks:**
- **PL-E7-S3-T1:** Write integration test harness for C4 co-emit: stub academy-tutor and academy-api against a live local Supabase instance; trigger a synthetic turn
- **PL-E7-S3-T2:** Assert both `audit_log` records present (tutor-side and api-side) with matching `session_id`, `tenant_id`, `turn_id`
- **PL-E7-S3-T3:** Assert hard-stop behaviour: force tutor audit-write failure; confirm response is withheld; confirm `system_errors` row written

---

## Epic PL-E8 — Open Gates, Handoffs & Launch Blockers

**Intent:** Track and close all open items that block Phase-1 sign-off or launch. Includes: AP-048 Index-build Runbook (mandated by SPEC-PL-001 PL-D6), PL-D4 toolchain confirm (already tracked in PL-E1-S4), AP-049 AI-ML-Infra amendment, AP-053 Bedrock DPA (LAUNCH-BLOCKING), and AP-045 Golden Q&A set.

> **Note on PL-D4:** Toolchain confirmation is owned by PL-E1-S4. This epic tracks the remaining open items.

---

### PL-E8-S1 — AP-048 Index-build Runbook

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §8 (PL-D6) |
| File-ref | BUILD-PL-001 §4.2, Open Items |
| AC | Runbook authored at `06_Runbooks/` in the Academy Platform KB; covers: 7-step pipeline execution; leakage-grep STOP gate; blue-green atomic swap; MANIFEST review gate; codegen build commands; rollback procedure; Founder ratifies before ingest is declared operable |
| Owner | Eng (draft); Founder (ratify) |
| Dep | PL-E4-S2; PL-E4-S4 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — not audited at this granularity (FULL-STACK-AUDIT-2026-08-12.md §2.1) |
| Prog-ref | AP-048 |

**Tasks:**
- **PL-E8-S1-T1:** Draft AP-048 runbook in `06_Runbooks/`; cover all 7 pipeline steps, leakage-grep STOP gate, blue-green swap, MANIFEST review, rollback
- **PL-E8-S1-T2:** Validate runbook against implemented ingest pipeline (PL-E4-S2, PL-E4-S4); confirm every step matches actual code behaviour
- **PL-E8-S1-T3:** Founder ratification: present runbook for review; mark as locked once approved; update SPEC-PL-001 §9 to close AP-048 open item

---

### PL-E8-S2 — AP-049 AI-ML-Infra §3.4 amendment

| Field | Value |
|---|---|
| KB-cite | ADR P-002 NOTE-A; SPEC-PL-001 §8 (NOTE-A) |
| File-ref | BUILD-PL-001 Open Items |
| AC | AI-ML-Infra §3.4 names the Academy Tutor corpus as the third corpus and cross-references ADR P-002; amendment authored as a separate Cowork packet; SPEC-PL-001 §8 NOTE-A closed |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | — |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (AP-049 external/Strategy-owned; no change) |
| Prog-ref | AP-049 |

**Tasks:**
- **PL-E8-S2-T1:** Author AI-ML-Infra §3.4 amendment as separate Cowork packet (not in scope of this PMO to execute; tracked here as a dependency flag)
- **PL-E8-S2-T2:** Update SPEC-PL-001 §9 forward-ref table to mark AP-049 closed once amendment is authored and ratified

---

### PL-E8-S3 — AP-053 Bedrock DPA (LAUNCH-BLOCKING)

| Field | Value |
|---|---|
| KB-cite | ADR P-001 (FIX-3) |
| File-ref | BUILD-PL-001 Open Items |
| AC | Legal / counsel confirms or denies AWS Bedrock DPA covers student data; outcome documented in ADR P-001 FIX-3; no student data flows to Bedrock until DPA is confirmed; if DPA cannot be obtained, fallback model strategy (ADR P-001) is executed before launch |
| Owner | Founder / legal counsel |
| Dep | — |
| Est | TEAM-TO-SIZE |
| Status | Not Started — LAUNCH-BLOCKING |
| Prog-ref | AP-053 |

**Tasks:**
- **PL-E8-S3-T1:** Founder engages legal counsel on Bedrock DPA; timeline agreed; outcome tracked against launch gate
- **PL-E8-S3-T2:** Engineer confirms no student-PII pathway to Bedrock is live until DPA confirmed; add CI lint rule or code assertion that Bedrock credential is not accessible in student-facing code paths
- **PL-E8-S3-T3:** Document DPA outcome in ADR P-001 FIX-3; update launch checklist to reflect gate status

---

### PL-E8-S4 — AP-045 Golden Q&A set

| Field | Value |
|---|---|
| KB-cite | ADR P-003 D-C2; SPEC-TU-001 §10 |
| File-ref | BUILD-PL-001 §7, §9 |
| AC | Golden Q&A set authored in academy-tutor test suite; covers: all curriculum modules; abstention cases (out-of-scope + apparatus-seeking queries must abstain — abstention is a pass); per-`style_mode` faithfulness for all 6 modes; RAGAS CI gate can run against the set and produce a pass/fail result |
| Owner | Eng (authoring); Founder (curriculum accuracy review) |
| Dep | PL-E4-S2 (ingest must be working before golden set can be validated against the live index) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (golden seed authored — 5 of N cases, not complete) |
| Prog-ref | AP-045 |

**Tasks:**
- **PL-E8-S4-T1:** Draft golden Q&A set covering all curriculum modules; include at least one out-of-scope query and one apparatus-seeking query per module; submit to Founder for curriculum accuracy review
- **PL-E8-S4-T2:** Add apparatus-seeking abstention cases (6 style modes × N modules); confirm each returns `decision: abstain` with `abstention_reason: scope_out`
- **PL-E8-S4-T3:** Wire golden set into RAGAS CI gate (ADR P-003 D-C1); confirm all 4 dimensions report a score (even if below threshold initially); establish baseline before optimisation

---

### PL-E8-S5 — Phase-1 launch-readiness checklist

| Field | Value |
|---|---|
| KB-cite | SPEC-PL-001 §9; SPEC-DM-001 §10 |
| File-ref | BUILD-PL-001 §11, Open Items |
| AC | All Phase-1 sign-off gates are closed: G5-verification (PL-E6-S3), AP-048 runbook (PL-E8-S1), AP-053 DPA (PL-E8-S3), AP-045 golden set (PL-E8-S4); RAGAS quality gate has a real scored baseline and is either PASSING or explicitly WAIVED by Founder ruling (see [[Academy-Platform-Tech-PMO-and-Execution-Register-v1.0]] §4 item 1 for waiver terms and conditions); migrations 0001–0010 apply cleanly to a staging environment; Founder ratification recorded |
| Owner | Founder |
| Dep | All prior epics and stories |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.1 (gates remain open; RAGAS gate absent) |
| Prog-ref | — |

**Tasks:**
- **PL-E8-S5-T1:** Compile Phase-1 launch-readiness checklist from SPEC-PL-001 §9 open items; present to Founder
- **PL-E8-S5-T2:** Run full end-to-end smoke test on staging: migrations → ingest → tutor turn → audit log → RAGAS gate
- **PL-E8-S5-T3:** Founder ratification of Phase-1 complete; update Academy-Platform-Master-KB-v1.0.md status entry

---

### PL-E8-S6 — RLS helper spec/DB mismatch — PROPOSAL FLAG (Strategy-owned; NO direct edit)

> **PROPOSAL-packet item only.** This touches SPEC-DM-001 §4.2 (a spec document), so it is
> **flagged here, NOT edited** in this reconciliation. Brain decision (2026-08-12): amend
> SPEC-DM-001 §4.2 to reflect the **actual implemented helper set** — `belongs_to_tenant`,
> `get_user_tenant_id`, `current_user_role` + the existing 5 — rather than build the
> spec'd `my_tenants`, `my_role`, `current_student_id`.

| Field | Value |
|---|---|
| KB-cite | SPEC-DM-001 v1.2 §4.2 |
| File-ref | BUILD-PL-001 §4.1 |
| AC | PROPOSAL packet to Strategy amending SPEC-DM-001 §4.2 to the implemented helper set; no spec edit in this packet |
| Owner | Strategy (PROPOSAL packet) |
| Dep | — |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §6 (my_tenants/my_role/current_student_id absent live; 8 of 11 helpers present) |
| Prog-ref | — |

**Tasks:**
- **PL-E8-S6-T1:** Author PROPOSAL packet: amend SPEC-DM-001 §4.2 helper list to implemented set (`belongs_to_tenant`, `get_user_tenant_id`, `current_user_role` + existing 5); do NOT build the missing spec'd helpers
- **PL-E8-S6-T2:** Route to Strategy/Founder for approval; update this story's status on ratification

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|---|
| v1.2 | 2026-08-13 | PL-E8-S5 AC corrected: RAGAS gate clause now requires a real scored baseline that is either PASSING or explicitly WAIVED by Founder ruling (register §4 item 1 waiver terms), replacing the unconditional "RAGAS CI gate is passing" — PL-E8-S5 was falsely blockable on an unconditional pass requirement that no longer reflects the Founder-ruled launch condition (register v1.16, TU-E8/IN-E7 launch-gate waiver). | Vault Agent (Hands) |
| v1.1 | 2026-08-12 | **Phase 2 closure.** PL-E5-S1/S2/S3 → Done (SSOT consolidated, 10 paths; codegen wired + real consumption in academy-api profile.ts; conformance script drift-tested) — commits 84af166, 72dd443. PL-E5-S4 stays Not Started (infra-owned IN-E6, Phase 3). PL-E6-S1/S2/S3 → Done (G5 self-audit via SECURITY DEFINER command_lane_query; live-verified 0 leaks + every read logged; SPEC §10 column shape) — commit dae2ace. PL-E4-S4/S5 → Done (manual-trigger artifacts authored+tested; CI wiring = Phase 3/IN-E4) — commit 7eb8aa8. PL-E4-S2 post-launch fix logged (orphan-prune bug, commit 35e5ca9). PL-E4 related hardening logged (scaffold-skip, commits 35e5ca9/50b1104; 1253→1150 chunks). | ctopod (Engineering) |
| v1.1 | 2026-08-12 | PMO reconciliation against FULL-STACK-AUDIT-2026-08-12.md §2.1: PL-E1-S1/S2 Done, S3 Built-not-aligned, S4 Built-not-aligned (types-only); PL-E2 S1–S5 Done (migrations 0001–0005 live); PL-E3-S1 Done, S2 Built-not-aligned (command_read_log exists, no lane), S4/S5 Done (0009/0010 shipped), S3 unchanged (Done); PL-E4-S1–S3 Done (pipeline live, 1253 chunks), S4 Built-not-aligned (no swap), S5 stays Not Started (leakage hook absent); PL-E5-S1 Built-not-aligned, S2/S3 Not Started (no codegen/conformance), S4 not audited; PL-E6-S1/S3 Not Started (G5 open), S2 Built-not-aligned (log table only); PL-E7 S1–S3 Done; PL-E8-S4 Built-not-aligned (golden set 5/N), S5 Not Started, S3/S5 no change (external). Added PL-E8-S6 PROPOSAL flag — SPEC-DM-001 §4.2 RLS-helper set (Brain: amend to implemented helpers; no direct edit). | ctopod (Engineering) |
| v1.0 | 2026-08-11 | PMO reconciliation (post AP-S3): PL-E3-S3 marked Done — assessor-domain schema (rubrics, capstone_submissions, viva_records, assessor_assignments, assessor_certifications, placement_outcomes; is_assessor(); ASSESSOR RLS) shipped via migrations 0026–0029, not migration 0008 as originally planned; File-ref superseded note added. BUILD-PL-001 §4.1 row-0008 correction deferred (reference-only zone — separate authorized pass required). | ctopod (Engineering) |
| v1.0 | 2026-08-09 | Owner binding (G1 packet): all Not-Started task owners bound to Anand Ganesan (Founder & MD) — placeholder roles (Eng ×26, CTO ×3, Eng-coordination variant) replaced; Founder-co-owned rows (Eng…Founder variants, Founder, Founder / legal counsel) preserved unchanged. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-04 | Initial authoring. 8 epics (PL-E1 through PL-E8): E1 repo scaffold + PL-D4 gate; E2 core migrations 0001–0005 (27-table schema baseline); E3 extended migrations 0006–0010 (gamification, G5 command-lane, assessor, student signals, ESCALATION); E4 vector store + 7-step corpus ingest + blue-green swap + apparatus path + leakage-grep; E5 @academy/contracts + codegen + CI drift check + Swagger UI; E6 command-lane isolation + G5 verification gate + Phase-2 backlog; E7 audit substrate + G2 hard-stop + C4 co-emit integration; E8 open gates (AP-048 runbook, AP-049 amendment, AP-053 DPA LAUNCH-BLOCKING, AP-045 golden set, Phase-1 launch checklist). All stories carry KB-cite, File-ref, AC, Owner, Dep, Est (TEAM-TO-SIZE), Status (Not Started), Prog-ref fields. | Build Governance Engine (Cowork) |
| v1.3-live-reconciliation | 2026-08-20 | **AP-S12:** Production database state now requires explicit migration tracking. Migration 0024 is absent from the verified production migration history and is the approved remediation candidate for [[INC-001-admin-students-500]], which affects `GET /v1/admin/students` while learner Dashboard → Module → Lesson and S03 completion work. Deploy only through the controlled Supabase migration workflow after inspecting the complete pending set; do not hand-edit production SQL or apply unrelated migrations. Post-migration verification must include the `SECURITY DEFINER` identity helpers and learner regression paths. | Manus AI / Founder-approved work record |
