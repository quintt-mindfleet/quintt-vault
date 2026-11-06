---
title: "Academy Platform — API & Backend Spec (SPEC-AP-001)"
doc_type: Specification
id: SPEC-AP-001
status: Accepted
version: v1.0.1
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-api: Student API (C1), Tutor invocation (C2), audit co-emit (C4), escalation queue (C7/G3), auth-tenant enforcement (C9); composes SPEC-AE-001"
related:
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform — API & Backend Spec (SPEC-AP-001)
## 1. Scope & Placement
SPEC-AP-001 governs `academy-api` — the deterministic application backend identified
as "Backend Services" in the System Architecture. It handles all non-Tutor student
interactions and is the apparatus consumer's orchestrating layer: it receives all
student HTTP requests, routes learning operations internally, invokes the Tutor for
curriculum queries (C2), and co-emits the per-turn audit record (C4).

Contracts this spec owns or implements: C1 (Student API — provider; this spec finalises
all remaining C1 endpoint bodies beyond assessment), C2 (Tutor Invocation — consumer;
api calls academy-tutor), C4 (Audit-Write — co-emitter; G2 mechanics governed here),
C7 (Escalation — queue owner; G3 fully resolved here), C9 (Auth/Tenant Propagation —
enforced on every inbound request). SPEC-AE-001 (Assessment Engine) is composed: the
three assessment endpoints, mastery derivation, summative capstone/viva orchestration,
and certificate issuance logic are delegated to SPEC-AE-001 in full; this spec provides
the request envelope and C9 enforcement.

Does not own: `/ingest` pipeline (academy-platform), pgvector retrieval (academy-tutor/
Eyes, C3), Tutor reasoning (academy-tutor), admin portal (C10, Phase-2). No LLM in the
api path — the Tutor is the only model surface in the platform; academy-api routes to
it and handles the response but does not reason.
## 2. Design Principles
Every request is tenant/identity-bound before any read or write executes. Supabase Auth
session validates identity; `tenant_id` is resolved and bound to request context;
Postgres RLS enforces isolation at the DB layer — the api does not police tenant scope
itself, the DB does. No client-provided `tenant_id` or role is trusted.

Writes execute under scoped identity (`auth.uid()` from the Supabase session). The G1
scoped-JWT mint is the sole exception: a short-lived JWT is minted per-Tutor-turn to
propagate student tenant context to academy-tutor's pgvector retrieval — the JWT's
scope is `retrieval-read-only` and its TTL is minutes/per-turn.

Audit-before-respond (G2, DECIDED): Tutor turns write the audit record in its own
committed transaction before the response is surfaced. Audit-write failure is a hard
stop: no response is delivered; a `system_errors` row is appended out-of-band and a
Founder alert is triggered. This invariant is non-negotiable.

Apparatus keys (`correct_option`, `canonical_answer`) are never serialised into any
student-facing response. Stripping is performed by SPEC-AE-001 §4 before serialisation;
the api enforces the same invariant at the response boundary as defence-in-depth.

Append-only ledgers (`audit_log`, `gamification_events`, `consents`, `student_signals`,
`payments`, `capstone_submissions`, `viva_records`) receive only INSERT operations
through the service/RPC path. No UPDATE or DELETE is issued by the api on these tables.
## 3. Endpoint Surface
All endpoints enforce C9 (auth/tenant) on entry. Scope annotations reference
SPEC-DM-001 v1.2 RLS classes. Assessment endpoints are delegated to SPEC-AE-001 §7
and must be read as part of this spec.
### Onboarding & Profile
**GET /v1/profile** — Returns the student's own `student_profile` row (STUDENT-SELF).
200 with `{institution, stream, degree, year, role_type, created_at, updated_at}`; 404
if no profile yet.

**PUT /v1/profile** — Upsert `student_profile` (one row per user per tenant;
STUDENT-SELF). Body: `{institution, stream, degree, year, role_type}`. All fields
required on first write; partial update permitted thereafter. 200 with updated profile.

**POST /v1/signals** — Appends a `student_signals` row (APPEND-ONLY LEDGER; INSERT via
service-role RPC). Body: `{signal_key, signal_value, source}`. Consent-gated: the api
resolves the latest `personalization` consent event for the user server-side; returns
409 if no active `personalization` consent exists. `consent_id` FK set server-side from
the resolved consent event.

**POST /v1/consents** — Appends a `consents` event row (APPEND-ONLY LEDGER; INSERT via
service-role RPC). Body: `{consent_type, action, basis, policy_version}` where
`action ∈ grant|withdraw`, `consent_type ∈ personalization|comms|governed_record`.
Current consent state is derived from the latest event per (user, consent_type);
appending a `withdraw` event is the revocation mechanism. No row is ever deleted.

**GET /v1/consents** — Returns derived current consent state for the requesting student.
Api executes a service-role query scoped to `current_user_id()`: for each consent_type,
returns the latest event's action. Shape: `[{consent_type, current_action, policy_version, updated_at}]`.
### Enrollment
**POST /v1/enrollments** — Creates an enrollment row with `status: pending_payment`.
Body: `{program}` where `program ∈ foundations|practitioner|builder`. Gate: a
`student_profile` row must exist AND a `governed_record` consent must be active for
the user (api checks both before inserting). Returns 422 with reason if either gate
fails. One active enrollment per (user, program) enforced; returns 409 on duplicate.

**GET /v1/enrollments/{id}** — Own enrollment row (STUDENT-SELF). Returns program,
status, enrolled_at, and current gate state.
### Payments
**POST /v1/enrollments/{id}/payments** — Student submits a payment claim. Body:
`{provider, provider_ref, amount, currency}`. Appends a `payments` row with
`status: submitted` (APPEND-ONLY LEDGER; INSERT via service-role RPC). Idempotent on
`provider_ref`: a duplicate call returns 200 with the existing submitted row; no second
row appended. Phase-1 provider: `manual_upi`.

**POST /v1/admin/payments/{id}/verify** — Admin/service-only path (requires
`is_admin(tenant_id)`). Invokes the **shared verifyPayment transition** — the same code path
used by the successful webhook flow, not a distinct admin-only code path. On success the
payment row is set to `status: succeeded` (the earlier `verified` wording in this spec was
stale; the implemented transition is the shared one and writes `succeeded`). Triggers
enrollment activation: sets enrollment `status: active` (gate invariant — enrollment
advances to active only via this path, enforced at the service layer and recorded in
`audit_log`).
### Curriculum
**GET /v1/modules** — Tenant-scoped module list (TENANT-READ), ordered by
`order_index`. Returns module id, title, order_index, content_ref.

**GET /v1/modules/{id}** — Single module with its lessons ordered by `order_index`
(TENANT-READ). Lessons returned as an inline array: id, title, order_index, content_ref.
### Progress & Mastery
**GET /v1/progress** — Own progress rows across all modules (STUDENT-SELF). Returns
state, mastery_state_cached, updated_at per module.

**PATCH /v1/progress/{moduleId}** — Advance own `progress.state` (STUDENT-SELF). Valid
state transitions enforced server-side; arbitrary mutation rejected with 422.

**GET /v1/mastery/{moduleId}** — Returns `mastery_state_cached` and `gate_met` (≥ 0.95)
from the student's progress row for the module. The cached value is computed and written
by SPEC-AE-001 §4 on each assessment submit; this endpoint reads the cache.
Shape: `{module_id, mastery_pct, gate_met, progress_state}`.
### Assessment
Assessment endpoints (`GET /v1/assessments/{moduleId}/items`,
`POST /v1/assessments/{moduleId}/submit`,
`GET /v1/assessments/{attemptId}/result`) are governed entirely by SPEC-AE-001 §7.
Request schemas, response schemas, mastery derivation, and the apparatus-key stripping
invariant are specified there. The api layer enforces C9 and validates at the response
boundary that no apparatus keys appear in any student-facing payload.
### Certificates
**GET /v1/certificates/{enrollmentId}** — Own certificate (STUDENT-SELF). Returns
certificate metadata and a signed URL or redirect to the PDF. Issuance logic (tiered
gate conditions, `verify_code` generation, idempotency) is fully governed by
SPEC-AE-001 §6; this endpoint serves the issued credential. 404 if no certificate
issued for the enrollment yet.

**GET /v1/certificates/verify/{code}** — Public, unauthenticated. Returns issuance
status, program, issued_at, and (for Practitioner) confirmation that capstone and viva
were assessed — an auditable credential chain. No PII exposed.
### Escalation (C7 / G3)
**GET /v1/escalations/{sessionId}** — Student reads own escalation for a session
(ESCALATION student path: session must belong to `current_user_id()`). Returns state,
created_at, and resolution when `state = resolved`.

**GET /v1/escalations** — Mentor queue: returns open and assigned escalations for the
tenant (ESCALATION trainer path; requires `is_trainer(tenant_id)`), ordered by
`created_at` ascending. Includes overdue flag where `created_at` exceeds the 24-hour
business-hours SLA and `state ≠ resolved`.

**POST /v1/escalations/{id}/claim** — Mentor claims an open escalation. Requires
`is_trainer(tenant_id)`. Transitions `state: open → assigned`; sets
`assigned_mentor = current_user_id()`. Returns 409 if already assigned or resolved.

**POST /v1/escalations/{id}/resolve** — Assigned mentor resolves. Requires
`is_trainer(tenant_id)` and `assigned_mentor = current_user_id()` (ESCALATION
assignment-scoped write). Body: `{resolution: string}`. Transitions
`state: assigned → resolved`; sets `resolved_by`, `resolution`, `resolved_at = now()`.
### Gamification
**POST /v1/events** — Student emits a gamification event. Body: `{event_type, payload}`.
Api pseudonymises server-side: replaces student identity with a stable tenant-scoped
`pseudonymous_id` (no `user_id` stored in `gamification_events`; Blueprint D4).
Appends the row (APPEND-ONLY LEDGER). Emits the event outbound to Trophy.so (Phase-1
provider) as a fire-and-forget side-effect; Trophy.so integration is not a contract
surface and a Trophy.so failure does not fail the request.
## 4. Runtime Flows
### Auth/Tenant Enforcement (C9)
Every request passes through Supabase Auth middleware. Session is validated;
`tenant_id` resolved from the session and bound to the request context. All downstream
DB reads and writes execute under the session's `auth.uid()`, with RLS enforcing
`tenant_id ∈ my_tenants()` before any row is touched. C9 is LOCKED; this is the
mandatory foundation of every other flow in this spec.
### Scoped-JWT Mint (G1)
On each Tutor invocation, before calling academy-tutor (C2), academy-api mints a
short-lived scoped JWT. Claims: `tenant_id` (the student's tenant), user identity
(maps to `auth.uid()` for pgvector RLS enforcement in C3). Scope: `retrieval-read-only`.
TTL: minutes/per-turn (default 5 minutes; configurable at deploy). Academy-tutor uses
this JWT for its pgvector retrieval connection; RLS enforces tenant isolation via
`auth.uid()` without service-role bypass — this is the G1 Decision A implementation
(SPEC-DM-001 §8). The api must not issue broader-scoped grants. JWT-mint failure aborts
the Tutor call entirely (see §6).
### Tutor Invocation + Audit (C2 / C4 / G2)
On a student Tutor turn: (1) Api mints scoped JWT (G1). (2) Calls academy-tutor
`POST /v1/tutor/turn` (C2) with `session_id`, `tenant_id` (gateway-bound), `query`,
`style_mode`, `history` (last 3 turn summaries; raw text never sent). (3) Tutor
retrieves (C3) and reasons; returns `decision`, `answer?`, `citations?`,
`abstention_reason?`, `audit_ref`. (4) Api writes audit record (C4) in its own
committed transaction (G2 Decision A, SPEC-DM-001 §9): on success, proceed to step 5;
on write failure, do NOT respond, append `system_errors` row, trigger Founder alert.
(5) If `decision = respond`: deliver grounded answer + citations to the student.
(6) If `decision = abstain` with groundable reason (`no_chunks|low_score|scope_out`):
create `escalation_queue` row (`state: open`); return abstention message + escalation
reference to the student.
### Escalation Queue (G3)
G3 fully resolved. Six sub-decisions:

G3.1 — State machine: `open → assigned` (via claim) `→ resolved`. `reopened` is a
valid recovery state; a student or admin may reopen a resolved escalation if the
resolution is unsatisfactory (Phase-1: manual only).

G3.2 — SLA: 24-hour business-hours target for assignment and resolution. Overdue
detection: rows where `created_at` exceeds 24 business hours and `state ≠ resolved`
are flagged overdue. Phase-1 mechanism: admin console overdue view + `audit_log` event
emit on overdue detection; mentor-lead email alert (ops-configured). Push notification:
Phase-2.

G3.3 — Mentor routing: Phase-1 manual claim model. Any tenant trainer
(`is_trainer(tenant_id)`) may claim an open escalation from the mentor queue. No
auto-routing in Phase-1; first-claim-wins (409 on subsequent claim attempts for the
same row).

G3.4 — Resolution path: mentor writes a free-text `resolution` string via
`POST /v1/escalations/{id}/resolve`. Stored in `escalation_queue.resolution`. Student
sees the resolution via `GET /v1/escalations/{sessionId}` when `state = resolved`.

G3.5 — Queue schema additions: `resolution` (text|null) and `resolved_by` (uuid|null)
added to `escalation_queue`; `state` defined as explicit enum
`open|assigned|resolved|reopened`. Governed in SPEC-DM-001 v1.2 migration 0010.

G3.6 — Student visibility: student sees only their own session's escalation via
`GET /v1/escalations/{sessionId}`. No cross-session or cross-student access. ESCALATION
class student path: the referenced session must belong to `current_user_id()`, enforced
via `sessions.user_id` linkage in the RLS USING clause.
### Payment Verification
Student submits `POST /v1/enrollments/{id}/payments` → `payments` row appended
`status: submitted`. Ops/admin manually reconciles (bank transfer for `manual_upi`)
and calls `POST /v1/admin/payments/{id}/verify` → `verified` row appended → service
sets enrollment `status: active`. Gate invariant (SPEC-DM-001 §3.1): enrollment may
not advance to `active` except via this verified path; enforced at the service layer.
## 5. Composition & Dependencies
Academy-api reads and writes via SPEC-DM-001 v1.2 RLS classes: STUDENT-SELF (progress,
completions, certificates, sessions, student_profile, placement_outcomes), TENANT-READ
(modules, lessons, rubrics), APPEND-ONLY LEDGER (audit_log, gamification_events,
consents, student_signals, payments — INSERT via service-role RPC; student reads own
signals/payments rows), APPARATUS (assessment_items — via SPEC-AE-001 machinery,
never directly from the api), ASSESSOR (capstone_submissions, viva_records,
assessor_assignments — delegated to SPEC-AE-001 orchestration), ESCALATION
(escalation_queue — SPEC-DM-001 v1.2, migration 0010).

Assessment is delegated to SPEC-AE-001 in full: the three C1 assessment endpoints,
mastery derivation and caching, summative capstone/viva orchestration, and
program-tiered certificate issuance. SPEC-AP-001 provides the C9-enforced request
envelope; SPEC-AE-001 owns the apparatus path and all assessment logic within it.

Academy-api calls academy-tutor (C2) for every Tutor turn and does not own or inspect
Tutor internals. It co-emits C4 audit records, owns the G2 audit-write transactionality
(own committed txn), the `system_errors` append path on write failure, and the
Founder-alert trigger.
## 6. Failure Modes & Guards
**Audit-fail (G2):** No response delivered. `system_errors` row appended out-of-band.
Founder alert triggered. Failed turn produces no `audit_log` row; it is captured
solely in `system_errors`. Student receives `ErrorEnvelope` (`retryable: true`).

**JWT-mint fail (G1):** No Tutor call made. No partial state written; no audit record
to clean up. Student receives `ErrorEnvelope` (`retryable: true`).

**Apparatus isolation:** `correct_option` and `canonical_answer` stripped by
SPEC-AE-001 §4 before serialisation; api validates at the response boundary as
defence-in-depth. A payload containing either field fails contract tests in academy-infra.

**Escalation SLA breach (G3.2):** Rows where `created_at` exceeds 24 business hours
and `state ≠ resolved` are flagged overdue in the mentor queue view and in the admin
console overdue view. No automated state transition in Phase-1.

**Payment double-submit:** Idempotent on `provider_ref`. Duplicate
`POST /v1/enrollments/{id}/payments` returns 200 with the existing `submitted` row;
no second row appended.

**Consent withdrawal:** Student withdraws `personalization` consent → subsequent
`POST /v1/signals` returns 409. Signal rows already appended remain (append-only ledger;
their `consent_id` FK points to the consent event active at capture time). The api
enforces current consent state on writes; no retroactive deletion.

**Enrollment gate violation:** `POST /v1/enrollments` without `student_profile` row
or without active `governed_record` consent returns 422 with reason. Prevents
certificate-ungated enrollments.
## 7. Out of Scope / Forward Refs
Tutor reasoning, retrieval, and the per-turn Governance Cycle: academy-tutor spec
(pending). The `/ingest` pipeline and corpus ingest logic: academy-platform spec
(pending). Admin/trainer management UI and trainer-facing management endpoints:
C10 (Phase-2). Auto or skill-based mentor routing for escalation: Phase-2. Open Badges
3.0 and W3C Verifiable Credentials: Phase-2 certificate extensions (Blueprint §11).
Proctoring: ADR P-005 threshold-only; not in Phase-1 scope absent named triggers.
Push notifications for SLA alerts: Phase-2. The repo build itself — directory layout,
CI/CD configuration, test harness wiring — belongs to academy-infra.
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-08-16 | SPEC correction (AP-S9, authorized one-off): `POST /v1/admin/payments/{id}/verify` — corrected `status: verified` → `status: succeeded`; clarified it invokes the shared verifyPayment transition, not a distinct admin-only code path. Live implementation: commit `b939881`. | ctopod (Engineering) |
| v1.0 | 2026-06-03 | Accepted. Resolves G3 in full: G3.1 state machine (open|assigned|resolved|reopened), G3.2 SLA 24h business-hours + overdue flag (Phase-1 admin console overdue view + audit_log), G3.3 Phase-1 manual claim routing (first-claim-wins), G3.4 free-text resolution path (POST /resolve), G3.5 schema additions (resolution, resolved_by) → SPEC-DM-001 v1.2 migration 0010, G3.6 student visibility via sessions.user_id RLS linkage. API-D endpoint surface: finalises all remaining C1 bodies (profile/signals/consents, enrollment, payments, curriculum, progress/mastery, certificates, gamification, escalation). Specifies G1 scoped-JWT mint per-Tutor-turn (retrieval-read-only scope, 5-minute default TTL). Specifies G2 audit-write own-txn + system_errors + Founder-alert flow. Composes SPEC-AE-001 for assessment, mastery derivation, and certificate issuance. | Anand Ganesan (Founder & MD) |
