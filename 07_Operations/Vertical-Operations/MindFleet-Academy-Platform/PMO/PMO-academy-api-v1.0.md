---
title: "PMO — Academy API (academy-api) Story Register"
type: pmo-story-register
status: living
version: v1.2
last_updated: 2026-08-15
owner: "Anand Ganesan"
classification: internal
agent_scope: internal-exclude
related:
  - "[[BUILD-AP-001-academy-api-v1.0]]"
  - "[[SPEC-AP-001-Academy-Platform-API-Backend-Spec-v1.0]]"
  - "[[SPEC-AE-001-Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[ADR-P-005-Assessment-Integrity-Model-v1.0]]"
  - "[[SPEC-DM-001-Academy-Platform-Data-Model-v1.2]]"
  - "[[ADR-P-006-API-Contract-Discipline-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
  - "[[PMO-academy-tutor-v1.0]]"
  - "[[AP-S8-Blocker-and-Screen-Tracker]]"
vault_path: "07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/PMO-academy-api-v1.0.md"
tags:
  - pmo
  - story-register
  - academy-api
  - backend
---

# PMO — Academy API (academy-api) Story Register

> Story IDs follow the scheme `AP-E{n}-S{m}`. The prefix `AP-E` distinguishes
> platform epic IDs from programme-level AP-0xx IDs (AP-045, AP-053, etc.),
> which appear only in the **Prog-ref** column.
>
> **Est** column: `TEAM-TO-SIZE` — the engineering team sizes each story before
> sprint assignment. Estimates are not pre-filled to avoid false precision.
>
> Governance PMO: [[Operations-and-PMO-Blueprint-v1.0]]

---

## AP-E1 — Foundation & C9 Auth Middleware

Source: SPEC-AP-001 §4 Auth/Tenant Enforcement (C9); SPEC-DM-001 v1.2 §4

### AP-E1-S1 — Repo scaffold + TypeScript setup

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §1 Scope & Placement |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Repo `academy-api` created; TypeScript compiles clean; openapi.yaml integration point wired (PL-E5-S1 upstream); `supabase/migrations/` directory present for SPEC-DM-001 v1.2 §7 migrations |
| Owner | Mano |
| Dep | PL-E5-S1 (openapi.yaml skeleton) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 |
| Prog-ref | — |

### AP-E1-S2 — C9 middleware: JWT RS256 verification

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Auth/Tenant Enforcement (C9) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Every inbound request passes through `auth.ts` middleware; RS256 JWT verified against Supabase Auth issuer; invalid or missing JWT → 401; no route handler executes on auth failure |
| Owner | Mano |
| Dep | AP-E1-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (auth middleware all routes) |
| Prog-ref | — |

### AP-E1-S3 — C9 middleware: RLS context injection

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Auth/Tenant Enforcement (C9); SPEC-DM-001 v1.2 §4 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | On valid JWT: `set_config('app.tenant_id', ...)` and `set_config('app.user_id', ...)` executed before any DB query; RLS policies enforce tenant isolation automatically; no service-role bypass in production read paths |
| Owner | Mano |
| Dep | AP-E1-S2; SPEC-DM-001 v1.2 §7 migrations applied |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (RLS injection live) |
| Prog-ref | — |

### AP-E1-S4 — C9 integration test suite

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Auth/Tenant Enforcement (C9); SPEC-DM-001 v1.2 §4 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Test 1: unauthenticated request → 401, no DB query; Test 2: valid JWT → RLS context set, query returns correct tenant data; Test 3: tenant A JWT cannot read tenant B records; all tests green |
| Owner | Mano |
| Dep | AP-E1-S3 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 |
| Prog-ref | — |

---

## AP-E2 — G1 Scoped-JWT Mint

Source: SPEC-AP-001 §4 Scoped-JWT Mint (G1)

### AP-E2-S1 — G1 JWT mint service

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Scoped-JWT Mint (G1) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `jwt-mint.ts` service issues JWT with: TTL=5 min; scope claim=`retrieval-read-only`; claims include `tenant_id` and `auth.uid()`; minting is in-process (≤10 ms p95); mint failure → exception propagated (caller returns 500) |
| Owner | Mano |
| Dep | AP-E1-S3 (auth context available) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (JwtSigningService retrieval:read, 5m) |
| Prog-ref | — |

### AP-E2-S2 — G1 JWT unit tests

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Scoped-JWT Mint (G1) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Tests cover: correct TTL (assert exp − iat = 300s); scope=`retrieval-read-only` present; `tenant_id` + `auth.uid()` in claims; expired token rejected on decode; wrong scope rejected; all unit tests green |
| Owner | Mano |
| Dep | AP-E2-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 |
| Prog-ref | — |

### AP-E2-S3 — G1 ↔ TU-E3 integration test

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Scoped-JWT Mint (G1); SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `academy-tutor` (TU-E3 deployed) accepts G1 JWT minted by AP-E2-S1; rejects expired G1 JWT; rejects G1 JWT with wrong scope; integration test green |
| Owner | Mano |
| Dep | AP-E2-S1; TU-E3-S1 deployed |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 |
| Prog-ref | — |

---

## AP-E3 — Core CRUD APIs

Source: SPEC-AP-001 §3 Endpoint Surface (Onboarding & Profile; Enrollment; Curriculum; Progress & Mastery; Gamification)

### AP-E3-S1 — Onboarding & Profile endpoints

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §3 Endpoint Surface — Onboarding & Profile |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `/v1/users/*` endpoints (registration, profile read, profile update) deployed; C9 enforced; SPEC-DM-001 v1.2 §3 entity model schema respected; RLS isolation passes |
| Owner | Mano |
| Dep | AP-E1-S4; openapi types from PL-E5-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 |
| Prog-ref | — |

### AP-E3-S2 — Enrollment endpoints

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §3 Endpoint Surface — Enrollment |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `/v1/enrollments/*` endpoints deployed; program enrollment + cohort placement flows functional; C9 enforced; RLS isolation passes |
| Owner | Mano |
| Dep | AP-E1-S4; AP-E3-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 |
| Prog-ref | — |

### AP-E3-S3 — Curriculum read endpoints

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §3 Endpoint Surface — Curriculum |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `/v1/curriculum/*` read endpoints deployed; module + chapter content gated by enrollment status; C9 RLS enforces tenant isolation; no write path (curriculum is ops-authored) |
| Owner | Mano |
| Dep | AP-E1-S4; AP-E3-S2 (enrollment gating) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 |
| Prog-ref | — |

### AP-E3-S4 — Progress & Mastery endpoints

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §3 Endpoint Surface — Progress & Mastery; SPEC-AE-001 §4 Formative Path — Invariant; AE-D2 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `/v1/progress/*` endpoints deployed; attempts are append-only (AE-D2 — no update/delete on attempt records); mastery state derived, not stored directly; RLS enforced |
| Owner | Mano |
| Dep | AP-E1-S4; AP-E3-S3 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2; AP-S8 addenda shipped (module-progress endpoint, retry-422 idempotency) |
| Prog-ref | — |

**AP-S8 addenda (2026-08-15):**
- **AP-E3-S4-T-AP-S8-1:** `GET /v1/module-progress` shipped — the `module_progress` view is no longer unexposed; RLS-isolation verified live with two real students (commit `844d86f`). Cross-post from [[AP-S8-Blocker-and-Screen-Tracker]] #4 (closed AP-S8).
- **AP-E3-S4-T-AP-S8-2:** `ProgressRepository.updateProgress` retry-after-fail 422 fixed — root cause: same-state PATCH treated as invalid transition; now an idempotent no-op (commit `c93656c`). Exercised for real in Assessment E2E, not just unit-tested. Cross-post from [[AP-S8-Blocker-and-Screen-Tracker]] #9 (closed AP-S8).

### AP-E3-S5 — Gamification endpoints

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §3 Endpoint Surface — Gamification |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `/v1/gamification/*` endpoints (badges, streaks, leaderboard) deployed; C9 enforced; leaderboard scoped to tenant (no cross-tenant leakage) |
| Owner | Mano |
| Dep | AP-E1-S4; AP-E3-S4 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 |
| Prog-ref | — |

---

## AP-E4 — Assessment Engine Integration (C1)

Source: SPEC-AE-001 §4 Formative Path; §5 Summative Path; §6 Certificate Issuance (Program-Tiered, AE-D3); §7 Finalised C1 Assessment Endpoint Bodies; ADR P-005 Decision

### AP-E4-S1 — C1 relay: formative path

| Field | Value |
|---|---|
| KB-cite | SPEC-AE-001 §4 Formative Path — Delivery (GET /v1/assessments/{moduleId}/items); Submit (POST /v1/assessments/{moduleId}/submit); Result (GET /v1/assessments/{attemptId}/result); Invariant |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Three formative endpoints live: GET items, POST submit, GET result; C1 contract bodies conform to SPEC-AE-001 §7; Invariant enforced (server-side scoring, AE-D1); delivery strips correct_option (AE-D5) |
| Owner | Mano |
| Dep | AP-E1-S4; AP-E3-S4 (attempt records) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (formative/summative/certificate live, adversarially verified) |
| Prog-ref | — |

### AP-E4-S2 — C1 relay: summative path

| Field | Value |
|---|---|
| KB-cite | SPEC-AE-001 §5 Summative Path — Capstone; Assignment; Viva; Resolution; ADR P-005 Decision |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Summative endpoints live: Capstone submission, Assignment, Viva scheduling, Resolution; ADR P-005 Decision: AI-use mandatory-disclosure flag wired in capstone submission payload; proctoring threshold flag [PROPOSED — ADR P-005 Thresholds that would re-open the proctoring decision] |
| Owner | Mano |
| Dep | AP-E4-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done |
| Prog-ref | — |

### AP-E4-S3 — Certificate endpoint (AE-D3 program-tiered)

| Field | Value |
|---|---|
| KB-cite | SPEC-AE-001 §6 Certificate Issuance (Program-Tiered, AE-D3) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `/v1/certificates/*` endpoint live; Foundations tier: formative completion only; Practitioner tier: formative + capstone + viva gate; Builder tier: unreachable — zero live enrollments (AP-S3); gates identically to Practitioner (422 GRADING_INCOMPLETE) rather than 501; forward-compatible with Builder's eventual two-gate scoping — revisit only if Builder activates as a distinct tier; certificate record written to DB on issuance; duplicate issuance idempotent |
| Owner | Mano |
| Dep | AP-E4-S2; AP-E7-S1 (payment gate) |
| Est | TEAM-TO-SIZE |
| Status | Done |
| Prog-ref | — |

### AP-E4-S4 — AE-D5 delivery stripping test

| Field | Value |
|---|---|
| KB-cite | SPEC-AE-001 §9 Out of Scope / Forward Refs; AE-D5 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Automated test: delivery response for all assessment types contains no `correct_option` field, no `canonical_answer` field; SA formative-only canonical_answer reveal path correctly gated (SPEC-AE-001 §4 Formative Path — Invariant; AE-D4) |
| Owner | Mano |
| Dep | AP-E4-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (AE-D5 strip part of verified engine) |
| Prog-ref | — |

### AP-E4-S5 — C1 contract conformance test

| Field | Value |
|---|---|
| KB-cite | SPEC-AE-001 §7 Finalised C1 Assessment Endpoint Bodies (Resolves C1 Open Item); ADR P-006 AP6.4 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | OpenAPI validator runs in CI against SPEC-AE-001 §7 body schemas; all request/response shapes pass; zero schema violations |
| Owner | Mano |
| Dep | AP-E4-S1; PL-E5-S3 (CI contract lane) |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (no OpenAPI conformance lane; see AP-E8-S2) |
| Prog-ref | — |

---

## AP-E5 — Tutor Invocation Relay (C2 / G2 / C4)

Source: SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2); AGF Rule 1 (immutable audit log hard stop)

### AP-E5-S1 — C2 relay handler

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `POST /v1/tutor/turn` handler deployed; mints G1 JWT (AP-E2-S1); forwards request to `academy-tutor` via C2 contract with G1 JWT in Authorization header; receives tutor response; passes to AP-E5-S2 before returning |
| Owner | Mano |
| Dep | AP-E2-S1; AP-E1-S4 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2; AP-E5-S1-T-BUG1 closed |
| Prog-ref | — |

**Tasks:**
- **AP-E5-S1-T-BUG1:** fix relay G3 reason-string mismatch — `relay.ts` GROUNDABLE_ABSTENTIONS = `{no_chunks, low_score, scope_out}` but tutor emits human strings (`"Insufficient evidence: retrieved N chunks..."`, `"Low confidence: max similarity X < threshold 0.7"`), so no escalation row is ever created; ref AUDIT §3.2 (top-10 gap #4). Root cause is shared with AP-E6 and TU-E7 — fix once here, cross-reference there. Second root cause found during live verification (2026-08-12): `escalation_queue` live schema diverges from `EscalationRepository`'s INSERT (`session_id`/`state`/`updated_at` vs live `user_id`/`status`/`reason`) — the reason-code fix alone cannot write a row. Migration 0031 required. **Bug is NOT closed until both halves verified with a real `escalation_queue` row.** **CLOSED 2026-08-12 — migration 0031 applied, RLS policies rebuilt, live-verified: escalation row e0b2e056-9e2f-4809-8cc3-23f157222665 landed for session 95b6f1f1-e1d1-481d-aa79-e03aca6b5004, state=open. Both halves (reason-code fix + schema alignment) confirmed live, not just committed.**

### AP-E5-S2 — G2 audit-before-respond (hard-stop)

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2); AGF Rule 1 (immutable audit log hard stop); PL-E7-S1 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Audit record written to `audit_log` table (PL-E7-S1 substrate) in its own committed transaction BEFORE response is returned; DB write failure → 500 returned, Founder alert fired (PL-E7-S2), no response surfaced; unit test: mock DB failure → confirms 500 + no response returned |
| Owner | Mano |
| Dep | AP-E5-S1; PL-E7-S1 complete |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (G2 audit hard-stop live) |
| Prog-ref | — |

### AP-E5-S3 — C4 co-emit to Langfuse

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | C4 trace emitted to Langfuse after G2 write; trace includes: G1 mint latency span, C2 relay latency span, G2 write latency span; PL-E7-S3 integration test passes |
| Owner | Mano |
| Dep | AP-E5-S2; PL-E7-S3 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (telemetry present in relay; Langfuse infra ARCH-ONLY per §2.4 IN-E5) |
| Prog-ref | — |

### AP-E5-S4 — Full-turn E2E test

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2); SPEC-TU-001 §3 C2 Provider Behaviour — POST /v1/tutor/turn |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | E2E: authed request → C9 middleware → G1 mint → C2 relay to tutor → tutor responds → G2 audit write commits → C4 emitted → response returned; G2 failure path tested; all assertions green |
| Owner | Mano |
| Dep | AP-E5-S3; TU-E2 deployed |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (full C2→G2→C4 chain proven end-to-end) |
| Prog-ref | — |

---

## AP-E6 — Escalation Queue (G3 / C7)

Source: SPEC-AP-001 §4 Escalation Queue (G3); §3 Escalation (C7 / G3)

### AP-E6-S1 — G3 state machine

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Escalation Queue (G3) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `escalation-sm.ts` implements G3 states: `open → assigned → resolved → reopened`; invalid transitions return error; all 6 G3 sub-decisions wired; unit tests cover all valid transitions and all invalid-transition error cases |
| Owner | Mano |
| Dep | AP-E1-S4 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (escalations.ts state machine + queue live) |
| Prog-ref | — |

### AP-E6-S2 — C7 receive endpoint

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §3 Endpoint Surface — Escalation (C7 / G3); SPEC-TU-001 §8 C7 Escalation Emit — TU-D3 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Escalation receive endpoint accepts C7 payload from `academy-tutor` (TU-E7-S1); creates `open` escalation record; student response is never blocked (fire-and-forget on tutor side confirmed); integration test: TU-E7 emits C7 → AP-E6-S2 creates record → state=open |
| Owner | Mano |
| Dep | AP-E6-S1; TU-E7-S1 deployed |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2; same root cause as AP-E5-S1-T-BUG1, closed 2026-08-12 (cross-ref) |
| Prog-ref | — |

### AP-E6-S3 — Escalation CRUD endpoints

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §3 Endpoint Surface — Escalation (C7 / G3) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Escalation list, read, assign, resolve, reopen endpoints deployed; RLS: students see own escalations only; staff see tenant escalations; state transitions go through G3 state machine (AP-E6-S1) |
| Owner | Mano |
| Dep | AP-E6-S2 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (list/claim/resolve endpoints live) |
| Prog-ref | — |

### AP-E6-S4 — 24-hour SLA monitor + Founder alert

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Escalation Queue (G3) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Background job checks escalations in `open` or `assigned` state; if age > 24 h, Founder alert fires (PL-E7-S2 mechanism); job schedule [PROPOSED — team confirm]; test: synthetic escalation aged >24 h → alert fires |
| Owner | Mano |
| Dep | AP-E6-S3; PL-E7-S2 complete |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (SLA overdue-alert not verified) |
| Prog-ref | — |

---

## AP-E7 — Payments & Certificate Issuance

Source: SPEC-AP-001 §4 Payment Verification; SPEC-AE-001 §6 Certificate Issuance (Program-Tiered, AE-D3)

### AP-E7-S1 — Payment verification flow

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Payment Verification |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | Payment verification flow deployed; confirmed payment → enrollment unlocked; idempotent on replay; payment provider [PROPOSED — AP-OPEN-002] |
| Owner | Mano |
| Dep | AP-E3-S2 (enrollment); AP-OPEN-002 resolved |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (payments.ts + razorpay service live) |
| Prog-ref | — |

### AP-E7-S2 — Payment webhook integration

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §4 Payment Verification |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | **[PROPOSED — AP-OPEN-002: payment provider not yet selected]** Webhook endpoint deployed; provider signature verified; replay protection in place; test: valid webhook → enrollment unlocked; invalid signature → 400 |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | AP-E7-S1; AP-OPEN-002 resolved |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (razorpay webhook built per BUILT-MATCHES; merchant account activation is operational, not a code gap) |
| Prog-ref | — |

### AP-E7-S3 — Certificate issuance endpoint (AE-D3)

| Field | Value |
|---|---|
| KB-cite | SPEC-AE-001 §6 Certificate Issuance (Program-Tiered, AE-D3) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `/v1/certificates/issue` live; Foundations: formative completion gate; Practitioner: formative + capstone + viva gate; Builder: unreachable — zero live enrollments (AP-S3); gates identically to Practitioner (422 GRADING_INCOMPLETE) rather than 501; forward-compatible with Builder's eventual two-gate scoping — revisit only if Builder activates as a distinct tier; duplicate issuance idempotent; issued cert record written to DB |
| Owner | Mano |
| Dep | AP-E4-S3; AP-E7-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done |
| Prog-ref | — |

---

## AP-E8 — Observability, Hardening & Launch

Source: SPEC-AP-001 §6 Failure Modes & Guards; ADR P-006 AP6.4

### AP-E8-S1 — system_errors table wiring + Founder alert

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §6 Failure Modes & Guards |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | `academy-api` writes to `system_errors` table (PL-E7-S2 substrate) on: G2 audit commit failure; G1 mint failure; G3 SLA breach; alert channel confirmed with Founder; test: simulated G2 failure → system_errors row created + alert fired |
| Owner | Mano |
| Dep | PL-E7-S2 complete |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (system_errors wired) |
| Prog-ref | — |

### AP-E8-S2 — OpenAPI CI contract-conformance lane

| Field | Value |
|---|---|
| KB-cite | ADR P-006 AP6.4 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | CI lane runs OpenAPI validator on every PR; validates `academy-api` request/response shapes against published `openapi.yaml` (PL-E5-S1); zero violations required to merge; lane also validates SPEC-AE-001 §7 C1 bodies (AP-E4-S5) |
| Owner | Mano |
| Dep | PL-E5-S3; AP-E4-S5 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (no OpenAPI CI conformance lane) |
| Prog-ref | — |

### AP-E8-S3 — Rate limiting + security hardening

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §6 Failure Modes & Guards |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | **[PROPOSED — AP-OPEN-005: rate-limiting strategy not yet selected]** Rate limiting per tenant per endpoint class; tutor relay rate-limited separately (cost control); security audit completed; no high/critical findings unresolved |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | AP-E1-S4; AP-OPEN-005 resolved |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.2 (rate limiter present; strategy proposal unratified) |
| Prog-ref | — |

**Tasks:**
- **AP-E8-S3-T-BUG1:** delete/replace legacy `scripts/schema.sql` + `init-db.ts`/`init-test-db.ts` in academy-api — stale mock schema (`student_profile`, `consents`, `audit_logs`, `gamification_events`) contradicts migrations 0001–0029 and repositories (`profiles`, `consent_events`, `audit_log`); ref AUDIT §3.4 (top-10 gap #9). **CLOSED 2026-08-12 — legacy schema.sql deleted, init-db.ts/init-test-db.ts now derive from the real migration chain (0001-0031), fail loudly if migrations dir absent. No deploy needed — local dev tooling only, deployed service doesn't run init scripts. Commit: 15cac3f.**

### AP-E8-S4 — AP-053 Bedrock DPA clearance (LAUNCH-BLOCKING)

| Field | Value |
|---|---|
| KB-cite | SPEC-AP-001 §5 Composition & Dependencies; SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2); PL-E8-S3; PL-E8-S5 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md` |
| AC | **LAUNCH-BLOCKING.** AP-053 Bedrock DPA must clear before `academy-api` serves live student traffic that triggers tutor→Bedrock calls via the tutor relay (AP-E5); synthetic and test data are permitted pre-DPA (ADR P-001 FIX-3); sign-off by Anand; cross-ref TU-E8-S5 |
| Owner | Anand |
| Dep | AP-E5 complete; TU-E8-S5 |
| Est | — |
| Status | Not Started |
| Prog-ref | AP-053 |

---

## CHANGELOG

| Version | Date | Author | Change |
|---|---|---|---|---|
| v1.2 | 2026-08-15 | ctopod (Engineering) | **AP-S8 cross-post** (AP-E3-S4): `GET /v1/module-progress` shipped, RLS-isolation verified live with two real students (commit `844d86f`); `ProgressRepository.updateProgress` retry-after-fail 422 fixed — same-state PATCH now idempotent no-op (commit `c93656c`), exercised in Assessment E2E. Both from [[AP-S8-Blocker-and-Screen-Tracker]] (#4, #9 closed AP-S8). New task bullets AP-E3-S4-T-AP-S8-1/-2 appended; Status amended. |
| v1.1 | 2026-08-12 | ctopod (Engineering) | **AP-E8-S3-T-BUG1 CLOSED.** Status stays "Built, not spec-aligned" (rate-limiting proposal AP-OPEN-005 still unratified; OpenAPI CI lane still absent — other open items beyond the bug). Task note appended: legacy schema.sql deleted, init-db.ts/init-test-db.ts derive from real migration chain (0001-0031), fail loudly if migrations dir absent; no deploy needed (local dev tooling only). Commit 15cac3f. |
| v1.1 | 2026-08-12 | ctopod (Engineering) | **AP-E5-S1-T-BUG1 CLOSED.** AP-E5-S1 Status → Done; AP-E6-S2 Status → Done (same root cause, cross-ref). Bug note updated with closure evidence: migration 0031 applied, RLS policies rebuilt, live-verified escalation row e0b2e056-9e2f-4809-8cc3-23f157222665 (session 95b6f1f1-e1d1-481d-aa79-e03aca6b5004, state=open). Both halves confirmed live, not just committed. |
| v1.1 | 2026-08-12 | ctopod (Engineering) | Targeted update to AP-E5-S1-T-BUG1: appended second root cause found during live verification — `escalation_queue` live schema diverges from `EscalationRepository` INSERT (`session_id`/`state`/`updated_at` vs live `user_id`/`status`/`reason`); migration 0031 required; bug NOT closed until both halves verified with a real row. |
| v1.1 | 2026-08-12 | ctopod (Engineering) | PMO reconciliation against FULL-STACK-AUDIT-2026-08-12.md §2.2: AP-E1 S1–S4 Done; AP-E2 S1–S3 Done; AP-E3 S1–S5 Done (core CRUD live); AP-E4-S1 Done (formative live), S4 Done (AE-D5 strip), S5 Not Started (no conformance lane); AP-E5-S1 Done (bug open) + new bug task AP-E5-S1-T-BUG1 (relay G3 reason-string mismatch, AUDIT §3.2), S2 Done, S3 Built-not-aligned (Langfuse infra ARCH-ONLY), S4 Done; AP-E6-S1/S3 Done, S2 Done (bug open) cross-ref AP-E5 root cause, S4 Not Started (SLA monitor unverified); AP-E7-S1 Done, S2 Done (razorpay webhook built per BUILT-MATCHES; merchant activation is operational), S3 unchanged (Done); AP-E8-S1 Done, S2 Not Started, S3 Built-not-aligned + new task AP-E8-S3-T-BUG1 (schema.sql legacy drift, AUDIT §3.4), S4 unchanged (AP-053 external). |
| v1.0 | 2026-08-11 | ctopod (Engineering) | PMO reconciliation (post AP-S3): AP-E4-S2, AP-E4-S3, AP-E7-S3 marked Done — summative path (capstone submission, assignment, viva, resolution) live and adversarially verified; certificate endpoints program-tiered per AE-D3 with AC amended: Builder tier unreachable (zero live enrollments, AP-S3 discovery) and gates identically to Practitioner (422 GRADING_INCOMPLETE) rather than 501; forward-compatible with Builder's eventual two-gate scoping — revisit only if Builder activates as a distinct tier. |
| v1.0 | 2026-08-09 | Anand Ganesan (Founder & MD) | Owner binding (G1 packet): 2 placeholder owners bound to Anand Ganesan (Founder & MD) — [PROPOSED — team assign] (AP-E7-S2) and [PROPOSED — team confirm] (AP-E8-S3); Mano/Anand-owned rows preserved (named individuals). |
| v1.0 | 2026-06-04 | Build-governance engine | Initial draft — 8 epics, 32 stories, AP-E{n}-S{m} scheme; AP-053 launch gate relocated from summative capstone to tutor live-traffic path + api relay launch (AP-E5 / AP-E8-S4); synthetic-pre-DPA noted |
| v1.6-live-reconciliation | 2026-08-20 | Manus AI / Founder-approved work record | **AP-S12 admin incident resolved for list/search:** API v18 deployed exact commit `0de37b731bbd4abf9503b6075302e5f53c929de`, image `mindfleet-academy-api:0de37b7`, digest `sha256:82a6f613b81f00b056519e385035bdca93c8500e75809ec767f371e3932607da`. `GET /v1/admin/students` returned 200 with 17 students, email search passed, unauthenticated access returned 401, and learner regression checks passed. Previous API v17 remains rollback target. Grant-access idempotency is a separately tracked follow-up; no database or learner-route changes were included. |
| v1.5-live-reconciliation | 2026-08-20 | Manus AI / Founder-approved work record | **AP-S12 admin fix candidate:** Route-specific analysis identified a likely Supabase Auth Admin response-shape mismatch in `GET /v1/admin/students`: the route assumed a bare array while the endpoint can return a wrapped `users` object. API branch `fix/admin-students-auth-response-shape`, commit `0de37b731bbd4abf9503b6075302e5f53c929de`, now normalizes both forms, filters malformed entries, and makes email lookup non-fatal. Targeted tests, TypeScript build, lint with pre-existing warnings only, and diff validation passed. Production deployment and admin acceptance remain pending; no database or learner-route changes are included. |
| v1.4-live-reconciliation | 2026-08-20 | Manus AI / Founder-approved work record | **AP-S12 correction:** API is live in the commercial Academy deployment. Production Auth uses Supabase Custom SMTP via verified Zoho ZeptoMail; Google OAuth and password reset are live concerns. Phase 2 request correlation is deployed at commit `6afcbb2`. The admin student-provisioning route remains open under [[INC-001-admin-students-500]]: `GET /v1/admin/students` returns HTTP 500 while learner Dashboard → Module → Lesson and S03 completion work. Read-only Supabase verification confirmed migration 0024 is already applied, migrations 0001–0037 are in sync, zero migrations are pending, and both identity helpers are correctly `SECURITY DEFINER` with `SET search_path = public`. Investigate API role, auth identity, other RLS policies, and route-specific query behavior; no migration deployment is required. |
| v1.3-live-reconciliation | 2026-08-20 | Manus AI / Founder-approved work record | **AP-S12:** API is live in the commercial Academy deployment. Production Auth now depends on Supabase Custom SMTP via verified Zoho ZeptoMail; Google OAuth and password reset are live frontend/API integration concerns. Phase 2 request correlation is deployed at commit `6afcbb2`. The admin student-provisioning route is open under [[INC-001-admin-students-500]]: `GET /v1/admin/students` returns HTTP 500 while learner Dashboard → Module → Lesson and S03 completion work. Leading hypothesis is missing production migration 0024 / non-SECURITY-DEFINER identity helpers; verify and remediate through the controlled platform migration workflow. |
