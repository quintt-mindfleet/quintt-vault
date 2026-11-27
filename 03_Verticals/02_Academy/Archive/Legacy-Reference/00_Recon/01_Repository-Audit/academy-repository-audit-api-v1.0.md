---
title: "Academy Repository Audit — Api"
type: audit
status: draft
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - masterpod
  - ctopod
  - pmopod
related:
  - "[[academy-repository-audit-summary-v1.0]]"
  - "[[academy-repository-audit-platform-v1.0]]"
  - "[[academy-repository-audit-tutor-v1.0]]"
  - "[[academy-repository-audit-frontend-v1.0]]"
  - "[[academy-repository-audit-infra-v1.0]]"
  - "[[academy-authorization-architecture-v1.0-superseded-2026-11-23]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/00_Recon/01_Repository-Audit/academy-repository-audit-api-v1.0.md"
tags: [academy, audit, repository-inventory, as-is]
---

> **Evidence boundary.** Founder-supplied OpenCode audit; repository and live-system findings have not been independently verified in this vault session. This is a source snapshot, not approval, proof of deployment or a system design. The source records an audit date of 2026-11-25, later than the vault intake date of 2026-11-23; preserve the source date pending clarification. Code paths refer to external Academy repositories, not files in this vault.

# 02 — academy-api Audit

**Audit date:** 2026-11-25<br>
**Repository:** `academy-api/`<br>
**Audit order:** 2 of 5 component reports.

## 1. Purpose and scope

`academy-api` is the main HTTP application for learner, trainer, assessor, organization and admin workflows. The package description calls it the "API Gateway, Auth, tenant enforcement, scoped-JWT minting, and Assessment Engine" (REPORTED: `academy-api/package.json:4`), while the README is only a short title and the same description (OBSERVED: `academy-api/README.md:1-3`). Source route registration is materially broader than that summary (OBSERVED: `academy-api/src/app.ts:100-137`).

This audit covers local source, config, tests, docs and workflow evidence only. No service was started, no test was run, no database or AWS/Cognito/S3/SES/Razorpay/Fly/Render endpoint was contacted, and no secret value was inspected.

## 2. Repository snapshot and audit limitations

**OBSERVED — Git metadata at audit time:**
- Branch: `main`
- Working tree: clean (`git status --porcelain` returned no entries)
- Latest commit: `2aee06537c6887506c870b9eae7ddce959087354`
- Commit date: 2026-11-23T11:47:48+05:30

**OBSERVED — limitations:**
- A compiled `dist/` tree exists but is gitignored and was not used as authoritative source (OBSERVED: `academy-api/dist/`, `academy-api/.gitignore:2`).
- Ignored local `.env` contains legacy Supabase-style variable names; only names were observed, never values (OBSERVED: `academy-api/.env:1-17`, `academy-api/.gitignore:3,6`).
- Database policies/functions referenced by middleware are not defined in this repository (OBSERVED: `academy-api/src/middlewares/rls.ts:36-47`, `academy-api/src/middlewares/rbac.ts:15-23`, `academy-api/src/middlewares/orgAccess.ts:5-8`).
- Finding labels: OBSERVED = local source/config/Git evidence; REPORTED = document claim not independently verified; UNKNOWN = not established from inspected evidence.

## 3. Technology, structure and major responsibilities

- Runtime stack is Hono v4 on `@hono/node-server`; runtime deps include AWS S3/S3-presigner/SES SDKs, `ioredis`, `jsonwebtoken`, `langfuse`, `pg`, `pino`, `prom-client`, `razorpay` and `zod` (OBSERVED: `academy-api/package.json:24-38`).
- Scripts support dev/build/start/lint/test; start is `node dist/server.js` and dev is `tsx watch src/server.ts` (OBSERVED: `academy-api/package.json:6-12`).
- Dev dependencies include ESLint, Prettier, TypeScript, tsx, Vitest, Supertest and Newman (OBSERVED: `academy-api/package.json:40-58`).
- Global middleware includes a 2 MB body limit, CORS allowlist, request ID/logging and an integration read-only guard (OBSERVED: `academy-api/src/app.ts:50-57`, `academy-api/src/app.ts:59-73`, `academy-api/src/app.ts:75-92`, `academy-api/src/app.ts:94-98`).
- Prometheus exposition is mounted at `GET /metrics` (OBSERVED: `academy-api/src/app.ts:139-144`).
- Runtime identity adapter is `PostgresIdentityMappingAdapter`; founder authority adapter is also swappable at startup/test boundaries (OBSERVED: `academy-api/src/server.ts:15-18`, `academy-api/src/auth/identityMapper.ts:72-84`, `academy-api/src/auth/founderAuthority.ts:96-106`).
- `Dockerfile` uses pinned base images, prod-only deps, a pinned RDS CA path and `GIT_SHA` build arg (OBSERVED: `academy-api/Dockerfile:1-32`).
- `fly.toml` declares a Singapore Fly app with HTTPS forced and a 2 GB VM, but no deploy command (OBSERVED: `academy-api/fly.toml:1-16`).

## 4. Implemented capabilities by business function

### 4.1 Route surface

**OBSERVED — route mounts in `src/app.ts:101-137`:**
- Health/profile/consent: `/health` (`:101`), `/v1/profile` (`:102`), `/v1/consents` (`:103`).
- Curriculum/progress: `/v1/modules` (`:104`), `/v1/lessons` (`:105`), `/v1/progress` (`:106`), `/v1/module-progress` (`:107`), `/v1/mastery` (`:108`), `/v1/events` (`:109`).
- Assessment/certification/tutor support: `/v1/assessments` (`:110`), `/v1/capstone` (`:111`), `/v1/viva` (`:112`), `/v1/assessor` (`:113`), `/v1/tutor/relay` (`:114`), `/v1/escalations` (`:115`).
- Enrollment/commerce/admin commerce: `/v1/enrollments` (`:116-117`), `/v1/bundle` (`:118`), `/v1/coupons` (`:119`), admin payments/coupons/students/analytics/batch-progress (`:120-124`).
- Organization/admin operations: `/v1/admin/orgs` (`:125`), `/v1/admin/overview` (`:126`), `/v1/orgs` (`:127`), `/v1/admin/lesson-catalog` (`:128`), `/v1/admin/capacity` (`:129`), `/v1/admin/audit` (`:130`).
- Other: `/v1/signals` (`:131`), `/v1/certificates` (`:132`), `/v1/webhooks` (`:133`), `/v1/programmes` (`:134`), `/v1/offers` (`:135`), `/v1/me` (`:136`), `/v1/admin/users` (`:137`).
- Capability labels above are inferred from route names; no per-route capability comments were observed in `app.ts`.

### 4.2 Learner profile, consents and learning progress

- Auth user context includes `sub`, `tenant_id`, `role`, `cognito_sub` and `founder_super_admin`, plus request-scoped user, issuer, DB client and request ID (OBSERVED: `academy-api/src/types/env.ts:5-28`).
- Tenant/session, citation, audit event and error-envelope Zod contracts are in-repo (OBSERVED: `academy-api/src/types/contracts.ts:3-31`, `academy-api/src/contracts/orgs.ts:1`).
- Profile, consent, module, lesson, progress, mastery and event routes are registered (OBSERVED: `academy-api/src/app.ts:102-109`).
- Public certificate verification is mounted under `/v1/certificates`; authenticated certificate retrieval and owner/admin/trainer download controls exist (OBSERVED: `academy-api/src/app.ts:132`, `academy-api/src/routes/certificates.ts:73-90`, `academy-api/src/routes/certificates.ts:103-119`, `academy-api/src/routes/certificates.ts:149`).

### 4.3 Assessment and retry controls

- Current pass gate is `ASSESSMENT_PASS_GATE = 0.90`, inclusive (OBSERVED: `academy-api/src/config/assessment.ts:22-26`, `academy-api/src/services/AssessmentService.ts:237-238`).
- Assessment draws require a minimum approved pool of 15 and issue attempts with a 60-minute TTL (OBSERVED: `academy-api/src/config/assessment.ts:20`, `academy-api/src/config/assessment.ts:28-34`).
- A failed attempt triggers a 600-second per-user/per-lesson retry cooldown; a pass does not (OBSERVED: `academy-api/src/config/assessment.ts:36-42`).
- Daily attempt cap is 5 in a rolling 24-hour window and counts abandoned/unsubmitted draws (OBSERVED: `academy-api/src/config/assessment.ts:44-52`).
- Assessment result response includes `mastery_pct`, `gate_met` and `progress_state`, and records score via repository (OBSERVED: `academy-api/src/services/AssessmentService.ts:250-268`).
- Earlier audit notes describing a 0.95 gate are stale relative to current source (OBSERVED: `_AUDIT/02_api.md:78-105` vs `academy-api/src/config/assessment.ts:26`).

### 4.4 Tutor relay, audit and escalation

- Tutor relay is mounted at `/v1/tutor/relay`; handler is `POST /` under that group (OBSERVED: `academy-api/src/app.ts:114`, `academy-api/src/routes/relay.ts:51`).
- Relay applies `authMiddleware`, `rlsMiddleware` and `tenantRateLimiter`, then validates session/query/style/history (OBSERVED: `academy-api/src/routes/relay.ts:18-27`).
- Tenant scope comes from canonical `user.tenant_id` with `app_metadata.tenant_id` fallback (OBSERVED: `academy-api/src/routes/relay.ts:51-55`).
- A 5-minute RS256 scoped JWT is minted with canonical `sub`, `tenant_id` and `scope: 'retrieval:read'`; mint failure aborts with 500 (OBSERVED: `academy-api/src/routes/relay.ts:57-68`).
- Relay proxies to the tutor turn endpoint at a named tutor-base URL with Bearer scoped JWT and tenant id in the body (OBSERVED: `academy-api/src/routes/relay.ts:77-90`).
- Groundable abstention codes are `no_chunks`, `low_score` and `scope_out`, requiring decision `abstain` (OBSERVED: `academy-api/src/routes/relay.ts:29-39`).
- Exact `503 tutor_unavailable` is handled as an error decision and audited before the 503 response (OBSERVED: `academy-api/src/routes/relay.ts:42-49`, `academy-api/src/routes/relay.ts:93-150`).
- Audit record is written before response; audit failure records a system error, triggers founder alert and withholds the response with 500 (OBSERVED: `academy-api/src/routes/relay.ts:167-215`, `academy-api/src/repositories/SystemErrorRepository.ts:12-18`, `academy-api/src/repositories/SystemErrorRepository.ts:42-64`).
- Groundable abstention creates an escalation row; escalation failure is logged non-fatal (OBSERVED: `academy-api/src/routes/relay.ts:217-231`).
- Tutor relay response contract is documented in response JSON, including `audit_ref` and `escalation_triggered` (REPORTED: `academy-api/docs/api-responses/AP-E4-E5.json:92-119`).

### 4.5 Payments, coupons, enrollments and webhooks

- Enrollment, bundle and coupon routes are mounted (OBSERVED: `academy-api/src/app.ts:116-119`).
- Razorpay SDK creates orders and fetches payments; missing credentials are warned and fail on use (OBSERVED: `academy-api/src/services/RazorpayService.ts:18-27`, `academy-api/src/services/RazorpayService.ts:33-52`).
- Razorpay webhook/checkout signatures are verified with HMAC-SHA256 and `timingSafeEqual` (OBSERVED: `academy-api/src/services/RazorpayService.ts:57-98`).
- Metadata webhook path applies signature, amount/currency checks, transaction and idempotent duplicate handling (OBSERVED: `academy-api/src/routes/webhooks.ts:33-46`, `academy-api/src/routes/webhooks.ts:84-105`, `academy-api/src/routes/webhooks.ts:150-183`, `academy-api/src/routes/webhooks.ts:243-247`).
- Payment webhook uses `withTransaction` rather than a user RLS transaction (OBSERVED: `academy-api/src/routes/webhooks.ts:33-66`).
- SES notification is invoked post-commit and errors are swallowed, deliberately not rolling back payment state (OBSERVED: `academy-api/src/routes/webhooks.ts:212-221`).
- A `payment.failed` branch appears after an unconditional return and is unreachable as written (OBSERVED: `academy-api/src/routes/webhooks.ts:254-263`).
- Admin payment verification route exists (OBSERVED: `academy-api/src/routes/admin/payments.ts:24-30`, `academy-api/src/routes/admin/payments.ts:31-60`).

### 4.6 Trainer, assessor, admin, org and capacity workflows

- Escalation queue/detail/message/claim/reopen/resolve require trainer or admin roles (OBSERVED: `academy-api/src/routes/escalations.ts:53-69`, `academy-api/src/routes/escalations.ts:105`, `academy-api/src/routes/escalations.ts:131`, `academy-api/src/routes/escalations.ts:145`, `academy-api/src/routes/escalations.ts:159`).
- Assessor routes rely on assignment-scoped RLS; assignment creation and viva-state routes use admin/trainer checks (OBSERVED: `academy-api/src/routes/assessor.ts:17`, `academy-api/src/routes/assessor.ts:31`, `academy-api/src/routes/assessor.ts:35`, `academy-api/src/routes/assessor.ts:61`).
- Admin route groups mount `authMiddleware`, `rlsMiddleware` and `requireRole(['admin'])` (OBSERVED: `academy-api/src/routes/admin/payments.ts:31`, `academy-api/src/routes/admin/coupons.ts:23`, `academy-api/src/routes/admin/students.ts:32`, `academy-api/src/routes/admin/analytics.ts:14`, `academy-api/src/routes/admin/batch-progress.ts:25`, `academy-api/src/routes/admin/orgs.ts:16`, `academy-api/src/routes/admin/overview.ts:24`, `academy-api/src/routes/admin/lesson-catalog.ts:18`, `academy-api/src/routes/admin/capacity.ts:26`, `academy-api/src/routes/admin/audit.ts:10`, `academy-api/src/routes/admin/onboarding.ts:11`).
- Capacity endpoint reports status `unavailable` / source `not_configured` when no metrics backend is configured (OBSERVED: `academy-api/src/routes/admin/capacity.ts:80-99`).
- Release/build metadata for capacity includes named variables only (OBSERVED: `academy-api/src/routes/admin/capacity.ts:80-94`).

## 5. Interfaces with other components and external services

- **Database:** `pg` pool reads named `DATABASE_URL`; TLS is disabled only for loopback hosts and non-loopback hosts require `rejectUnauthorized` (OBSERVED: `academy-api/src/config/db.ts:4-19`, `academy-api/src/config/db.ts:26-70`). Dockerfile installs and exports a pinned RDS CA path (OBSERVED: `academy-api/Dockerfile:19-22`).
- **Cognito:** bearer tokens are verified with RS256 using configured issuer/JWKS/app client settings; see section 6.
- **Tutor:** scoped retrieval JWT and proxy call to named tutor base URL (OBSERVED: `academy-api/src/routes/relay.ts:57-90`).
- **S3/private storage:** real AWS SDK Get/Put/Delete against validated keys with injectable client (OBSERVED: `academy-api/src/services/PrivateStorageService.ts:1-18`, `academy-api/src/services/PrivateStorageService.ts:34-58`). Certificates, avatars and voiceovers use private buckets (OBSERVED: `academy-api/src/services/CertificateService.ts:105-115`, `academy-api/src/routes/me.ts:47-85`, `academy-api/src/services/VoiceoverService.ts:1-35`).
- **SES:** real SES v3 send in enabled mode; explicit no-op in disabled/read-only mode; incomplete config fails closed (OBSERVED: `academy-api/src/services/NotificationService.ts:1-27`, `academy-api/src/services/NotificationService.ts:39-80`).
- **Razorpay:** real order/payment APIs and signature verification (OBSERVED: `academy-api/src/services/RazorpayService.ts:18-98`).
- **KMS:** `KmsService` is a stub/simulated fetch with named env-key fallback; no KMS provider call was observed (OBSERVED: `academy-api/src/services/KmsService.ts:4-12`, `academy-api/src/services/KmsService.ts:22-33`).
- **JWT signing:** RS256 signer generates an ephemeral key at construction and falls back to ephemeral rotation if persistent key load fails (OBSERVED: `academy-api/src/services/jwt.ts:17-39`, `academy-api/src/services/jwt.ts:77-88`).
- **Telemetry:** Langfuse SDK is used only when named keys are present; otherwise trace/metric falls back to a logger stub (OBSERVED: `academy-api/src/services/TelemetryService.ts:2-31`).
- **Metrics:** real `prom-client` registry and counters/histograms; `/metrics` is unauthenticated (OBSERVED: `academy-api/src/metrics/metrics.ts:1-57`, `academy-api/src/app.ts:139-144`).
- **Rate limiting:** real ioredis client when named Redis URL exists, otherwise in-memory LRU fallback (OBSERVED: `academy-api/src/middlewares/rateLimiter.ts:2`, `academy-api/src/middlewares/rateLimiter.ts:90-95`, `academy-api/src/middlewares/rateLimiter.ts:114-152`).
- **Founder alert:** system-error repository performs fire-and-forget fetch to named webhook (OBSERVED: `academy-api/src/repositories/SystemErrorRepository.ts:43-50`).
- No Bedrock, Titan or Comprehend SDK usage was observed in this repository (UNKNOWN outside repo).

## 6. Identity, authorization, tenant/data boundaries and safeguards

- Bearer extraction returns 401 for missing/invalid headers (OBSERVED: `academy-api/src/middlewares/auth.ts:606-623`).
- JWT is decoded before verification; raw issuer must equal configured Cognito issuer (OBSERVED: `academy-api/src/middlewares/auth.ts:629-657`).
- Verifier rejects non-RS256 algorithms and missing `kid`; uses JWKS URL from named env var or issuer-derived `.well-known/jwks.json`; calls `jwt.verify` with `algorithms: ['RS256']` and issuer (OBSERVED: `academy-api/src/middlewares/auth.ts:422-439`, `academy-api/src/middlewares/auth.ts:441-460`).
- JWKS cache is isolated per URL, refreshes on unknown `kid`, fails closed, and imports only usable `sig` JWKs (OBSERVED: `academy-api/src/auth/jwksCache.ts:14-23`, `academy-api/src/auth/jwksCache.ts:33-48`, `academy-api/src/auth/jwksCache.ts:59-89`).
- Required claims include `exp`, non-empty `sub`, and `token_use` of `access|id`; audience/client checks compare access `client_id` or ID `aud` to configured app client ID (OBSERVED: `academy-api/src/middlewares/auth.ts:478-489`, `academy-api/src/middlewares/auth.ts:491-534`).
- External identity is only issuer `cognito` plus `sub`; mapping joins `identity_links` to `users` to obtain canonical user ID, tenant and role (OBSERVED: `academy-api/src/auth/identityMapper.ts:4-17`, `academy-api/src/auth/identityMapper.ts:32-40`, `academy-api/src/auth/identityMapper.ts:47-69`).
- Unmapped identity returns 403 `IDENTITY_NOT_LINKED`; other auth failures return 401 with error text and token algorithm (OBSERVED: `academy-api/src/middlewares/auth.ts:666-683`).
- Tenant scope is the mapped canonical tenant, not raw JWT metadata; missing mapped tenant/role throws before founder resolution (OBSERVED: `academy-api/src/middlewares/auth.ts:536-549`).
- Founder resolution uses Cognito sub/email, mapped canonical user/tenant and a named bootstrap email; user context stores canonical `sub`, `tenant_id` and `role` (OBSERVED: `academy-api/src/middlewares/auth.ts:551-571`).
- RLS middleware requires an authenticated user, obtains tenant from user/app metadata, returns 403 when missing, opens a transaction, switches to `authenticated`, and publishes `sub`, tenant, role and Cognito sub via transaction-local `set_config` (OBSERVED: `academy-api/src/middlewares/rls.ts:9-20`, `academy-api/src/middlewares/rls.ts:24-38`, `academy-api/src/middlewares/rls.ts:39-49`).
- RLS transaction is rolled back on error/4xx and committed otherwise; DB client is released after handling (OBSERVED: `academy-api/src/middlewares/rls.ts:51-69`).
- RBAC is DB-authoritative through the RLS-gated client; `requireRole` checks DB `is_admin()`, `is_trainer()` and `is_assessor($tenant)`, with founder bypass and unmatchable unknown roles (OBSERVED: `academy-api/src/middlewares/rbac.ts:5-23`, `academy-api/src/middlewares/rbac.ts:25-71`).
- Founder authority uses DB `is_founder_super_admin()`; high-impact guard requires a named confirmation header and writes an audit row (OBSERVED: `academy-api/src/middlewares/founder.ts:8-27`, `academy-api/src/middlewares/founder.ts:29-76`).
- Founder bootstrap requires a verified email matching a named configured email, then binds and audits authority (OBSERVED: `academy-api/src/auth/founderAuthority.ts:108-141`).
- Org scope comes from route params `:orgId`/`:org_id`, not caller body; `requireOrgRole` uses org membership helpers on the RLS client, with founder/platform-admin bypass, 404 for non-member/unclaimed and 403 for wrong role (OBSERVED: `academy-api/src/middlewares/orgAccess.ts:5-11`, `academy-api/src/middlewares/orgAccess.ts:12-68`, `academy-api/src/routes/orgs.ts:298,416,450,501,562`).
- Integration read-only mode allowlists only enumerated GET paths and fails closed with 403 before auth/DB for non-allowlisted methods/paths (OBSERVED: `academy-api/src/middlewares/integrationAllowlist.ts:26-45`, `academy-api/src/middlewares/integrationAllowlist.ts:60-74`).
- Public/unauthenticated surfaces observed: `/health`, `/metrics`, certificate verification and Razorpay webhook signature path (OBSERVED: `academy-api/src/app.ts:101`, `academy-api/src/app.ts:139-144`, `academy-api/src/routes/certificates.ts:103-119`, `academy-api/src/routes/webhooks.ts:33-46`).
- CORS uses defaults plus named allowed origins and a preview regex; no wildcard origin was observed (OBSERVED: `academy-api/src/app.ts:59-73`).

## 7. Configuration and runtime dependencies — names only

- Validated config names include `NODE_ENV`, `PORT`, `DATABASE_URL`, `COGNITO_ISSUER`, `COGNITO_JWKS_URL`, `COGNITO_APP_CLIENT_ID`, `ACADEMY_FOUNDER_BOOTSTRAP_EMAIL`, `INTEGRATION_READ_ONLY`, `EMAIL_DELIVERY_MODE`, `SES_REGION`, `SES_EMAIL_SENDER`, `ACADEMY_TUTOR_URL`, `FOUNDER_ALERT_WEBHOOK_URL`, `PSEUDONYM_SALT`, `TROPHY_API_URL`, `TROPHY_API_KEY`, `COUPON_MAX_PERCENT`, `JWT_RS256_PRIVATE_KEY`, `JWT_RS256_PUBLIC_KEY`, `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET`, `CERTIFICATE_STORAGE_BUCKET`, `AVATAR_BUCKET`, `AWS_REGION`, `VOICEOVER_BUCKET`, `CERT_AUTO_ISSUE`, `CLIENT_COMPLETION_MODE`, `GIT_SHA`, `REQUIRE_PROFILE_NAMES`, `STALL_DAYS`, `ALLOWED_ORIGINS` (OBSERVED: `academy-api/src/config/env.ts:17-104`).
- Email delivery/SES/integration mode names are validated together and incompatible combinations are rejected at startup (OBSERVED: `academy-api/src/config/env.ts:32-40`, `academy-api/src/config/env.ts:105-119`).
- KMS variable names appear in code but not in validated config/example: `KMS_PRIVATE_KEY_ARN`, `KMS_PUBLIC_KEY_ARN` (OBSERVED: `academy-api/src/services/KmsService.ts:9`, `academy-api/src/services/KmsService.ts:23`).
- Langfuse variable names appear in code but not in validated config/example: `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_BASEURL` (OBSERVED: `academy-api/src/services/TelemetryService.ts:8-12`).
- Redis variable name appears in rate limiter/capacity code but not in validated config: `REDIS_URL` (OBSERVED: `academy-api/src/middlewares/rateLimiter.ts:90-95`, `academy-api/src/routes/admin/capacity.ts:80-94`).
- Workflow/secret names observed only: `PAT_TOKEN`, `AWS_DEPLOY_ROLE_ARN`, `AWS_REGION`, `COGNITO_ISSUER`, `COGNITO_APP_CLIENT_ID`, `SES_REGION`, `RDS_DATABASE_URL`, `RDS_TEST_DATABASE_URL`, `RENDER_DEPLOY_HOOK_URL`, `VERCEL_TOKEN`, `OPENAI_API_KEY`, `TUTOR_RENDER_DEPLOY_HOOK_URL` (OBSERVED: `academy-api/.github/workflows/ci.yml:51-62`, `academy-api/.github/workflows/publish.yml:11-14`, `academy-api/devops/pipelines/platform-deploy.yml:30-80`, `academy-api/devops/pipelines/api-deploy.yml:32`, `academy-api/devops/pipelines/frontend-deploy.yml:28`, `academy-api/devops/pipelines/tutor-deploy.yml:35,42`).
- No values, secret material, connection strings or account identifiers were inspected.

## 8. Relevant tests and evidence — existence only, not results

- Test script is `vitest run` (OBSERVED: `academy-api/package.json:11`); Vitest uses node environment, globals, 30-second timeout and `tests/**/*.test.ts` (OBSERVED: `academy-api/vitest.config.ts:3-13`).
- Auth/Cognito tests exist and stub identity/founder adapters and JWKS fetch (OBSERVED: `academy-api/tests/auth-cognito-only.test.ts:39-55`, `academy-api/tests/auth-cognito-only.test.ts:98`).
- RLS/transaction tests exist (OBSERVED: `academy-api/tests/rls.test.ts:1`, `academy-api/tests/rls-transaction-context.test.ts:1`).
- Org/tenant tests exist (OBSERVED: `academy-api/tests/org-scoping.test.ts:1`, `academy-api/tests/org-access.integration.test.ts:1`, `academy-api/tests/org-routes-authz.test.ts:1`).
- Payment/coupon/webhook tests exist (OBSERVED: `academy-api/tests/payment-activation.test.ts:1`, `academy-api/tests/bundle-webhook.test.ts:1`, `academy-api/tests/razorpay-fetch-regression.test.ts:1`, `academy-api/tests/coupons.test.ts:1`).
- SES tests mock the SDK (OBSERVED: `academy-api/tests/notification-ses.test.ts:3-19`).
- Private storage/bucket config tests exist (OBSERVED: `academy-api/tests/private-storage.test.ts:1-30`, `academy-api/tests/private-bucket-config.test.ts:1`).
- TLS/config/docs/voiceover/health test areas exist (OBSERVED: `academy-api/tests/database-tls.test.ts:1-40`, `academy-api/tests/integration-mode.test.ts:3-12`, `academy-api/tests/openapi.test.ts:5-24`, `academy-api/tests/c5-voiceover.test.ts:1`, `academy-api/tests/health.test.ts:1`).
- E2E/integration test files exist (OBSERVED: `academy-api/tests/consolidation.e2e.test.ts:1`, `academy-api/tests/integration.test.ts:1-3`).
- DB-dependent assessment tests are documented as self-skipping when DB unreachable (REPORTED: `academy-api/tests/assessment-serving.test.ts:17-18`).
- Contract-test Vitest config includes only `write-isolation.spec.ts`; `tenant-isolation.spec.ts` and `apparatus-leakage.spec.ts` exist outside include (OBSERVED: `academy-api/devops/contract-tests/vitest.config.ts:9`).
- CI triggers on push/PR to `main`, uses pinned pgvector PostgreSQL, checks out `academy-platform` via named PAT, runs npm ci/lint/build and later migrations plus `npm test` (OBSERVED: `academy-api/.github/workflows/ci.yml:1-7`, `academy-api/.github/workflows/ci.yml:24-38`, `academy-api/.github/workflows/ci.yml:45-63`, `academy-api/.github/workflows/ci.yml:65-78`, `academy-api/.github/workflows/ci.yml:132-149`).
- Publish workflow is manual, assumes AWS OIDC role, logs into ECR and pushes a Docker image with `GIT_SHA` build arg; no deploy step is present (OBSERVED: `academy-api/.github/workflows/publish.yml:4`, `academy-api/.github/workflows/publish.yml:11-20`).
- No tests, builds, lint or deploy steps were run during this audit.

## 9. Contradictions, incomplete areas and unknowns

1. **README understates scope:** README/package description is narrow, but 37 route mounts include payments, webhooks, orgs, admin, tutor, certificates and onboarding (OBSERVED: `academy-api/README.md:1-3`, `academy-api/src/app.ts:100-137`).
2. **OpenAPI deprecation/drift:** `docs/openapi.yaml` is explicitly deprecated and points to an external `@academy/contracts` SSOT; the external contract was not inspected (OBSERVED: `academy-api/docs/openapi.yaml:1-9`). Deprecated observed paths do not include `/v1/tutor/relay`, while response-contract docs do (OBSERVED: `academy-api/docs/openapi.yaml:18-224`, `academy-api/docs/api-responses/AP-E4-E5.json:92-119`).
3. **Relay error-code mismatch:** contract reports `INTERNAL_SERVER_ERROR` for 500; implementation returns `AUDIT_FAILURE` on audit failure (OBSERVED: `academy-api/docs/api-responses/AP-E4-E5.json:112-118`, `academy-api/src/routes/relay.ts:210-214`).
4. **Auth error detail:** 401 body includes internal error text and token algorithm; contract permissibility is UNKNOWN (OBSERVED: `academy-api/src/middlewares/auth.ts:678-683`).
5. **KMS/signing mismatch:** code describes simulated KMS and ephemeral fallback, while docs mention local startup key generation/rotation; production key source is UNKNOWN (OBSERVED: `academy-api/src/services/KmsService.ts:4-12`, `academy-api/src/services/jwt.ts:17-39`, `academy-api/src/services/jwt.ts:95-103`, REPORTED: `academy-api/docs/AP-E2-Retrieval-JWT.md:7-12`).
6. **Legacy Supabase residue:** ignored local `.env` and some test helpers retain legacy `SUPABASE_*` names while middleware enforces configured Cognito issuer (OBSERVED: `academy-api/.env:1-17`, `academy-api/tests/integration-config.test.ts:8-21`, `academy-api/tests/helpers/orgFixture.ts:31-32`, `academy-api/src/middlewares/auth.ts:655`).
7. **Test coverage exclusion:** contract-test config excludes existing tenant-isolation and apparatus-leakage specs from `include` (OBSERVED: `academy-api/devops/contract-tests/vitest.config.ts:9`).
8. **Unreachable branch:** Razorpay `payment.failed` branch appears after an unconditional return (OBSERVED: `academy-api/src/routes/webhooks.ts:254-263`).
9. **Deployment surface unknown:** Fly config, manual ECR publish, and non-GitHub Render/deploy pipeline files coexist; no deploy workflow in `.github/workflows`, and no evidence any config is live (OBSERVED: `academy-api/fly.toml:1-16`, `academy-api/.github/workflows/publish.yml:4-20`, `academy-api/devops/pipelines/api-deploy.yml:1,9-32`).
10. **Attestation limit:** source hashes and attested commit match local files, but no evidence proves the attested artifact is deployed (OBSERVED: `academy-api/release-ops/mvp-release-attestation.json:6-29`).
11. **UNKNOWN:** actual deployed values for all variable names, DB policy/function definitions, founder high-impact guard deployment, real KMS usage, Langfuse/Redis enablement, Grafana scraping, external contract state, Render hook activity, external RAGAS gate, and test/build/CI results.

## 10. Questions for later verification and related reports

Questions requiring separately authorised live/config verification:
- Which commit/image is actually deployed, and where: Fly, Render, ECR consumer or another target?
- Which Cognito/JWKS/app-client settings are deployed, and are legacy Supabase variables absent in runtime?
- Where do DB functions/policies for `is_admin()`, `is_trainer()`, `is_assessor($tenant)` and RLS live, and are they applied to the same DB the API uses?
- Is the RS256 signing key persistent and protected, or ephemeral at runtime?
- Does `/metrics` get scraped, and is its public exposure intended?
- Is Redis enabled, and are Langfuse keys configured in any environment?
- Is the deprecated OpenAPI file still used by Postman/QA despite the external SSOT claim?
- Were tenant-isolation and apparatus-leakage contract specs intentionally excluded?

Related audit reports:
- [[academy-repository-audit-summary-v1.0|_AUDIT/00_SUMMARY.md]]
- [[academy-repository-audit-platform-v1.0|_AUDIT/01_platform.md]]
- [[academy-repository-audit-tutor-v1.0|_AUDIT/03_tutor.md]]
- [[academy-repository-audit-frontend-v1.0|_AUDIT/04_frontend.md]]
- [[academy-repository-audit-infra-v1.0|_AUDIT/05_infra.md]]

## Vault intake changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Recorded Founder-supplied audit as draft evidence; added vault metadata and cross-report links. Source findings were not independently verified. |
