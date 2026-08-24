# MindFleet Academy Phase 5 Discovery

## Decision status

Phase 5 is not yet implementation-ready as a frontend-only change. The current platform has an admin student-provisioning route, but it has no analytics API and no admin batch-progress API. Introducing either feature requires a reviewed backend contract and authorization/audit design before frontend wiring.

## Verified current capabilities

| Capability | Current evidence | Consequence |
|---|---|---|
| Admin student list/search | `GET /v1/admin/students` | Existing admin surface can be extended with derived student rows only after backend contract review |
| Admin access grant | `POST /v1/admin/students/:studentId/grant-access` | Existing mutation is single-student and audited; it is not a batch operation |
| Student progress read | `GET /v1/progress` through `ProgressRepository.getProgress` | Current read is scoped to the authenticated learner’s own progress |
| Student progress write | Student-facing progress route and repository transition guard | Arbitrary admin writes are not currently supported |
| Completion authority | Assessment engine writes `completed` and mastery | Admin tooling must not set completion or mastery directly |
| Audit log | Immutable `public.audit_log` with append-only trigger | Any operator batch action must append an auditable event |
| Analytics endpoints | None; canonical Phase 2 scope marks analytics backend endpoints as stubbed | Frontend analytics cannot use real data yet |
| Batch progress endpoints | None | Frontend cannot safely implement batch mutation without backend support |

## Product and governance implications

The requested Phase 5 cannot be implemented safely by adding client-side calculations or direct database access. Analytics must be computed server-side from tenant-scoped data and must expose only approved aggregate or learner-level fields. Batch progress management must preserve the existing state machine: `not_started → in_progress → completed`, with `completed` remaining assessment-engine authoritative. The default safe operation is therefore a bounded, explicit batch transition to `in_progress`; setting completion, mastery, resetting progress, or deleting progress must be separate reviewed capabilities and must not be silently included.

## Proposed implementation contract

### Read-only admin analytics

Introduce a tenant-scoped admin endpoint such as `GET /v1/admin/analytics/learning` with explicit period and programme/module filters. The initial response should contain only server-derived aggregates: enrolled learners, active learners, completed learners, lesson completions, completion rate, and module-level progress distribution. It should return a stable `generated_at` timestamp and query metadata, but no fabricated or frontend-only numbers.

### Batch learner progress management

Introduce a preview-first workflow rather than a direct bulk write:

1. `POST /v1/admin/progress/batch/preview` accepts explicit student IDs, explicit lesson IDs or a bounded filter, and an allowed action.
2. The preview returns affected count, skipped count, invalid-transition count, and a deterministic operation summary.
3. `POST /v1/admin/progress/batch/commit` requires the preview operation ID, an idempotency key, an explicit confirmation, and the expected affected count.
4. The initial allowed action is `mark_in_progress`; it must never mark lessons completed or set mastery.
5. Every committed operation appends one immutable audit event containing actor, tenant, operation ID, selection scope, action, counts, and timestamp.
6. The server enforces a hard batch-size limit and rejects stale previews or changed affected counts.

The frontend should provide dry-run preview, explicit confirmation, progress status, partial-failure reporting, and an audit reference. It must never issue per-learner mutation loops from the browser.

## Risks requiring approval

| Risk | Why it matters | Required control |
|---|---|---|
| Incorrect completion or mastery | Could invalidate certificates and commercial learner records | Keep completion assessment-authoritative; prohibit mastery writes |
| Tenant leakage | Admin analytics may expose another tenant’s learner data | Tenant scope in every query and route-level admin gate |
| Duplicate bulk writes | Retries can repeat an operation | Idempotency key and operation ledger |
| Silent partial failure | Operators may assume all learners changed | Preview counts, commit result, skipped/failed lists, audit reference |
| Performance amplification | N×M per-learner writes can overload the API | Set-based SQL or bounded server-side batches; no browser loops |
| Misleading analytics | Client-derived aggregates may diverge from authoritative data | Server-side aggregation and generated-at metadata |

## Phase 5 gate

Proceed to implementation only after confirming that the above contract is the intended first release. If approved, implement the API and database operation ledger first, then the frontend analytics and batch-management surfaces. Update the Vault with the approved contract and every implementation/release decision in parallel.


## Implementation status — 2026-08-20

The Phase 5 contract was approved and implemented across the three required repositories on the isolated branch `feat/phase5-admin-analytics-batch-progress`. No changes were pushed to or made directly on `main`.

| Repository | Commit | Implemented scope | Release status |
|---|---|---|---|
| `academy-api` | `1300135` | Tenant-scoped `GET /v1/admin/analytics/learning`; preview-first `POST /v1/admin/progress/batch/preview`; idempotent/audited `POST /v1/admin/progress/batch/commit`; bounded validation and admin authorization | Prepared; deployment not executed |
| `academy-frontend` | `0923054` | Admin Analytics & Ops route; server-derived KPI and module distribution views; selectable learners and lessons; Preview → Confirm & audit workflow; admin navigation entry; typed API client methods | Prepared; deployment not executed |
| `academy-platform` | `b1731db` | Migration `0038_admin_batch_progress_operations.sql` for the operation ledger and audit support | Prepared; migration application not executed |

### Frontend implementation decisions

The new route is `/admin/analytics` and is admin-gated through the existing route context. It loads analytics, student records, and lesson selections independently from the API. The batch operation is intentionally constrained to `mark_in_progress`; the browser never loops individual mutations. The operator must select explicit learner and lesson IDs, request a server preview, inspect affected/skipped/invalid counts and preview expiry, then confirm a single commit with a generated idempotency key. Success reports the affected count and audit action. Completion, mastery, reset, and delete operations are not exposed.

### Validation evidence

`academy-api`: `npm run build` passed. `academy-frontend`: `pnpm typecheck` passed, `pnpm build` passed, and `git diff --check` passed. The generated TanStack route tree includes `/admin/analytics`. No deployment was performed from the sandbox; controlled deployment remains an OpenCode/release-operator action after review of the exact SHAs and migration ordering.

### Required deployment ordering and post-deploy verification

Apply the platform migration before enabling the API routes. Deploy the API commit and verify health, authenticated admin analytics, preview, commit, duplicate commit behavior, stale-preview rejection, and tenant isolation. Deploy the frontend commit only after the API and migration are available. Verify the admin route, empty selections, bounded selection limits, preview expiry messaging, audit reference, and learner regression paths. Record deployed image/release identifiers and rollback targets in the operations register before closing Phase 5.

### Open risks

The current frontend lesson selector loads module details in parallel and omits any detail request that fails; this keeps the admin surface resilient but means an incomplete lesson inventory can be presented unless the API exposes a stronger aggregate contract later. The deployment gate must therefore include a count reconciliation between the module catalog and the selectors before any production batch operation is authorized. Analytics are aggregate-only in the first release and should not be treated as a learner-level reporting system.


## Complete lesson catalog follow-up — 2026-08-20

The incomplete frontend module-detail fan-out was replaced with an atomic tenant-scoped admin catalog endpoint. The API endpoint is `GET /v1/admin/lesson-catalog`. It returns module and lesson identifiers, titles, sequences, generated timestamp, module count, and lesson count only. It does not expose lesson content, assessments, learner progress, mastery, or tenant identifiers.

The endpoint uses the existing authentication, RLS, rate-limit, and admin-role middleware. Tenant scope is derived from the authenticated user claims. The database query is set-based and ordered by module sequence, lesson sequence, and lesson ID. API failure is fail-closed: the route returns an error envelope rather than a partial catalogue.

The admin analytics frontend now calls one catalog endpoint instead of independently loading module details with `Promise.allSettled`. A missing or failed catalog request therefore prevents the operator from seeing a potentially incomplete lesson selector. The batch preview and commit endpoints remain the final authority for tenant ownership, transition validity, idempotency, and audit behavior.

| Repository | Branch | Commit | Validation |
|---|---|---|---|
| `academy-api` | `feat/phase5-complete-lesson-catalog` | `18614822f7a4bc7a0eaa8043828b93271243b5d8` | `npm run build` passed; diff check passed |
| `academy-frontend` | `feat/phase5-complete-lesson-catalog` | `d4c00b033faeb604b4437a44a6847306bb5877d4` | `pnpm typecheck` passed; `pnpm build` passed; diff check passed |

These are follow-up commits derived from the committed Phase 5 branches. They have not been pushed or deployed. No platform migration was added because the endpoint uses existing module and lesson tables; an index migration should be considered separately only if query-plan evidence requires it.

Before production activation, test authenticated admin access, student/faculty rejection, tenant isolation, complete counts, ordering, empty-tenant behavior, non-content response shape, database failure handling, and the complete Preview → Confirm → Commit → Audit workflow. The frontend must not enable batch selection if the catalog request fails.


## Production deployment acceptance — 2026-08-20

OpenCode reported Phase 5 production deployment as **ACCEPTED** after resolving an API regression in the admin student list. Migration `0038_admin_batch_progress_operations` was applied through the production API machine connection and verified in `schema_migrations` as version `0038`; the operation ledger table was confirmed with RLS and three admin policies.

| Component | Deployed release | Exact reported commit | Rollback |
|---|---|---|---|
| Platform | Migration `0038_admin_batch_progress_operations` | `b1731db275b271e27198d02b5cf341a5d1500385` | Database rollback procedure required; do not delete applied migration history |
| API | Fly.io release `v20`, image `mindfleet-academy-api:59100ef` | `59100ef3c67d4447a6cfd001450a91980ca49f34` | API `v18`, `0de37b7` |
| Frontend | Fly.io release `v24`, image `mindfleet-academy-frontend:d4c00b0` | `d4c00b033faeb604b4437a44a6847306bb5877d4` | Frontend `v23`, `ed6b584` |

The API follow-up commit `59100ef` normalized the Supabase Auth Admin response shape in `students.ts` and restored resilience handling after smoke testing found `GET /v1/admin/students` returning HTTP 500. The remote API branch `feat/phase5-complete-lesson-catalog` now points to `59100ef3c67d4447a6cfd001450a91980ca49f34`, one commit ahead of the sandbox checkout used during implementation.

Reported smoke tests passed for health, lesson catalog, forbidden-field exclusion, unauthenticated guard, analytics, empty batch validation, and admin student listing. The catalog returned 2 modules and 25 ordered lessons. The governed E2E operation passed: preview affected one lesson, commit succeeded, repeat commit was rejected as already committed, re-preview returned zero affected records, two in-progress progress records were verified, and `ADMIN_BATCH_PROGRESS_COMMITTED` was present in the audit trail.

The deployment is accepted subject to normal post-release monitoring. The Vault record must be reconciled with the final OpenCode deployment report if the release identifiers or machine records differ from the values above.


## Capacity and curriculum-readiness assessment — 2026-08-20

A potential 5,000+ enrolment cohort over 30 days was assessed. This equates to approximately 167 enrolments per day and a theoretical rolling active cohort of approximately 500–833 learners for a three-to-five-day completion window. These are not concurrent request counts and do not constitute a capacity guarantee.

Current topology evidence: API `mindfleet-academy-api` is configured as `shared-cpu-1x` with 2 GB RAM in `bom`; frontend is configured as one shared vCPU and 1 GB RAM per machine in `sin`, with two frontend machines reported in release v24. The API `pg` pool is configured with `max: 20`, and the RLS middleware holds a database client and transaction through each request. The rate limiter uses an in-memory fallback when `REDIS_URL` is absent, which is not a reliable shared limiter after horizontal API scaling.

The sandbox Fly CLI was not authenticated, so live CPU, memory, concurrency, throttling, and machine-count telemetry could not be measured directly. The assessment report is therefore a topology and risk assessment, not a measured maximum-user claim. A controlled load test at 100, 250, and 500 concurrent learner sessions is required before accepting a college launch profile.

Curriculum evidence: the accepted production catalog reported 2 modules and 25 ordered lessons; the platform repository contains 10 Tier 1 and 15 Tier 2 seed lesson files. The canonical Vault Delivery Toolkit contains the 10 Tier 1 session files but does not contain standalone Tier 2 session files S01–S15 in the expected Tier2 folder. Tier 2 content exists in platform seed history and is runtime-loaded according to deployment evidence, but its canonical source reconciliation and enterprise content-QA sign-off remain pending.

The existing admin batch operation `mark_in_progress` must not be used to publish unfinished curriculum. Content readiness requires a separate reviewed release manifest with states such as draft, reviewed, published, and blocked.


## Admin capacity observability implementation — 2026-08-20

Approved scope implemented on isolated branches: a read-only `/admin/capacity` frontend surface, sanitized admin capacity API, and append-only benchmark evidence ledger. Benchmark execution remains external through k6/OpenCode/CI; no Fly credentials or deploy controls are exposed to the browser.

API routes added under `/v1/admin/capacity`: `GET /summary`, `GET /benchmarks`, and admin-only `POST /benchmarks` for controlled external evidence ingestion. The summary exposes sanitized runtime posture, readiness gates for 25/100/250/500 VUs, metric freshness state, and the latest benchmark. The frontend uses only the two read endpoints.

Platform migration `0039_admin_capacity_benchmark_runs.sql` creates a tenant-scoped, append-only benchmark ledger with immutable evidence fields, tenant/admin RLS, insert actor binding, uniqueness on `(tenant_id, run_id)`, and no update/delete policy. It does not alter learner progress or the existing batch-progress ledger.

Validation: API `npm run build` passed; frontend `pnpm typecheck` and `pnpm build` passed; route tree registered `/admin/capacity`; `git diff --check` passed. Live Fly metrics remain `unavailable` until a server-side metrics adapter or sanitized snapshot is configured.

Implementation SHAs:
- API `feat/admin-capacity-observability`: `e6f0ba206535f33735a2b118e1cfcb54236a7abf`
- Frontend `feat/admin-capacity-observability`: `d331ac0ba78483c64ff43fa0ab4975eb4df881a7`
- Platform `feat/admin-capacity-observability`: `210ab834b36c4c194b4ca94b9c22725282f1a89c`

Deployment remains gated: apply migration 0039 first, deploy API, verify admin summary/history and benchmark ingestion, then deploy frontend. Production deployment is not performed by this implementation step.


## Follow-up: Free Preview and Self-Paced Learner Edition — 2026-08-24

### Approved product policy

The first two Tier 1 lessons of the AI Governance Programme are authenticated free previews. Lesson 3 onward requires an active enrollment. The API remains authoritative; anonymous access is not introduced. This policy is implemented through explicit module access policy rows rather than a permanent lesson-sequence hardcode.

### Platform implementation

Migration `0040_lesson_preview_access_policy.sql` adds `public.module_access_policies` with tenant-safe RLS, an explicit `preview_lesson_count`, and active-enrollment enforcement after the preview boundary. The current seeded tenant's Tier 1 module is configured with `preview_lesson_count = 2`; Tier 2 is configured with zero preview lessons. Migration `0041_self_paced_tier1_sessions_01_02.sql` adds nullable `lessons.learner_content` and replaces the learner payload for Sessions 1–2 with self-paced editions while preserving the original facilitator content in `lessons.content` for provenance and future live cohorts.

### API implementation

The lesson endpoint now evaluates preview policy and active enrollment server-side. Preview lessons return sanitized lesson content with access metadata; locked lessons return structured `402 PAYMENT_REQUIRED` without content. Module detail responses include learner-specific preview and lock metadata for each lesson. The API prefers `learner_content` when available and falls back to canonical `content`.

### Frontend implementation

The module screen displays `Free preview` and `Enrol to unlock` states. Locked lessons are non-navigable from the module list. The lesson player presents a clear enrolment CTA at the preview boundary. The lesson parser now supports typed activity schemas, and the activity renderer supports guided select, short-text, textarea, checklist, classification, reflection, and multi-part response fields. Sessions 1–2 activity prompts now state what the learner must enter and distinguish individual practice from classroom facilitation.

### Validation

API build, frontend typecheck, frontend build, route generation, and diff checks passed. The API test suite was attempted; four environment-dependent suites were blocked because the sandbox does not contain the required production/test environment variables, while seven tests passed. No production deployment occurred.

### Isolated branches and exact SHAs

- API: `feat/free-preview-self-paced-sessions` — `2a0608396bd8b1e2fb57e6155d2e33a366bcfe3a`
- Frontend: `feat/free-preview-self-paced-sessions` — `936cade42f64210e60a5f84bf745e3c8d62a9d71`
- Platform: `feat/free-preview-self-paced-sessions` — `2b6d30b76ac3372a0d986118b68741aad4f75e6c`

All three branches were pushed to GitHub. Deployment requires controlled application of migrations `0040` and `0041`, followed by API deployment, frontend deployment, and preview/paywall regression verification.

### Remaining release gates

Before production enablement, verify the exact migration results, authenticated preview access for Lessons 1–2, `402` content exclusion for Lesson 3+, active-enrollment access for later lessons, cross-tenant policy isolation, progress sync for preview learners, structured activity rendering, mobile accessibility, and curriculum QA sign-off for the learner editions.


## Release correction: Migration 0041 SQL defect — 2026-08-24

The first controlled deployment attempt for the free-preview/self-paced release was correctly halted. Migration `0040_lesson_preview_access_policy.sql` applied and was verified in production. Migration `0041_self_paced_tier1_sessions_01_02.sql` failed before completion because each `UPDATE public.lessons` statement omitted two closing parentheses for the nested `jsonb_build_array(...)` and outer `jsonb_build_object(...)` expressions. PostgreSQL returned `syntax error at or near WHERE` and Supabase transaction handling rolled the migration back; `0041` is not recorded and `lessons.learner_content` remains absent in production.

The defect was reproduced locally with PostgreSQL parser behavior and confirmed by static parenthesis analysis. The approved API and frontend SHAs were not deployed because the mandatory migration gate failed. Production remains on API v21 and frontend v27; migration `0040` is inert until the new API ships.

The platform migration was corrected by adding the missing closers to both statements and adding `scripts/check_migration_0041.py` for static balance validation. The corrected platform branch remains isolated and was pushed with the new SHA:

- Platform: `feat/free-preview-self-paced-sessions` — `77c67c8ccdfcad65176f78afd9481f817f5fcbd4`

The API and frontend branch SHAs remain unchanged and are valid only after the corrected migration passes the release pipeline. OpenCode must restart from exact-SHA verification, run the complete API test suite, apply `0041` through `supabase db push`, verify the column and seeded learner content, then deploy API and frontend in order. The release remains **REJECTED / NOT DEPLOYED** until that rerun is accepted.


## Release correction 2: JSONB argument parity — 2026-08-24

The first migration correction balanced parentheses but exposed a second defect during real PostgreSQL execution: the added closing parentheses were placed at the end of each UPDATE rather than at the nested activity boundaries. PostgreSQL then reported `jsonb_build_object(): argument list must have even number of elements`.

The migration was corrected again by closing the nested `fields`/activity JSONB expressions at the activity boundaries and retaining only the proper closing of the outer `segments` array and frontmatter object at statement end. Static checks now confirm balanced statements and even key/value argument counts for every `jsonb_build_object` call.

Updated platform branch:

- `feat/free-preview-self-paced-sessions` — `81c2e1f2f470378037197cdc05df7155c623f954`

This is the new required platform SHA for the next deployment rerun. API `2a0608396bd8b1e2fb57e6155d2e33a366bcfe3a` and frontend `936cade42f64210e60a5f84bf745e3c8d62a9d71` remain unchanged and were not deployed. Production state remains: migration `0040` applied, migration `0041` absent and rolled back, API/frontend on existing releases.


## Free-preview/self-paced deployment status — migration applied, API release billing-blocked — 2026-08-24

OpenCode rerun passed all pre-production gates. Platform branches and exact SHAs were verified; both static migration checkers passed; the full API suite passed with 7 test files and 49 tests, with integration tests executed and no skips. The migration dry-run listed only `0041_self_paced_tier1_sessions_01_02.sql`.

Migration `0041` was then applied successfully to production and verified. Production now records migrations `0040` and `0041`; `module_access_policies` and `lessons` exist; RLS is enabled on `module_access_policies`; `lessons.learner_content` exists; WS-T1-S01 learner content is 3,942 characters; WS-T1-S02 learner content is 4,819 characters; and preview policy rows are Tier 1 = 2 and Tier 2 = 0.

The API image was built and pushed successfully at API SHA `2a0608396bd8b1e2fb57e6155d2e33a366bcfe3a`, image `registry.fly.io/mindfleet-academy-api:2a060839`, digest `sha256:59acad5e5fa82d9e116630cb842cadde814a8c7fa72d8d168da73171abfe001c`. Fly.io refused release creation with HTTP 403 because the account has overdue invoices. No API release was created, no machine changed, and production remains API v21 on the existing image. The frontend was not deployed because API acceptance was correctly gated behind the failed release creation.

Current status: **migration applied; application release BLOCKED by external Fly.io billing; production learner behavior unchanged; no frontend deployment.** Resume by creating the API release from the already staged image after billing is cleared, then execute API acceptance, frontend deployment, frontend acceptance, and preview progress-sync verification. Do not bypass Fly release creation without explicit separate authorization.
