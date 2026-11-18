---
title: "Academy API As-Is Audit"
type: source-audit
status: completed-read-only
audit_date: 2026-11-18
repository: academy-api
audited_branch: arena/d25201e9-academy-api
audited_commit: 6c84d444211e07495154bc76d26aa6f3c3f73d41
classification: Hybrid IP
access: internal-restricted
scope: [source, static-analysis, safe-local-inspection]
exclusions: [source-changes, database-access, aws-access, deployment, secret-values, learner-data]
tags: [quintuple-academy, academy-api, as-is, audit, production-live-baseline]
---

# Academy API As-Is Audit

> **Audit disposition.** Read-only source assessment only. This report is a durable input to the
> Academy production-live completion plan; it is not a remediation plan, a production root-cause
> assertion, or authority to change source, database, AWS, DNS, IAM, deployment, or configuration.
> Where this source report differs from later verified browser/EC2/RDS evidence, the verified live
> evidence in the active delivery tracker remains authoritative.

## 1. Audit control record

| Control | Result |
|---|---|
| Repository | `academy-api`, local checkout `/home/user/academy-api` |
| Current branch | `arena/d25201e9-academy-api` |
| Exact HEAD | `6c84d444211e07495154bc76d26aa6f3c3f73d41` |
| `git status --short` | No output: clean working tree. |
| Remote/tracking | Remote name `origin` exists. `git status -sb` showed only the current branch, with no upstream or ahead/behind count. Remote freshness was not checked. |
| Execution | Read-only Git metadata, tracked-file inventory, local source inspection, static route extraction and test-file counting. No application code was executed. |
| Test result | Not run, not “passed.” No repository-root `node_modules` directory was found. CI also requires a database bootstrap and another checkout. |
| Exclusions | No install, build, lint, test runner, token generation, database initializer, migration, Docker invocation, Git network operation, production probe, connector access or deployment. No `.env` contents, Postman environments, recorded responses, database rows or operational secret values were used. No report file was created in the API repository. |

## 2. Executive summary

1. **Verified live plus source match:** `HEAD` is exactly the supplied source SHA for
   `local/academy-api:cognito-6c84d44-arm64`. The route registry is therefore relevant to the
   incident. The word `cognito` in the tag is not evidence of an identity cutover.
2. **Source-observed learner boundary:** `/v1/me` is a small, unconditionally mounted router. It
   implements only `GET/PUT /preferences` and `GET /billing`; there is no general learner-analytics
   router under that prefix. The seven failing method/path pairs were not supplied to the audit, so
   seven individual diagnoses would be speculative.
3. **Verified contract:** `GET /v1/certificates` is both the supplied canonical live contract and an
   authenticated source route returning `{ certificates }`. Adding `/v1/me/certificates` is not
   justified by the audit evidence.
4. **Source-observed Admin boundary:** both failing Admin URLs are registered behind authentication,
   an RLS transaction and a database-backed Admin check. Both handlers read `public.entitlements`.
   A shared relation, column, role, or request-context discrepancy is worth checking; none is a
   proven cause from source alone.
5. **Important distinction:** `/v1/admin/audit/ledger-health` measures entitlement evidence, not
   migration-ledger health. Incomplete suspension/revocation evidence is designed to return a
   successful response with `healthy: false`, not a `500`.
6. **Persistence boundary:** product persistence uses `pg`, consistent with authoritative Aurora.
   Supabase has separate source uses for identity, optional Admin email enrichment and certificate
   storage. Neither those uses nor CI auth emulation identifies the product database as Supabase.
7. **Release gap:** `/health` reports process status and a build stamp, not database readiness. CI
   builds a synthetic database from a particular Platform branch. Neither proves that the Admin
   queries work under the deployed role on the live baseline.
8. **Decision:** begin with exact frontend calls, redacted request-correlated failure
   classifications, and a narrow Platform-contract comparison. There is no evidence requiring a
   database change, seven new endpoints, a network change, or an identity-provider cutover.

## 3. Repository and runtime architecture inventory

| Boundary | Source and responsibility |
|---|---|
| Process | `src/server.ts` installs the Postgres identity-mapping adapter, initializes scoped JWT signing, then serves Hono through `@hono/node-server`. SIGINT/SIGTERM close HTTP and then the pool. Importing the app for tests is not equivalent to starting this server. |
| HTTP composition | `src/app.ts` constructs one Hono app. Order: global 2 MiB body limit → CORS → request-ID/timing logger → explicitly mounted routers. `/v1` is part of individual mount strings, not an ingress rewrite. `/health` and `/metrics` sit outside it. |
| HTTP boundaries | `src/routes/` and `src/routes/admin/` own parsing, status codes, response shapes and substantial inline SQL. `src/middlewares/` supplies bearer auth, transaction context, RBAC, org access, validation and route-specific rate limiting. There is no universal authenticated wrapper around the whole app. |
| Domain and persistence | `src/repositories/` covers users/profiles, orgs, lessons, activity submissions, voiceovers, progress, assessments, enrollment, payments, coupons, certificates, support, signals and audit. `src/services/` covers assessment, certificate generation, Tutor credentials, payment provider, voiceover signing, notifications and telemetry. Not every handler goes through a repository. |
| Shared contracts | `src/contracts/orgs.ts`, `src/types/contracts.ts`, `src/config/`, `src/utils/`; OpenAPI and Postman artefacts are supplementary. Executable mounts and handlers are the evidence for route existence. |
| Toolchain | Single root npm manifest and lockfile; TypeScript, Hono, Zod, `pg`, Pino, Prometheus client, Vitest/Supertest. Scripts: development via `tsx` watch, build via `tsc`, start via Node, lint via ESLint and test via Vitest. No separate workspace packages appeared. |
| Delivery | Multi-stage Node 22 slim Dockerfile, production dependency install, compiled `dist`, RDS CA bundle, `GIT_SHA`, port 3000. `.github/workflows/`, `devops/pipelines/`, `fly.toml`, `certs/`, and `scripts/` are present; no tracked production Compose or Caddy definition appeared. |
| Ownership | API owns HTTP semantics, caller scoping and query assumptions. Platform owns authoritative schema/policies. Frontend owns actual requests/rendering; Tutor owns downstream inference; operations owns image selection, proxy, runtime bindings and rollback. |

Oversize bodies return 413. Unknown routes use a JSON `NOT_FOUND` fallback. Unhandled exceptions map
into JSON `INTERNAL_SERVER_ERROR` responses; the global handler includes `err.message`. Individual
handlers also return their own 4xx/5xx envelopes. A status number without a sanitized envelope or
request correlation does not identify the executing branch.

## 4. Live-baseline reconciliation

| Area | Known verified production baseline | Source observation | Status | Evidence |
|---|---|---|---|---|
| Image/source | `local/academy-api:cognito-6c84d44-arm64` maps to `6c84d444211e07495154bc76d26aa6f3c3f73d41`. | Exact `HEAD` match; Docker accepts a build SHA. | Aligned | Local Git; supplied image mapping; Dockerfile. |
| Runtime/ingress | Healthy EC2 Compose container; Caddy HTTPS → host 8000 → container 3000; public ingress restricted as supplied. | Container exposes 3000. No tracked authoritative external routing configuration. | Aligned on container port; unknown on ingress | Dockerfile, `server.ts`; supplied runtime evidence. |
| Persistence/ledger | Aurora PostgreSQL 17.9, existing production schema authoritative; supplied ledger head `20261116000000 harden_fde_activity_evidence`. | Postgres pool and SQL contracts; CI imports Platform migrations. No API-owned production migration ledger establishes object shape or effective access. | Aligned on engine; unknown on individual contracts | `config/db.ts`, CI, Admin SQL. |
| Authentication | Supabase Auth active; Cognito a controlled future option. | Explicit issuer dispatch supports both; source presence does not identify enabled runtime modes. | Aligned | `middlewares/auth.ts`, `auth/identityMapper.ts`. |
| Learner calls | Seven `/v1/me/*` 404s; canonical certificate list elsewhere. | Only three method/path registrations under `me`; canonical certificate list exists. | Mismatch between observed demand and available surface; exact pairs unknown | `routes/me.ts`, `routes/certificates.ts`. |
| Admin reads | Students and ledger-health return 500. | Both mounted; handlers and shared middleware have failure paths. | Mismatch in outcome, not registration | `routes/admin/{students,audit}.ts`. |
| Assets/mail | Avatar, certificate and voiceover buckets known; SES configured with failed custom MAIL FROM. | S3 voiceover signer, avatar-path persistence, Supabase certificate signer and mock notification service. | Unknown deployed use; not one common S3/SES implementation | `VoiceoverService.ts`, `CertificateService.ts`, `profile.ts`, `NotificationService.ts`. |
| Release route | Local ARM64 image verified live. | Publish workflow builds and pushes an ECR SHA tag; Fly and pipeline files also exist. | Unknown linkage, not contrary live evidence | `.github/workflows/publish.yml`, `fly.toml`, `devops/pipelines/`. |

## 5. Route and contract inventory

Paths below are relative to the indicated mount. “User” means bearer-authenticated with request-scoped
DB/RLS on product routes; “Admin” means auth → RLS → `requireRole(['admin'])`. Neither means every
authenticated principal may read every row. Test references identify related source tests, not successful
executions or necessarily full endpoint coverage.

| Route family | Registration and boundary | Expected contract / audit observation |
|---|---|---|
| Operations | `GET /health`, `GET /metrics`; no app bearer gate. | Process status/SHA and Prometheus exposition; mounted. |
| Learner me | `/v1/me`: `GET/PUT preferences`; `GET billing`; User plus tenant limiter and PUT validation. | Caller preferences and billing only. No seven-path regression identified; mounted but limited. |
| Profile/consent | `/v1/profile`: GET/PUT root, POST onboarding; `/v1/consents`: GET/POST root; User. | Own profile/names/avatar path/onboarding/consent. |
| Catalogue/FDE | `/v1/programmes`, offers and FDE syllabus/config. | Public discovery and interest, not learner analytics. |
| Learning/assets | `/v1/modules`, `/v1/lessons`, activity read/write and lesson voiceover; User/content/access checks. | Content, activity evidence, authorised audio access. |
| Progress/events | `/v1/progress`, `/v1/module-progress`, `/v1/mastery/:lessonId`, `/v1/events`, `/v1/signals`; User. | Learner progress/mastery/event writes; not interchangeable with a dashboard aggregate. |
| Assessment | `/v1/assessments` serving/start/submit/result actions; User. | Serving, attempt and result boundaries. |
| Capstone/viva/assessor | `/v1/capstone`, `/v1/viva`, `/v1/assessor`; user/staff checks vary. | Submission, request, assignment and adjudication are distinct actions. |
| Tutor/support | `POST /v1/tutor/relay`; `/v1/escalations` workflows. | Scoped Tutor turn and learner/staff support workflows. |
| Enrollment/payment | `/v1/enrollments`, payment verification and `/v1/coupons/validate`; User. | Client assertion alone is not settlement. |
| Provider webhook | `POST /v1/webhooks/razorpay`; raw-body provider signature, not learner JWT. | Capture/activation transaction and duplicate handling. |
| Certificates | `/v1/certificates`: list, `verify/:code`, `:enrollmentId`, controlled issue. | Canonical list response `{ certificates }`; controlled issuance. |
| Organizations | `/v1/orgs` claim/membership/roster/report actions. | Scoped org context, roster, membership and reporting. |
| Admin students | `/v1/admin/students` list/detail and access-modification actions; Admin. | Tenant list/detail; classification/correction are distinct from access modification. No direct test URL match found. |
| Admin analytics/audit | `/v1/admin/analytics/{learning,support}`, `/v1/admin/audit/{events,ledger-health}`; Admin. | Tenant aggregates, support statistics, audit events and entitlement health. No direct analytics or ledger-health URL match found. |
| Admin operations | overview, lesson catalog, batch progress, capacity; Admin. | Operational reads; preview distinct from commit. |
| Admin commercial/org/onboarding | payments, coupons, orgs and onboarding request; Admin. | Privileged payment/coupon/org/onboarding operations. |
| Email/avatar transfer | No dedicated email send, SES callback, or avatar upload/download controller found. | Notification stub and profile metadata are not delivery endpoints. |

## 6. Observed production-failure mapping

| Observed browser/API result | Candidate source path(s) | Source evidence | Most defensible conclusion | Evidence still required |
|---|---|---|---|---|
| Seven learner `/v1/me/*` 404s | `app.ts` mount/fallback; `me.ts`; sibling profile, progress, enrollment, certificate and org routers. | `me` implements preferences and billing only; mounts are unconditional. | A method/path outside those registrations has no corresponding `me` handler. This does not show seven downstream SQL failures or justify seven new routes. | Redacted seven-row browser manifest: method, normalized path, status, error code, request ID; frontend consumer and fields read. |
| `GET /v1/admin/students` 500 | `admin/students.ts` list, `rls.ts`, `rbac.ts`. | Tenant-filtered user query with lateral enrolment/entitlement selections; optional Supabase Admin email paging catches failures and continues. | Registered route. Check transaction setup, role helper and primary SQL before attributing the failure to auth email lookup. | Correlated sanitized error classification/SQLSTATE and handler stage; effective role, selected columns, read-policy metadata; intended roster population. |
| `GET /v1/admin/audit/ledger-health` 500 | `admin/audit.ts`; shared middleware. | Aggregates `public.entitlements` by tenant/status and evaluates suspension/revocation evidence fields; query catch emits a specific 500. | Failed query is plausible; deficient evidence should instead return counts and `healthy: false`. | Sanitized error envelope/SQLSTATE; Platform contract for columns, role visibility and intended health semantics. |
| Canonical `GET /v1/certificates` | `certificates.ts`, `CertificateService.ts`. | Protected root list and distinct detail/verify/issue contracts. | Use canonical route where frontend needs certificate listing; do not create an alias or infer storage failure. | Frontend call site and expected list shape; signing evidence only if downloads are implicated. |

## 7. Auth, authorization, tenant, and entitlement audit

- **Supabase:** bearer JWT validation selects accepted issuer, then verifies HS256 using the configured
  shared verifier or ES256/RS256 using cached issuer JWKS/key ID. Decoding for issuer dispatch is not
  signature verification. Missing tenant context normally fails closed. Tenant extraction has a
  `user_metadata` fallback; its governance cannot be established from source.
- **Cognito:** source accepts explicit issuer, RS256 and cached JWKS. Access tokens use `client_id`; ID
  tokens use audience. `public.identity_links` maps external subjects to internal principals;
  link-required and lazy-provisioning modes change treatment of unmapped subjects. A conditional
  default-tenant path exists for missing Cognito tenant claims. Do not enable these modes to diagnose
  Admin reads.
- **RLS:** `rls.ts` acquires a client, begins a transaction, switches locally to `authenticated`,
  publishes verified claims through transaction-local `request.jwt.claims`, then invokes downstream
  middleware. It commits on success and rolls back on error or HTTP status ≥400. Provisioning precedes
  the scoped transaction and has separate 500 paths.
- **RBAC:** Admin/trainer/assessor decisions invoke `public.is_admin()`, `public.is_trainer()` and
  `public.is_assessor(tenant)`, not merely a role string. A false decision yields 403; helper
  exceptions differ. Replacing a read with an unscoped pool or service role would invalidate the
  boundary.
- **Entitlements:** enrolment status, payment verification, entitlement classification and governed
  access changes are distinct. Access actions require confirmation/reason and audit writes.
- **Disclosure risk:** request logs contain method, path, status, duration and request ID. Some errors
  log exception objects/identifiers; mock mail logs recipient-related fields. The global 500 handler
  can echo exception messages. Incident evidence should use sanitized stage/error codes, not raw logs,
  SQL parameters, JWT claims or provider responses.

## 8. Persistence and Platform-contract audit

`src/config/db.ts` owns the `pg` pool, checked-out clients, transaction tracking and `withTransaction`.
Non-loopback connections request certificate verification; Docker supplies a regional RDS trust bundle.
A Supabase pooler warning in configuration is not evidence of a live Supabase database.

| Contract | API consumer and assumption |
|---|---|
| Admin learner analytics | `admin/analytics.ts` reads roster/enrolment/completion, progress/module/lesson joins, support/escalation statistics and daily series. These are API SQL read models, not proof of deployed learner analytics RPCs. |
| Admin incident paths | `students.ts` needs visible users, enrolment and entitlement rows plus specific columns; `audit.ts` needs entitlement evidence columns. A migration’s existence is weaker than deployed request-role access. |
| Identity/tenancy | `identity_links`, profile provisioning, role helpers, organisation predicates and request-claim interpretation. Function ownership/policies/privileges/signatures require Platform evidence. |
| Learning | Lesson/module, activity submission, voiceover, progress, module-progress, assessment and enrolment repositories form the content/evidence boundary. Protect writes and progress integrity while correcting reads. |
| Commercial/awards | Payment, enrolment, entitlement, audit and certificate records; coupon and viva routines. Certificate service has elevated internal operations, not a general read mechanism. |
| Org reporting | Org contracts/report utilities and `org_progress_report`; cannot be assumed to be a self-service learner read model. |
| External side effects | Request DB rollback does not undo HTTP/object upload. Razorpay repeats are handled; notification follows commit. Certificate storage/signing and DB references cross another non-atomic boundary. |

Migration discipline finding: `scripts/init-db.ts`, `scripts/init-test-db.ts`,
`migrate-lesson-segments.js` and CI auth bootstrap are not live acceptance procedures. CI references
Platform branch `fix/0083-s10-precondition`, not a recorded snapshot of the supplied live ledger. The
supplied ledger head and absence of live evidence for experimental `20261118000001`–`20261118000005`
stand; this audit does not show that those migrations are required, applied, or causal.

## 9. Integration and configuration-reference audit

Names below are references, not runtime values.

| Integration | Source reference/key names only | Intended purpose | Verified counterpart | Status / evidence gap |
|---|---|---|---|---|
| Aurora/Postgres | `DATABASE_URL`, `DB_POOL_MAX`, `NODE_EXTRA_CA_CERTS`. | Product SQL, pooling, TLS trust. | Aurora 17.9 / `academy-prod`. | Runtime credential, role membership and effective access were not inspected. |
| Platform | CI, init-test script and SQL in repositories/routes. | Shared tables, helpers, reporting and transactional contracts. | Existing live schema/ledger. | CI branch is not production attestation. |
| Supabase | `SUPABASE_URL`, `SUPABASE_JWT_SECRET`, `SUPABASE_SERVICE_ROLE_KEY`. | Identity verification, optional privileged email lookup, certificate storage/signing. | Current identity provider. | Product DB remains Aurora; deployed enrichment/storage use unverified. |
| Cognito | `AUTH_ACCEPTED_ISSUERS`, `COGNITO_ISSUER`, `COGNITO_JWKS_URL`, `COGNITO_APP_CLIENT_ID`, `COGNITO_REQUIRE_IDENTITY_LINK`, `LAZY_PROFILE_PROVISIONING`, `DEFAULT_TENANT_ID`. | Controlled verification/linking/provisioning. | Pool and `academy-web` client. | Resource exists; no cutover/callback test inferred. |
| Certificate/avatar | `CERTIFICATE_STORAGE_BUCKET`, `CERT_AUTO_ISSUE`, `REQUIRE_PROFILE_NAMES`, `avatar_path`. | Certificate issue/upload/sign and caller-scoped avatar reference validation. | Certificate/avatar buckets known. | Current signer uses Supabase Storage HTTP; profile handling does not prove S3 transfer. |
| S3 voiceover | `VOICEOVER_BUCKET`, `AWS_REGION`. | Presign private S3 reads for indexed lesson audio. | Voiceover bucket known. | Binding, object availability and runtime permissions unverified. |
| Email/SES | `NotificationService.ts`, webhook paths; no SES sender/configuration-set key found. | Mock notifications and capture notification after commit. | SES configured, MAIL FROM failed. | No demonstrated SES transport/durable send ledger/provider idempotency. |
| Tutor/Ollama/Mantle | `ACADEMY_TUTOR_URL`, `PSEUDONYM_SALT`, JWT/KMS reference names. | Mint scoped credentials and call Tutor with timeout/audit outcome. | No active model backend established. | Relay is not embedding/model host; ARN references do not prove managed signing. |
| Payments/webhooks | Razorpay key/webhook reference names. | Order/signature verification, activation and duplicate handling. | Payment baseline protected. | No provider calls/history inspected. |
| Jobs/queues/support | `REDIS_URL`, `escalation_queue`. | Rate limiting; persisted support work. | None verified. | Table/limiter does not prove worker/scheduler deployment. |
| Other external services | Trophy, Langfuse and Founder-alert key reference names. | Gamification, tracing, alerts. | None verified. | References are not proof of traffic/delivery. |
| Deployment/browser | `GIT_SHA`, `PORT`, `ALLOWED_ORIGINS`, `LOG_PRETTY`, release metadata references. | Build identity, listener, CORS, logs and operator metadata. | EC2 Compose/Caddy and supplied live image. | No Compose manifest, immutable digest or rollback record in checkout. |

## 10. Quality, testing, and release-readiness evidence

- **Inventory:** 43 `tests/*.test.ts` files covering auth/JWT, dual issuers, mapping/provisioning,
  TLS/RLS, organisation contracts, assessment, progress integrity, FDE onboarding, voiceover,
  payments/coupons, certificate signing/names/text, Tutor relay, health, OpenAPI, integration and
  consolidation E2E. Separate contract tests target tenant/write isolation and apparatus leakage.
- **Incident coverage:** literal-path search found no matches for `ledger-health`, Admin students or
  Admin analytics URLs. This does not rule out indirect coverage, but no direct regression was
  established.
- **Execution:** no pass/fail claim. Dependencies were absent locally. Install, CI bootstrap, Admin
  verification scripts or provider tests were outside audit constraints.
- **Build provenance:** Docker copies compiled code and RDS CA bundle, using `GIT_SHA` if supplied;
  no OCI revision label appears. Publish workflow stamps a short SHA and pushes ECR tag. That alone
  does not establish digest, architecture or promotion of the verified local image.
- **Operational visibility:** `/health` does not test auth, DB, Tutor, storage or role helpers;
  `/metrics` exposes the registry without app-layer auth shown. Request IDs are useful correlation
  handles. Healthy process/unrelated traffic do not establish Admin SQL success.
- **Release decision:** source provenance strongly maps routes but cannot promote a repair. Require
  contract-specific positive/negative checks plus a recorded deployable prior image. No networking or
  historical migration replay is justified.

## 11. Production-live completion gap list

| Priority | Specific activity | Why required | Owner | Dependency | Acceptance evidence | Release/rollback implication |
|---|---|---|---|---|---|---|
| Must now — learner | Reconcile seven exact method/path pairs with mounted contracts and fields each screen consumes. | Distinguishes wrong prefix/method from genuinely missing data. | Frontend + API | Sanitized browser manifest/call sites. | Seven-row disposition: canonical route, caller correction, or specified missing read contract. | Caller-only correction needs no API/DB release; retain canonical routes. |
| Must now — Admin | Identify first failing stage for each 500 independently. | Shared table is a clue, not a diagnosis. | API + operations | Sanitized request ID, handler/error class and SQLSTATE. | Failure assigned to auth/provisioning, transaction, RBAC, SQL or response assembly. | No production grant, bypass or deploy for diagnosis. |
| Must now — Platform comparison | Compare only the two SELECT projections, role helper and request context to approved baseline metadata. | Distinguishes missing column/signature from scope/visibility/API drift. | Platform + API | Metadata-only object/policy/role contract. | Compatibility result; roster and entitlement-health definitions agreed. | Prefer API compatibility; Platform gap separately reviewed. |
| Must now — bounded remediation | Specify learner read contract only for unmatched outcomes; change Admin query only if mismatch is proven. | Avoids duplicate routes, false zeroes and speculative schema work. | API with Frontend/Platform sign-off | Previous three activities. | Response, empty, tenant-denial and role-denial contracts defined. | Independently reversible reader/caller changes; no replay. |
| Before later release | Add incident-specific contract/regression checks in approved isolated environment. | Health/broad suites do not cover observed outcomes. | API QA + Platform | Synthetic fixtures/approved contracts. | Expected aggregate/list, legitimate empty, unhealthy evidence, non-admin denial and no cross-tenant rows. | Promotion gate; no fresh-schema replay substitute. |
| Before later release | Record candidate/prior immutable image identity, architecture, health SHA and rollback procedure. | Live local tag and ECR publication are different provenance paths. | Operations + API | Release manifest. | Candidate/prior identifiable; route smoke and rollback criteria documented. | Roll back image/caller independently; no DB rollback assumed. |
| Unresolved, not blocking | Keep identity cutover, mail, object-store convergence and Tutor backend selection separate. | No causal evidence links them to these routes. | Respective owners | Separate approved evidence. | Separate acceptance if scoped. | No bundled unrelated changes. |

## 12. Known-good behaviour and non-goals to preserve

Preserve current Supabase identity, tenant-scoped SQL, organisation boundaries, staff checks and
controlled access operations; do not use a privileged credential to make Admin lists appear to work.
Preserve learner content, AI Governance, FDE syllabus/activity evidence, assessments, progress and
preview/full-access boundaries. Preserve enrolment/payment verification, webhook duplicate handling,
audit evidence, canonical certificate list/issuance/verification and existing artifact semantics.

Non-goals: platform rebuild, empty-schema reconstruction, historical migration replay, direct grants,
manual production edits, DNS/SES/security-group change, identity cutover, or storage-provider switch
because similarly named resources exist.

## 13. Unknowns requiring separate evidence

| Question | Precise next evidence source |
|---|---|
| Which seven methods/paths failed and what does each screen need? | Redacted browser method/path/status/request-ID inventory and matching frontend source at deployed SHA. |
| Did each 500 originate before or inside handler? | Operations-provided sanitized request-correlated stage, error code and SQLSTATE; not raw exception payload. |
| Are columns/helpers/policies compatible with request role? | Platform metadata-only compatibility statement for `users`, `enrollments`, `entitlements`, `is_admin()` and transaction claim/role setup. |
| What counts as a student and meaningful entitlement health? | Approved Admin product contract and synthetic expected examples; no learner records. |
| Which assets/notification/Redis/Tutor/telemetry paths are truly bound? | Owner non-secret binding names and sanitized success/failure classifications. |
| How is local ARM64 image reproducibly promoted/restored? | Operations mapping source → build → immutable image → Compose deployment and prior known-good artifact. |
| What issuer/link/provisioning mode is active? | Identity-owner mode attestation and separate approved cutover plan. |

## 14. Evidence appendix

| Evidence | Safe source reference |
|---|---|
| Registry/middleware/status mapping | `src/app.ts:46–92` global setup; `:93` onward mounts, metrics, exception and not-found handling. |
| Process vs readiness | `src/server.ts:13` onward; `src/routes/health.ts:8–11`. |
| Learner contract | `src/routes/me.ts:24,64,99`; `src/routes/certificates.ts:17–38,56,86`. |
| Admin incident | `src/routes/admin/students.ts:32–78,88–149`; `src/routes/admin/audit.ts:51–82`. |
| Admin analytics | `src/routes/admin/analytics.ts:27–65,109–131`. |
| Identity/role | `src/middlewares/auth.ts`, `src/middlewares/rls.ts`, `src/middlewares/rbac.ts`, `src/auth/{identityMapper,jwksCache,provisioner}.ts`. |
| Transactions/providers/assets | `src/config/db.ts`; `src/routes/webhooks.ts`; `src/routes/relay.ts`; `src/services/CertificateService.ts`; `VoiceoverService.ts`; `NotificationService.ts`. |
| CI/provenance | `Dockerfile`; `.github/workflows/{ci,publish}.yml`; `package.json`; `package-lock.json`; `devops/contract-tests/`. |
| External migration identifiers | Supplied ledger head `20261116000000`; no supplied live evidence for `20261118000001`–`20261118000005`. |
| Commands run | `git branch --show-current`, `git rev-parse HEAD`, `git status`, remote/ls-files and local `ls`, `find`, `head`, `cat`, `sed`, `grep`, `rg`, `cut`, `sort`, `wc`, plus an in-memory Python regex scan. No application, test, migration or provider command. |

**READ-ONLY AUDIT COMPLETE — NO SOURCE, DATABASE, AWS, OR DEPLOYMENT CHANGE WAS MADE.**
