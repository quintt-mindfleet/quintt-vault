---
title: "API-Platform-Audit-v1.0 — MindFleet Academy Full System Audit"
type: audit
doc_kind: audit
status: active
version: v1.0
date: 2026-11-06
owner: Engineering
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/05_Audits-and-Assessments/API-Platform-Audit-v1.0.md"
tags: [audit, api, platform, frontend, architecture, reference]
related:
  - "[[Design-Milestone-Cadence-v1.0]]"
  - "[[BUILD-PLATFORM-026-programme-identity-and-account-surfaces-v1.0]]"
  - "[[BUILD-PLATFORM-027-closing-the-platform-v1.0]]"
  - "[[Build-Packets-Index-v1.0]]"

persona_routing:
  - ctopod
  - masterpod


# MindFleet Academy — Full System Audit

**Date:** 2026-11-06
**Repos audited:** `academy-api/`, `academy-platform/`, `academy-frontend/`
**Method:** direct source reading (routes, middleware, repositories, migrations, frontend route tree + `apiClient` usage). No live DB or production calls were made. Where a fact depends on production state it is marked **❓ unverified live**.

**This document is a living reference. Update it as and when new API endpoints or data models are developed.**

---

## 1. Executive summary

MindFleet Academy is a three-tier system: a Hono API over Supabase Postgres (with RLS), a migration-driven platform schema, and a TanStack Router React frontend. The API is broad and well-structured — **95 endpoints** across learner, faculty, organisation, and admin surfaces, backed by **42 tables**, RLS on every tenant-scoped table, and role checks delegated to SQL helper functions.

The audit found **one potentially shipping-blocking gap** and several smaller drift issues:

| # | Finding | Severity | Status |
|---|---------|----------|--------|
| 1 | `public.offers` is queried by `GET /v1/offers` and consumed by the programmes catalogue, but **no migration or seed creates it** | **High** — endpoint 500s unless table exists out-of-band | ❓ verify live |
| 2 | `EnrollmentStatus` includes `'cancelled'`, but the DB check constraint (0022) does not | Medium — writes with that value fail | Confirmed |
| 3 | Programme naming drift: `foundations/practitioner/builder` (0022) vs `ai_governance/fde` (20261104141849) | Medium — historical rows / code assumptions | Confirmed |
| 4 | `src/lib/api/client.ts` capstone comment says no read endpoint exists, but `GET /v1/capstone` does | Low — stale comment | Confirmed |
| 5 | `faculty/review` is an explicit placeholder with no review API wired | Medium — feature not shipped | Confirmed |
| 6 | Legacy `/preferences` route calls `putProfile` instead of `putPreference` | Low — duplicate surface / wrong semantics | Confirmed |
| 7 | `POST /v1/programmes/:slug/interest` has no frontend caller | Low — unused endpoint | Confirmed |
| 8 | `POST /v1/consents` (and client `postOnboardingConsents`) unused; onboarding writes consents inline | Low — duplicate path | Confirmed |
| 9 | Admin endpoints without UI: payments verify, request-onboarding, capacity POST benchmark, entitlement neutralize | Low — operational gaps | Confirmed |
| 10 | OpenAPI manifests are far behind reality (3 / 10 paths vs 95 endpoints) | Medium — contract drift | Confirmed |

---

## 2. Architecture

```
academy-frontend (TanStack Router + React)
        │  apiClient (src/lib/api/client.ts)
        ▼
academy-api (Hono on Node/edge)
        │  authMiddleware → rlsMiddleware → tenantRateLimiter
        │  requireRole / requireOrgRole (DB-authoritative)
        ▼
Supabase Postgres (42 tables, RLS, SECURITY DEFINER helpers)
```

- **Auth:** bearer JWT validated per request; `rlsMiddleware` installs a per-request Supabase client that carries the user's JWT so RLS applies.
- **Tenancy:** `tenant_id` on every domain table; `belongs_to_tenant()` and `current_tenant_id()` gate access.
- **Roles:** `is_admin()`, `is_assessor()`, `is_org_admin()`, `is_org_viewer()`, `is_student()`, `is_trainer()` are SQL functions, not JWT claims — role changes take effect immediately.
- **Rate limiting:** global tenant limiter on most routers; stricter limiters on payments and coupon validation.
- **Public (no auth):** `/health`, `/v1/offers`, `/v1/programmes`, `/v1/programmes/:slug`, `/v1/programmes/:slug/syllabus`, `/v1/certificates/verify/:code`, `POST /v1/webhooks/razorpay` (HMAC-verified).

---

## 3. Endpoint inventory

**95 endpoints.** Auth legend: **P** public, **A** authenticated (JWT + RLS + tenant rate limit), **R** authenticated + role check.

### 3.1 Learner / core (22)

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/health` | P | liveness/readiness |
| GET | `/v1/profile` | A | current learner profile |
| PUT | `/v1/profile` | A | partial profile update |
| POST | `/v1/profile/onboarding` | A | complete onboarding (profile + consents in one transaction) |
| GET | `/v1/consents` | A | current consent state |
| POST | `/v1/consents` | A | append consent event (onboarding or append variant) |
| GET | `/v1/me/preferences` | A | learning preferences |
| PUT | `/v1/me/preferences` | A | update preferences |
| GET | `/v1/me/billing` | A | billing summary for current user |
| POST | `/v1/enrollments` | A | create enrollment (pricing resolved server-side) |
| GET | `/v1/enrollments` | A | list own enrollments |
| GET | `/v1/enrollments/:id` | A | enrollment detail |
| POST | `/v1/enrollments/:id/payments` | A (strict) | create Razorpay order (server re-prices, coupon-aware) |
| POST | `/v1/enrollments/:id/payments/verify` | A (strict) | verify checkout signature, mark paid |
| POST | `/v1/coupons/validate` | A (strict) | validate/quote a coupon |
| GET | `/v1/modules` | A | modules for the learner's programme |
| GET | `/v1/modules/:id` | A | module detail |
| GET | `/v1/module-progress` | A | per-module progress rollup |
| GET | `/v1/progress` | A | lesson-level progress |
| PATCH | `/v1/progress/:lessonId` | A | update lesson progress |
| GET | `/v1/mastery/:lessonId` | A | mastery state for a lesson |
| POST | `/v1/events` | A | gamification event |

### 3.2 Lessons, assessments, capstone (11)

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/v1/lessons/:id` | A | lesson content (segments parsed from stored content) |
| GET | `/v1/lessons/:lessonId/activities/:activityKey` | A | activity submission payload |
| PUT | `/v1/lessons/:lessonId/activities/:activityKey` | A | save/submit activity (draft or submitted, revisioned) |
| GET | `/v1/assessments/:lessonId/items` | A | availability only — **no questions** |
| GET | `/v1/assessments/:attemptId/result` | A | result for an attempt |
| POST | `/v1/assessments/:lessonId/start` | A | draw attempt; returns questions, strips keys |
| POST | `/v1/assessments/:lessonId/submit` | A | grade attempt; only path to `progress.status='completed'` |
| GET | `/v1/capstone` | A | latest capstone submission for the learner |
| POST | `/v1/capstone` | A | submit capstone |
| GET | `/v1/viva` | A | learner viva state |
| POST | `/v1/viva/request` | A | request a viva |

### 3.3 Certificates, programmes, offers, relay, signals (11)

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/v1/certificates` | A | own certificates |
| GET | `/v1/certificates/verify/:code` | P | public certificate verification |
| GET | `/v1/certificates/:enrollmentId` | A | certificate for an enrollment |
| POST | `/v1/certificates/:enrollmentId/issue` | R admin | issue certificate |
| GET | `/v1/programmes` | P | programme catalogue |
| GET | `/v1/programmes/:slug` | P | programme detail |
| GET | `/v1/programmes/:slug/syllabus` | P | syllabus |
| POST | `/v1/programmes/:slug/interest` | A | register programme interest |
| GET | `/v1/offers` | P | offers/pricing cards — **reads undefined table** |
| POST | `/v1/relay` | A | tutor relay turn |
| POST | `/v1/signals` | A | learning signal ingest |

### 3.4 Support / escalations (10)

| Method | Path | Auth | Purpose |
|---|---|---|---|
| POST | `/v1/escalations/support` | A | create learner support case |
| GET | `/v1/escalations/mine` | A | own support history |
| GET | `/v1/escalations` | R trainer/admin | operational queue (filters: state, priority, sla) |
| GET | `/v1/escalations/:id/detail` | R trainer/admin | case + messages + SLA timeline |
| GET | `/v1/escalations/:id/messages` | A | case messages |
| POST | `/v1/escalations/:id/messages` | R trainer/admin | staff reply / internal note |
| GET | `/v1/escalations/:sessionId` | A | escalation by session |
| POST | `/v1/escalations/:id/claim` | R trainer/admin | claim case |
| POST | `/v1/escalations/:id/reopen` | R trainer/admin | reopen case |
| POST | `/v1/escalations/:id/resolve` | R trainer/admin | resolve case |

### 3.5 Organisations (7)

| Method | Path | Auth | Purpose |
|---|---|---|---|
| POST | `/v1/orgs/claim` | A | idempotent roster-matched claim |
| GET | `/v1/orgs/me` | A | caller's memberships |
| POST | `/v1/orgs/:orgId/roster` | R org_admin | preview or commit roster batch |
| GET | `/v1/orgs/:orgId` | R org_admin/staff/org_viewer | org detail |
| GET | `/v1/orgs/:orgId/members` | R org_admin/staff | paginated member roster |
| POST | `/v1/orgs/:orgId/members/:mid/revoke` | R org_admin | revoke member, free seat |
| GET | `/v1/orgs/:orgId/report` | R org_admin/staff | governed progress report |

### 3.6 Admin — learners (8)

| Method | Path | Purpose |
|---|---|---|
| GET | `/v1/admin/students` | list/search students |
| GET | `/v1/admin/students/:studentId/detail` | read-only learner ops detail |
| POST | `/v1/admin/students/:studentId/entitlement` | append entitlement classification (no access change) |
| POST | `/v1/admin/students/:studentId/entitlement/:entitlementId/neutralize` | correct/neutralize an entitlement |
| POST | `/v1/admin/students/:studentId/provision-access` | provision full access |
| POST | `/v1/admin/students/:studentId/grant-access` | alias of provision |
| POST | `/v1/admin/students/:studentId/revoke-access` | revoke access, preserve preview |
| POST | `/v1/admin/students/:studentId/suspend-access` | suspend access, preserve preview |

All `/v1/admin/*` require `requireRole(['admin'])` backed by `public.is_admin()`.

### 3.7 Admin — operations (21)

| Method | Path | Purpose |
|---|---|---|
| GET | `/v1/admin/overview` | cross-org totals + per-org rows (`include_demo`) |
| GET | `/v1/admin/analytics/learning` | tenant-scoped learning aggregates (`module_id`) |
| GET | `/v1/admin/analytics/support` | support/SLA metrics |
| GET | `/v1/admin/audit/events` | immutable admin evidence feed (`limit` ≤ 200) |
| GET | `/v1/admin/audit/ledger-health` | historical entitlement evidence check |
| POST | `/v1/admin/progress/batch/preview` | validate selection, no mutation |
| POST | `/v1/admin/progress/batch/commit` | idempotent audited batch commit |
| GET | `/v1/admin/capacity/summary` | sanitized runtime posture + readiness gates |
| GET | `/v1/admin/capacity/benchmarks` | append-only benchmark history |
| POST | `/v1/admin/capacity/benchmarks` | record benchmark run |
| GET | `/v1/admin/lesson-catalog` | tenant-scoped selector catalog |
| GET | `/v1/admin/coupons` | list coupons |
| POST | `/v1/admin/coupons` | create coupon |
| GET | `/v1/admin/coupons/:id` | coupon detail |
| PATCH | `/v1/admin/coupons/:id` | update coupon |
| DELETE | `/v1/admin/coupons/:id` | deactivate coupon |
| GET | `/v1/admin/orgs` | list organisations |
| POST | `/v1/admin/orgs` | create organisation |
| PATCH | `/v1/admin/orgs/:id` | update organisation |
| POST | `/v1/admin/onboarding/:id/request-onboarding` | trigger learner onboarding request |
| POST | `/v1/admin/payments/:id/verify` | admin-side payment verification |

### 3.8 Webhook (1)

| Method | Path | Auth |
|---|---|---|
| POST | `/v1/webhooks/razorpay` | HMAC signature (strict rate limit) |

---

## 4. Data model

**104 migration files** (`0001`–`0102` plus `20261104141849`, `20261104150000`, `20261104225141`). **42 tables**:

`tenants`, `users`, `profiles`, `programmes`, `programme_interest`, `enrollments`, `payments`, `coupons`, `entitlements`, `modules`, `lessons`, `module_access_policies`, `progress`, `assessment_items`, `assessment_item_keys`, `assessment_draws`, `assessment_attempts`, `activity_submissions`, `capstone_submissions`, `rubrics`, `viva_requests`, `viva_records`, `assessor_assignments`, `assessor_certifications`, `certificates`, `sessions`, `chunks`, `signals`, `gamification`, `escalation_queue`, `escalation_messages`, `dpdpa_consents`, `consent_events`, `audit_log`, `command_read_log`, `system_errors`, `organisations`, `org_members`, `org_roster_batches`, `admin_batch_progress_operations`, `admin_capacity_benchmark_runs`.

**Views:** `public.metrics_completions_summary`, `public.metrics_tutor_engagement`, `public.module_progress`.

**Helper functions:** `current_user_id`, `current_tenant_id`, `current_user_role`, `is_admin`, `is_assessor`, `is_org_admin`, `is_org_viewer`, `is_student`, `is_trainer`, `belongs_to_tenant`, `coupon_quote`, `coupon_record_redemption`, `org_progress_report`, `viva_issue_certificate`, `progress_guard`, `handle_new_user`, `custom_access_token_hook`, `block_immutable_updates`, `block_consent_events_mutation`, `block_viva_updates`, `org_member_seat_guard`, `command_lane_query`, `practitioner_issue`.

**Notable schema events:**
- `0022` widened `enrollments.status` to `('enrolled','pending_payment','active','suspended','completed')` and originally listed programmes `foundations/practitioner/builder`.
- `0017` adds `module_progress` view; `0057` locks `assessment_item_keys` to service_role; `0059` adds lesson content fallbacks.
- `0031/0044/0045` shape the escalation queue and messages.
- `0053` coupons; `0056` organisation schema; `0101` activity submissions.
- `20261104141849` programme scoping — `modules.programme`, `payments.sku` (`ai_governance`,`fde`,`bundle`), `enrollments.program` check, `certificates.program` check.
- `20261104225141` adds `programmes` table, profile/onboarding state, and the avatars bucket.

**Tables that do not exist:**
- `offers` — referenced by API and frontend. **No CREATE TABLE anywhere.**
- `lesson_segments` — segments are derived at read time from `lessons.learner_content` (fallback `content`), with `hook_content` / `activity_content` / `session_closer_content` as doc-only fallbacks.

---

## 5. Frontend route inventory

44 route files under `src/routes/`, 34 distinct `createFileRoute` paths. Frontend → API calls observed:

### Learner

| Route | Screen | API calls |
|---|---|---|
| `/` | landing | — |
| `/dashboard` | learner dashboard | `getProfile`, `getModules`, `getModuleById`, `getProgress` |
| `/onboarding` | onboarding flow | `getProfile`, `postOnboarding` |
| `/profile` | profile edit | `getProfile`, `putProfile` |
| `/preferences` | legacy preferences | `putProfile` ⚠️ |
| `/account/profile` | account profile | `getProfile`, `putProfile` |
| `/account/preferences` | account preferences | `getPreferences`, `putPreference` |
| `/account/billing` | billing summary | `getBilling` |
| `/billing` | enrollments/billing | `listEnrollments` |
| `/pricing` | pricing | `createEnrollment` |
| `/programmes` | programme catalogue | `getOffers` ⚠️ |
| `/programmes/fde` | FDE programme page | — (static) |
| `/programmes/fde/enrol` | FDE enrol | — (links to pricing/payment) |
| `/programme/$slug` | programme overview | `getModules`, `getModuleById`, `getProgress` |
| `/programme/$slug/start` | programme start | `getModules`, `getModuleById` |
| `/course/$courseId` | course overview | `getModules`, `getModuleProgress` |
| `/course/$courseId/module/$moduleId` | module | `getModuleById`, `getProgress` |
| `/course/.../lesson/$lessonId` | lesson | `getLessonById`, `getAssessmentItems` |
| `/course/.../lesson/$lessonId/assessment` | assessment | `getAssessmentItems`, `startAssessment`, `submitAssessment` |
| `/progress` | progress | `getModules`, `getModuleById`, `getProgress` |
| `/capstone` | capstone | `getLatestCapstone`, `submitCapstone` |
| `/viva` | viva | `getLearnerViva`, `requestLearnerViva` |
| `/certificate` | certificates | `listCertificates` |
| `/certificate/verify/$code` | public verification | `verifyCertificate` |
| `/support` | support | `createSupportCase`, `listMySupportCases` |
| `/tutor` | tutor | `postTutorTurn` |
| `/payment/$enrollmentId` | checkout | `createPaymentOrder`, `getEnrollment`, `validateCoupon`, `verifyPayment` |
| `/auth`, `/auth/reset` | auth | `getProfile` / — |

### Faculty

| Route | Screen | API calls |
|---|---|---|
| `/faculty` | faculty shell | — |
| `/faculty/escalation-queue` | support queue | `listSupportQueue`, `getSupportCaseDetail`, `listSupportMessages`, `addSupportMessage`, `claimSupportCase`, `reopenSupportCase`, `adminSupportAnalytics` |
| `/faculty/review` | capstone review | **none — placeholder** ❌ |

### Organisation

| Route | Screen | API calls |
|---|---|---|
| `/org` | org console (learner org_admin + platform-admin picker) | `orgMembers`, `orgReport`, `orgRevokeMember`, `orgRoster`, `adminListOrgsPage` (admin path only) |

### Admin

| Route | Screen | API calls |
|---|---|---|
| `/admin/overview` | cross-org overview | `adminOverview` |
| `/admin/analytics` | learning + support analytics, audit, batch progress | `adminLearningAnalytics`, `adminSupportAnalytics`, `adminAuditEvents`, `adminLedgerHealth`, `adminLessonCatalog`, `adminListStudents`, `adminPreviewBatchProgress`, `adminCommitBatchProgress` |
| `/admin/students` | student provisioning | `adminListStudents`, `adminGetLearnerDetail`, `adminAccessAction`, `adminClassifyEntitlement`, `getSupportCaseDetail` |
| `/admin/capacity` | capacity posture | `adminCapacitySummary`, `adminCapacityBenchmarks` |
| `/admin/coupons` | coupon management | `adminListCoupons`, `adminCreateCoupon`, `adminDeactivateCoupon` |
| `/admin/orgs` | organisation management | `adminListOrgs`, `adminCreateOrg`, `adminUpdateOrg` |

---

## 6. Feature support matrix

Legend: ✅ end-to-end · ⚠️ partial / caveat · ❌ missing · ❓ depends on unverified live state.

| Feature | Frontend | API | Data | Verdict |
|---|---|---|---|---|
| Landing / marketing | ✅ | n/a | n/a | ✅ |
| Auth / session | ✅ | ✅ | ✅ | ✅ |
| Onboarding + DPDPA consent | ✅ | ✅ (`POST /profile/onboarding`) | ✅ (`profiles`, `consent_events`, `dpdpa_consents`) | ✅ |
| Profile edit | ✅ | ✅ | ✅ | ✅ |
| Preferences | ✅ | ✅ (`/me/preferences`) | ✅ (profile columns) | ⚠️ duplicate `/preferences` uses profile endpoint |
| Programme catalogue | ✅ | ✅ | ❓ `offers` table missing from migrations | ❓ |
| Programme detail / syllabus | ✅ | ✅ | ✅ (`programmes`, `modules`) | ✅ |
| Pricing | ✅ | ✅ (`server` pricing) | ✅ (`config/pricing`) | ✅ |
| Enrollment | ✅ | ✅ | ✅ | ✅ (see status mismatch) |
| Checkout (Razorpay) | ✅ | ✅ order + verify + webhook | ✅ (`payments`) | ✅ |
| Coupons | ✅ | ✅ validate + admin CRUD | ✅ (`coupons`, `coupon_quote`) | ✅ |
| Course / modules | ✅ | ✅ | ✅ | ✅ |
| Lessons | ✅ | ✅ | ✅ (`lessons`, parsed segments) | ✅ |
| Activities | ✅ | ✅ GET/PUT | ✅ (`activity_submissions`) | ✅ |
| Assessment (items/start/submit) | ✅ | ✅ | ✅ item bank + keys | ✅ |
| Mastery | — no UI | ✅ | ✅ | ⚠️ API-only |
| Progress | ✅ | ✅ | ✅ + `module_progress` view | ✅ |
| Capstone | ✅ | ✅ (`GET` + `POST`) | ✅ | ✅ (stale comment) |
| Viva (learner request) | ✅ | ✅ | ✅ | ✅ |
| Faculty capstone review | ❌ placeholder | ❌ no review endpoint | ✅ `rubrics` | ❌ |
| Certificates | ✅ | ✅ + public verify | ✅ | ✅ |
| Support / escalations | ✅ | ✅ (10 endpoints) | ✅ | ✅ |
| Faculty queue | ✅ | ✅ | ✅ | ✅ |
| Tutor | ✅ | ✅ (`/v1/relay`) | ✅ `sessions/chunks/signals` | ✅ |
| Billing | ✅ | ✅ | ✅ | ✅ |
| Org claim / membership | ✅ | ✅ | ✅ | ✅ |
| Org console (roster, members, report) | ✅ | ✅ | ✅ | ✅ |
| Admin overview | ✅ | ✅ | ✅ | ✅ |
| Admin learners / entitlements | ✅ | ✅ | ✅ | ✅ |
| Admin analytics + audit | ✅ | ✅ | ✅ | ✅ |
| Admin batch progress | ✅ | ✅ | ✅ | ✅ |
| Admin capacity | ✅ (read) | ✅ (read + write) | ✅ | ⚠️ benchmark POST has no UI |
| Admin coupons | ✅ | ✅ | ✅ | ✅ |
| Admin orgs | ✅ | ✅ | ✅ | ✅ |
| Admin payments verify | ❌ no UI | ✅ | ✅ | ⚠️ operational gap |
| Admin request onboarding | ❌ no UI | ✅ | ✅ | ⚠️ operational gap |
| Entitlement neutralize | ❌ no UI | ✅ | ✅ | ⚠️ operational gap |
| Programme interest | ❌ no UI | ✅ | ✅ (`programme_interest`) | ⚠️ unused |

---

## 7. Gaps and risks

### 7.1 `public.offers` is undefined — HIGH

- `academy-api/src/routes/offers.ts` runs `select` against `public.offers`.
- `academy-frontend/src/routes/programmes/index.tsx` calls `apiClient.getOffers()`.
- No `CREATE TABLE public.offers` exists in any of the 104 migrations, and `seed.sql` does not populate it.
- **Impact:** `GET /v1/offers` returns 500 on any environment where the table was not created manually; the programmes catalogue fails to load. The FDE-specific pages are static and unaffected.
- **Action:** either add a migration + seed for `offers`, or replace the endpoint with a query over `programmes` (which now exists as a table). Verify production first.

### 7.2 Enrollment status mismatch — MEDIUM

- `EnrollmentRepository` types `'pending_payment' | 'active' | 'cancelled'`.
- DB check (0022): `('enrolled','pending_payment','active','suspended','completed')`.
- **Impact:** any code path writing `'cancelled'` fails the check; `'enrolled'`, `'suspended'`, `'completed'` are legal in DB but absent from the TS union.
- **Action:** reconcile the TS union with the check constraint; decide whether cancellation is modelled as `suspended` or a new value added via migration.

### 7.3 Programme naming drift — MEDIUM

- `0022` originally constrained programmes to `foundations` / `practitioner` / `builder`.
- `20261104141849` scopes to `ai_governance` / `fde` (and `bundle` for `payments.sku`).
- `20261104225141` introduces a `programmes` table.
- **Impact:** legacy rows or unchanged code paths referencing the old names will fail checks or return empty catalogues.
- **Action:** document the canonical programme identifiers; backfill/retire old values.

### 7.4 Stale capstone comment — LOW

- `client.ts` claims "No read endpoint exists yet"; `GET /v1/capstone` is implemented and the capstone page already calls `getLatestCapstone`. Remove the comment.

### 7.5 Faculty review not implemented — MEDIUM

- `src/routes/faculty/review/route.tsx` renders an explicit "not yet available" card and makes no API calls.
- `rubrics` and `capstone_submissions` exist, but there is no API endpoint to list/score capstone submissions for faculty.
- **Impact:** the capstone review workflow is incomplete end to end.

### 7.6 Duplicate / conflicting preference route — LOW

- `/preferences` calls `putProfile`; `/account/preferences` calls the correct `getPreferences` / `putPreference`. Consolidate or redirect `/preferences`.

### 7.7 Endpoints without frontend — LOW

`POST /v1/admin/payments/:id/verify`, `POST /v1/admin/onboarding/:id/request-onboarding`, `POST /v1/admin/capacity/benchmarks`, `POST /v1/admin/students/:id/entitlement/:entitlementId/neutralize`, `GET /v1/orgs/:orgId`, `POST /v1/programmes/:slug/interest`, `POST /v1/consents`, `GET /v1/assessments/:attemptId/result`, `GET /v1/mastery/:lessonId`. Some are intentionally API-only operational tools; document which.

### 7.8 OpenAPI drift — MEDIUM

- `academy-platform/contracts/openapi.yaml`: 3 paths.
- `academy-api/docs/openapi.yaml`: 10 paths.
- Actual: 95 endpoints. Postman has 23 requests; `docs/api-responses/` has 6 fixtures.
- **Impact:** generated clients, onboarding, and external consumers cannot rely on the manifests. Treat route source as truth until regenerated.

### 7.9 Assessment design constraints (intentional, worth documenting)

- `GET /v1/assessments/:lessonId/items` deliberately returns availability only; questions come from `POST /start` bound to an `attempt_id`.
- `assessment_item_keys` is service-role-only (0057), so answer keys cannot leak through RLS.
- Only `POST /submit` can set `progress.status='completed'`, enforced by `progress_guard`.
- Attempt TTL and pass gate are configured in `config/assessment.ts`.

---

## 8. Recommendations (priority order)

1. **Resolve `public.offers`** — add migration + seed or reimplement `/v1/offers` on `programmes`. Verify production schema first. *(blocks catalogue)*
2. **Reconcile enrollment status** — align TS union and DB check; add a migration if `'cancelled'` is a real state.
3. **Implement faculty capstone review** — add `GET /v1/faculty/capstone-submissions` + `POST .../review`, wire `faculty/review`. *(completes credential workflow)*
4. **Regenerate OpenAPI** from the 95 routes (or adopt a generator) and publish fixtures.
5. **Canonicalise programme identifiers** and document the mapping from legacy names.
6. **Clean up duplicates** — `/preferences`, capstone comment, unused consent/interest surfaces (or wire them).
7. **Add operator UI** for admin payments verify and onboarding requests if ops needs them; otherwise document as API-only.

---

## Appendix — evidence index

| Artefact | Location |
|---|---|
| Route registry | `academy-api/src/app.ts` |
| Domain routes (26) | `academy-api/src/routes/*.ts` |
| Admin routes (11) | `academy-api/src/routes/admin/*.ts` |
| Request schemas | `academy-api/src/types/contracts.ts` |
| Middleware | `academy-api/src/middlewares/{auth,rls,rbac,orgAccess,rateLimiter,validate}.ts` |
| Repositories (18) | `academy-api/src/repositories/` |
| Migrations (104) | `academy-platform/supabase/migrations/` |
| Seed | `academy-platform/supabase/seed.sql` |
| Offers gap | `academy-api/src/routes/offers.ts` |
| Enrollment status gap | `academy-api/src/repositories/EnrollmentRepository.ts`, migration `0022` |
| Pricing / assessment / onboarding config | `academy-api/src/config/{pricing,assessment,onboarding,programs}.ts` |
| API client map | `academy-frontend/src/lib/api/client.ts` |
| Frontend routes (44) | `academy-frontend/src/routes/` |
| Faculty review placeholder | `academy-frontend/src/routes/faculty/review/route.tsx` |
| Extracted indexes | `/tmp/api-routes.txt`, `/tmp/tables.txt`, `/tmp/schema-full.txt` |

---

## Analytics APIs for My Learning (M6 v1 — DEPLOYED)

**Deployed and verified live on 6 Nov 2026. Live sha: `c2b2f06` (academy-api commit). All 7 endpoints return 200 with valid session JWT, 401 without (expected for /v1/me/*).**

**Commits:** academy-api `c2b2f06` (feat: My Learning analytics APIs + time tracking) · academy-platform `df80110` (feat: M6 migrations).

**Risk_level fix deployed:** Completed learners (completion ≥ 100%) now show `risk_level:"none"`, `risk_reason:"Programme complete. No action needed."` — no longer risk-flagged. Risk union extended to `'none' | 'low' | 'medium' | 'high'`.

**Migration applied:** `20261106120000_me_analytics_foundations.sql` — created activity_log, certificates, skill_tags, and supporting indexes. Post-check: 70 progress rows timed/backfilled (7,148 min), 25 lessons tagged, all new columns/indexes present.

**Risk_level bug FIXED:** Completed learners now show `risk_level:"none"`. Verified live.

| # | Endpoint | Returns | Supports |
|---|---|---|---|
| 1 | `GET /v1/me/analytics` | `completion_percent`, `total_time_spent_minutes`, `streak_days`, `last_activity_at`, `average_assessment_score`, `active_learning_days` | Overall completion %, time spent, streak summary, last activity, avg score, active days |
| 2 | `GET /v1/me/streak` | `current_streak_days`, `longest_streak_days`, `is_active_today`, `last_active_date` | Streak, active days |
| 3 | `GET /v1/me/time-spent` | `total_minutes`, `by_module: [{module_id, title, minutes}]`, `by_lesson: [{lesson_id, title, minutes}]` | Time per lesson, time per module, ETA basis |
| 4 | `GET /v1/me/certificates` | `earned: [{id, title, issued_at}]`, `available: [{id, title, requirement}]`, `pending: [...]` | Certificates earned, available |
| 5 | `GET /v1/me/skills` | `skills: [{skill_name, mastery_level, lessons_completed, lessons_total}]` | Skill mastery summary, skill gap analysis |
| 6 | `GET /v1/me/insights` | `estimated_time_to_completion_days`, `risk_level: "low"|"medium"|"high"`, `risk_reason`, `recommendation` | ETA, risk indicator, predictive |
| 7 | `GET /v1/me/recommendations` | `recommended_next: [{lesson_id, title, reason}]` | Learning path recommendations |

**Design principle:** API returns computed answers, not raw data. Frontend should not need to aggregate multiple calls to draw a progress chart.

**Data sources:** Existing `module_progress` view, `GET /v1/progress`, `GET /v1/mastery/:lessonId`, assessment submissions, activity events. New tables/columns may be needed for time tracking and certificate tracking.

**19 analytics items covered:**
- **High (6):** completion %, module progress, assessment history, streak, last activity, certificates
- **Medium (9):** per-strand, ETA, avg score, mastery roll-up, re-attempt, time-per-lesson, time-per-module, active days, final score, skill summary, risk indicator
- **Low (4):** re-attempt rate, ETA, recommendations, skill gaps

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.3 | 2026-11-06 | **M6 analytics APIs DEPLOYED AND VERIFIED LIVE.** All 7 endpoints return 200 with valid JWT. Live sha `aa368ae` (m6). Migration `20261106120000_me_analytics_foundations.sql` applied. 70 progress rows timed, 25 lessons tagged. **Known issue:** completed learners risk-flagged as "high" — fix pending. | masterpod (Strategy & Capital) |
| v1.2 | 2026-11-06 | **M6 analytics APIs BUILT AND TESTED.** All 7 endpoints implemented in academy-api. 11/11 tests pass. `npm run build` clean. `npm run lint` 0 errors. Fixed pg@9 deprecation in getCertificates (sequential queries on pooled client). **DEPLOYMENT BLOCKED:** SSH to 15.252.127.16:22 timing out. Live API still at old sha `c421a605`. Fly app `quintt-academy-academy-api` not DNS-pointed. | masterpod (Strategy & Capital) |
| v1.1 | 2026-11-06 | Added Planned Analytics APIs section. 7 endpoints approved for My Learning. All 19 analytics items in scope. Insights/predictions are v1. | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-06 | Initial full audit. 95 endpoints, 42 tables, 44 frontend routes. Feature support matrix. Gap analysis with 10 findings. Recommendations in priority order. | opencode (audit) / masterpod (Strategy & Capital) (vault record) |
