---
title: "Academy Repository Audit — Frontend"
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
  - "[[academy-repository-audit-api-v1.0]]"
  - "[[academy-repository-audit-tutor-v1.0]]"
  - "[[academy-repository-audit-infra-v1.0]]"
  - "[[academy-authorization-architecture-v1.0-superseded-2026-11-23]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/00_Recon/01_Repository-Audit/academy-repository-audit-frontend-v1.0.md"
tags: [academy, audit, repository-inventory, as-is]
---

> **Evidence boundary.** Founder-supplied OpenCode audit; repository and live-system findings have not been independently verified in this vault session. This is a source snapshot, not approval, proof of deployment or a system design. The source records an audit date of 2026-11-25, later than the vault intake date of 2026-11-23; preserve the source date pending clarification. Code paths refer to external Academy repositories, not files in this vault.

# 04 — academy-frontend Audit

**Audit date:** 2026-11-25<br>
**Repository:** `academy-frontend/`<br>
**Audit order:** 4 of 5 component reports.

This consolidated report supersedes the historical `_AUDIT/04_frontend-deployed.md`, `_AUDIT/05_frontend-local.md` and `_AUDIT/06_frontend-diff.md`. It audits current local source only; deployed runtime state remains UNKNOWN.

## 1. Purpose and scope

`academy-frontend` is the learner, faculty, organization and admin web application. It uses TanStack Start/Router with React 19 and calls the main API for profile, learning, assessment, payments, tutor relay, organizations, certificates and admin operations (OBSERVED: `academy-frontend/package.json:2-16`, `academy-frontend/src/routeTree.gen.ts:303-351`, `academy-frontend/src/lib/api/client.ts:1227-1751`).

No browser session, hosted environment, CI run, build, deploy or API call was exercised. No env value, credential, token content or learner data was inspected.

## 2. Repository snapshot and audit limitations

**OBSERVED — Git metadata at audit time:**
- Branch: `main`
- Working tree: clean (`git status --porcelain` returned no entries)
- Latest commit: `17266b2dd02b986ea9e22d79fd6f887ca6e911a1`
- Commit date: 2026-11-22T20:48:59+05:30

**OBSERVED — limitations:**
- Local `.env`, ignored local files and `dist/` artifacts exist; only variable names and artifact metadata were observed, never secret values (OBSERVED: `academy-frontend/.env:1-7`, `academy-frontend/.gitignore:11-15`, `academy-frontend/dist/client/assets/*.js`).
- Canonical vault documentation referenced by README/AGENTS is outside this repository and was not inspected (REPORTED: `academy-frontend/AGENTS.md:3-20`, `academy-frontend/README.md:5-18`).
- Deployed image, deployed commit, runtime env values and live API host are UNKNOWN.
- Finding labels: OBSERVED = local source/config/Git evidence; REPORTED = document claim not independently verified; UNKNOWN = not established from inspected evidence.

## 3. Technology, structure and major responsibilities

- Package is `academy-frontend`, pnpm `pnpm@11.5.2`; scripts include dev/build/start/typecheck/check/placeholder/token checks and hosted E2E (OBSERVED: `academy-frontend/package.json:2-16`).
- Runtime deps include TanStack Router/Start, React 19, AWS Amplify v6, Radix, Framer Motion, react-markdown, react-razorpay, CodeMirror and `srvx` (OBSERVED: `academy-frontend/package.json:18-47`).
- Dev deps include Playwright, Vitest, jsdom, Testing Library, Tailwind, TypeScript and Vite (OBSERVED: `academy-frontend/package.json:49-63`).
- Vite uses `tsconfigPaths()`, `tanstackStart()` and `react()`; dev port is 3000 (OBSERVED: `academy-frontend/vite.config.ts:30-35`).
- Router uses generated `routeTree`, scroll restoration and intent preloading (OBSERVED: `academy-frontend/src/router.tsx:4-12`, `academy-frontend/src/routeTree.gen.ts:7-9`).
- Docker build uses `VITE_*` build args, a BuildKit secret for Cognito names, Node 22 slim runner, production deps and `node server.mjs` (OBSERVED: `academy-frontend/Dockerfile:8-41`).
- `server.mjs` serves static files from `dist/client`, applies canonical/www redirect and lazily falls back to SSR from `dist/server/server.js` (OBSERVED: `academy-frontend/server.mjs:6-9`, `academy-frontend/server.mjs:14-22`, `academy-frontend/server.mjs:24-55`).
- Fly config declares port 3000, TLS/HTTP ports, min machines 1 and 1 shared CPU/1 GB VM (OBSERVED: `academy-frontend/fly.toml:14-33`).
- Styling uses Tailwind tokens, shadcn `base-nova`, Lucide, custom CSS and `cn()` via `twMerge(clsx(...))` (OBSERVED: `academy-frontend/tailwind.config.js:6-67`, `academy-frontend/components.json:2-24`, `academy-frontend/src/lib/utils.ts:1-5`).
- Current token CSS explicitly diverges from the v0.3 historical design-system block (OBSERVED: `academy-frontend/src/styles/tokens.css:1-29`).

## 4. Implemented capabilities by business function

### 4.1 Routes and navigation

- Generated full-path map contains 48 concrete route paths (OBSERVED: `academy-frontend/src/routeTree.gen.ts:303-351`).
- Learner/root routes include `/`, `/auth`, `/billing`, `/capstone`, `/certificate`, `/dashboard`, `/faculty`, `/my-learning`, `/onboarding`, `/org`, `/preferences`, `/pricing`, `/profile`, `/progress`, `/support`, `/tutor` and `/viva` (OBSERVED: `academy-frontend/src/routeTree.gen.ts:60-144`).
- Account routes are `/account/`, `/account/billing`, `/account/preferences` and `/account/profile` (OBSERVED: `academy-frontend/src/routeTree.gen.ts:145-164`).
- Admin routes are `/admin/analytics`, `/admin/capacity`, `/admin/coupons`, `/admin/orgs`, `/admin/overview` and `/admin/students` (OBSERVED: `academy-frontend/src/routeTree.gen.ts:165-194`).
- Nested routes cover `/auth/reset`, course/module/lesson/assessment, faculty children, `/onboarding/fde`, `/payment/$enrollmentId`, programme/programmes and certificate verification (OBSERVED: `academy-frontend/src/routeTree.gen.ts:195-301`).
- AppShell has explicit learner, faculty, admin and org navigation arrays and renders role-gated sections (OBSERVED: `academy-frontend/src/components/ui/AppShell.tsx:77-114`, `academy-frontend/src/components/ui/AppShell.tsx:760-808`).
- Generated route tree includes many paths not present in visible nav arrays; nav coverage is not a complete route inventory (OBSERVED: `academy-frontend/src/routeTree.gen.ts:62-299`, `academy-frontend/src/components/ui/AppShell.tsx:79-114`).

### 4.2 Learner onboarding, profile and learning

- `/` redirects anonymous users to `/auth`, incomplete onboarding to `/onboarding`, otherwise `/dashboard` (OBSERVED: `academy-frontend/src/routes/index.tsx:3-12`).
- Onboarding validates `returnTo`, loads profile, requires `record` consent, posts answers/version/consents, claims org, syncs session mirror and navigates (OBSERVED: `academy-frontend/src/routes/onboarding/route.tsx:11-24`, `academy-frontend/src/routes/onboarding/route.tsx:160-221`).
- `/my-learning` independently loads analytics, streak, time, certificates, skills, insights, recommendations, enrollments and curriculum so one failure leaves sections usable (OBSERVED: `academy-frontend/src/routes/my-learning/route.tsx:10-32`).
- Lesson routes redirect anonymous users to `/auth` with allowlisted `returnTo` (OBSERVED: `academy-frontend/src/routes/course/$courseId/module/$moduleId/lesson/$lessonId/index.tsx:43-44`).
- Lesson rendering includes markdown, content protection, progress, segment transitions and governance UI; protection blocks right-click/copy, blurs on tab-away and watermarks with student email, while explicitly not preventing screen recording (OBSERVED: `academy-frontend/src/components/lesson/ContentProtection.tsx:3-7`, `academy-frontend/src/components/lesson/ContentProtection.tsx:23-40`, `academy-frontend/src/components/lesson/ContentProtection.tsx:66-102`).
- `LessonMarkdown` uses `react-markdown` + `remark-gfm` and custom `pre`; no raw-HTML plugin or `dangerouslySetInnerHTML` was observed there (OBSERVED: `academy-frontend/src/components/lesson/LessonMarkdown.tsx:1-3`, `academy-frontend/src/components/lesson/LessonMarkdown.tsx:123-154`).
- Local preferences use browser storage for sidebar state, programme intro seen state, reading appearance, voice language and org claim state (OBSERVED: `academy-frontend/src/components/ui/AppShell.tsx:31-58`, `academy-frontend/src/lib/programme-intro.ts:2,14,22`, `academy-frontend/src/lib/appearance.ts:6,15,25`, `academy-frontend/src/lib/voice-language.ts:29-61`, `academy-frontend/src/lib/orgs/claim.ts:30-51`).

### 4.3 Assessment, capstone and viva

- Assessment panel loads availability, starts attempts, handles cooldown/daily caps and submits answers (OBSERVED: `academy-frontend/src/components/assessment/AssessmentPanel.tsx:73-107`, `academy-frontend/src/components/assessment/AssessmentPanel.tsx:119-164`).
- API client assessment methods cover availability, mastery, start and submit; start disables auth retry to avoid replay (OBSERVED: `academy-frontend/src/lib/api/client.ts:1402-1445`).
- Capstone/client methods cover latest capstone and submission; viva methods cover learner viva and request viva (OBSERVED: `academy-frontend/src/lib/api/client.ts:1447-1469`).

### 4.4 Payments, coupons, bundles and billing

- Public catalogue methods cover programmes, offers, bundle offer and syllabus (OBSERVED: `academy-frontend/src/lib/api/client.ts:1253-1265`).
- Coupon methods cover buyer validation and admin list/create/update/deactivate (OBSERVED: `academy-frontend/src/lib/api/client.ts:1487-1532`).
- Bundle order and Razorpay payment order/verify endpoints are wired; comments state server is authoritative for pricing and verification (OBSERVED: `academy-frontend/src/lib/api/client.ts:1534-1585`).
- Account and billing routes are generated under learner/account paths (OBSERVED: `academy-frontend/src/routeTree.gen.ts:60-144`, `academy-frontend/src/routeTree.gen.ts:145-164`).
- External invoice/receipt links use `target="_blank"` with `rel="noreferrer"` (OBSERVED: `academy-frontend/src/components/settings/SettingsPanels.tsx:322-326`, `academy-frontend/src/components/settings/SettingsPanels.tsx:385-389`).

### 4.5 Faculty, org, admin and support

- Faculty child routes include `/faculty/`, `/faculty/escalation-queue` and `/faculty/review` (OBSERVED: `academy-frontend/src/routeTree.gen.ts:833-853`, `academy-frontend/src/routeTree.gen.ts:985-999`).
- Org console visibility comes from `GET /v1/orgs/me`; frontend accepts `staff` or `org_admin`, non-revoked membership from API response (OBSERVED: `academy-frontend/src/lib/orgs/useOrgViewer.ts:5-10`, `academy-frontend/src/lib/orgs/useOrgViewer.ts:27-61`).
- Admin/student/support client methods cover list/detail, provision/revoke/suspend/classify, support cases/messages/claim/reopen/resolve, analytics, lesson catalog, batch progress, capacity and audit (OBSERVED: `academy-frontend/src/lib/api/client.ts:1587-1679`).
- Org and admin-org client methods cover claim, memberships, roster, report, revoke, list/create/update org and platform overview (OBSERVED: `academy-frontend/src/lib/api/client.ts:1681-1751`).
- Admin route files redirect non-admins to `/dashboard` for students, analytics, orgs, capacity, overview and coupons (OBSERVED: `academy-frontend/src/routes/admin/students/route.tsx:12-13`, `academy-frontend/src/routes/admin/analytics/route.tsx:13-14`, `academy-frontend/src/routes/admin/orgs/route.tsx:21-22`, `academy-frontend/src/routes/admin/capacity/route.tsx:11-12`, `academy-frontend/src/routes/admin/overview/route.tsx:15-16`, `academy-frontend/src/routes/admin/coupons/route.tsx:16-17`).
- Faculty route files and org console were observed without route-level `beforeLoad` guards (OBSERVED: `academy-frontend/src/routes/faculty/route.tsx:7-10`, `academy-frontend/src/routes/faculty/index.tsx:8-11`, `academy-frontend/src/routes/faculty/escalation-queue/route.tsx:12-15`, `academy-frontend/src/routes/faculty/review/route.tsx:8-11`, `academy-frontend/src/routes/org/route.tsx:33-48`).

### 4.6 Tutor UI

- Tutor feature flag reads `VITE_TUTOR_ENABLED`; source comment ties exposure to an LLM gateway/litellm path (OBSERVED: `academy-frontend/src/lib/tutor/config.ts:1-9`).
- `/tutor` source describes live relay usage with real citations/abstentions; `style_mode` is deferred and every turn sends the server default (OBSERVED: `academy-frontend/src/routes/tutor/route.tsx:11-16`).
- Tutor session ID is stored in `sessionStorage` under `academy-tutor-session-id` using `crypto.randomUUID()` (OBSERVED: `academy-frontend/src/routes/tutor/route.tsx:22-31`).
- Disabled flag renders "AI Tutor coming soon" (OBSERVED: `academy-frontend/src/routes/tutor/route.tsx:63-80`).
- Enabled tutor posts turns, renders markdown answers with `CitationChip`, and renders abstention/error states (OBSERVED: `academy-frontend/src/routes/tutor/route.tsx:92-129`, `academy-frontend/src/routes/tutor/route.tsx:160-187`).
- Tutor FAB is hidden when the flag is off or route is `/tutor`; otherwise it navigates to `/tutor` (OBSERVED: `academy-frontend/src/components/tutor/TutorFAB.tsx:11-16`, `academy-frontend/src/components/tutor/TutorFAB.tsx:21`).
- Client tutor relay endpoint is `/v1/tutor/relay`; history is truncated to last three entries (OBSERVED: `academy-frontend/src/lib/api/client.ts:1476-1485`).

## 5. Interfaces with other components and external services

- **API client:** hand-ported stopgap from local contracts with eventual generated `openapi-fetch` pattern; base from `VITE_API_BASE_URL`; bearer token attached; tenant ID is not sent in request bodies (OBSERVED: `academy-frontend/src/lib/api/client.ts:20-42`).
- **Auth:** AWS Amplify Cognito public app client with SRP, in-app screens and no Hosted UI in current source (OBSERVED: `academy-frontend/src/lib/auth/cognito.ts:16-27`, `academy-frontend/src/routes/auth/route.tsx:18-35`, `academy-frontend/src/lib/auth/cognito.ts:61-104`).
- **Session mirror:** advisory cookie carries four booleans for SSR shell/nav decisions; API remains authorization authority (OBSERVED: `academy-frontend/src/lib/auth/session.ts:17-37`, `academy-frontend/src/lib/auth/session-mirror.ts:3-16`).
- **API observability:** diagnostic events deliberately exclude access token, email, request body and response body (OBSERVED: `academy-frontend/src/lib/observability.ts:23-34`).
- **Tutor:** relay call to main API, not direct tutor service (OBSERVED: `academy-frontend/src/lib/api/client.ts:1476-1485`).
- **Payments:** Razorpay dependency and API-mediated order/verify methods; no claim of live payment configuration (OBSERVED: `academy-frontend/package.json:18-47`, `academy-frontend/src/lib/api/client.ts:1534-1585`).
- **Runtime:** Node/srvx static + SSR server behind Fly/ECR-style build artifacts; deploy liveness is UNKNOWN (OBSERVED: `academy-frontend/server.mjs:6-55`, `academy-frontend/Dockerfile:30-41`, `academy-frontend/fly.toml:14-33`, `academy-frontend/.github/workflows/publish.yml:3-25`).
- **Canonical host redirect:** server constants and `hostRedirect()` issue 301 for GET/HEAD and 308 otherwise to canonical host (OBSERVED: `academy-frontend/server.mjs:11-12`, `academy-frontend/server.mjs:24-40`).

## 6. Identity, authorization, tenant/data boundaries and safeguards

- Root `beforeLoad` resolves `hasSession`, `isFaculty`, `isAdmin` and `onboardingComplete` into route context (OBSERVED: `academy-frontend/src/routes/__root.tsx:17-21`).
- Root renders `SessionSync` and shell branch; no-shell list is pathname-only and explicitly not an auth boundary (OBSERVED: `academy-frontend/src/routes/__root.tsx:43-57`, `academy-frontend/src/routes/__root.tsx:60-69`).
- Shell role gating uses `isFaculty`, `isAdmin` or API-derived `founder_super_admin`; org nav appears when `useOrgViewer` returns a viewer (OBSERVED: `academy-frontend/src/components/ui/AppShell.tsx:173-180`).
- Sign-out calls `signOutCurrentUser()`, clears the session mirror cookie, invalidates router and navigates to `/auth` (OBSERVED: `academy-frontend/src/components/ui/AppShell.tsx:165-171`, `academy-frontend/src/lib/auth/cognito.ts:231-249`).
- Cognito session includes access/ID tokens, user id, email, `cognito:groups` and `custom:role` (OBSERVED: `academy-frontend/src/lib/auth/cognito.ts:29-50`).
- `fetchCognitoSession()` reads tokens/claims; `getAccessToken()` returns bearer; `refreshAccessToken()` forces refresh once after 401; Hub events map sign-in/sign-out/token refresh (OBSERVED: `academy-frontend/src/lib/auth/cognito.ts:106-164`, `academy-frontend/src/lib/auth/cognito.ts:251-274`).
- Onboarding gate calls `GET /v1/profile`; 404 means onboarding required, but other failures fail open as complete (OBSERVED: `academy-frontend/src/lib/auth/session.ts:62-80`).
- Browser resolver derives roles from Cognito claims and writes the mirror; SSR reads the mirror and treats absent/stale/malformed as anonymous (OBSERVED: `academy-frontend/src/lib/auth/session.ts:39-60`, `academy-frontend/src/lib/auth/session.ts:82-117`).
- Mirror roles derive from lowercased `cognito:groups` values and `custom:role`; admin implies faculty (OBSERVED: `academy-frontend/src/lib/auth/session-mirror.ts:77-95`).
- Mirror cookie is client-written, not HttpOnly, `SameSite=Lax`, `Secure` only on HTTPS, and cleared with `Max-Age=0`; it is advisory and roles are ignored when `hasSession` is false (OBSERVED: `academy-frontend/src/lib/auth/session-mirror.ts:18-37`, `academy-frontend/src/lib/auth/session-mirror.ts:41-75`, `academy-frontend/src/lib/auth/session-mirror.ts:97-123`).
- `SessionSync` resyncs on boot/auth events, invalidates router when the four booleans change and swallows mirror failures (OBSERVED: `academy-frontend/src/lib/auth/SessionSync.tsx:6-13`, `academy-frontend/src/lib/auth/SessionSync.tsx:17-48`).
- API request attaches bearer token, content type and request ID, enforces timeout and performs one forced refresh after 401 (OBSERVED: `academy-frontend/src/lib/api/client.ts:1093-1139`).
- Retry policy applies only to read-only methods, max two retries, on `408`, `429` and `>=500` (OBSERVED: `academy-frontend/src/lib/api/client.ts:999-1029`).
- Blob requests use bearer token and one 401 refresh path for certificate downloads/avatar (OBSERVED: `academy-frontend/src/lib/api/client.ts:1195-1225`).
- `returnTo` values are allowlisted, with defaults for dashboard, FDE and pricing/checkout targets (OBSERVED: `academy-frontend/src/lib/auth/return-to.ts:1-22`).
- No explicit CSP/security headers were observed in `server.mjs`; platform/proxy-level headers were not checked (OBSERVED: `academy-frontend/server.mjs:6-55`).

## 7. Configuration and runtime dependencies — names only

- Required production build names are `VITE_API_BASE_URL`, `VITE_COGNITO_REGION`, `VITE_COGNITO_USER_POOL_ID` and `VITE_COGNITO_USER_POOL_CLIENT_ID`; build guard throws when missing (OBSERVED: `academy-frontend/vite.config.ts:10-24`).
- Documented names include `VITE_AUTH_GOOGLE_ENABLED`, `VITE_TUTOR_ENABLED`, `VITE_ORG_MOCK_ENABLED` and `VITE_GIT_SHA` (OBSERVED: `academy-frontend/.env.example:12-37`).
- Local ignored env contains legacy names `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY` and `VITE_API_URL` (OBSERVED: `academy-frontend/.env:1-7`, `academy-frontend/.gitignore:11-15`).
- API client fallback dev host is hardcoded but not a secret; production base comes only from the named variable (OBSERVED: `academy-frontend/src/lib/api/client.ts:39-42`).
- Docker/Fly build names include the four required `VITE_*` vars plus tutor/Google/Git SHA names; Cognito names are expected from BuildKit secret id `academy_frontend_prod_cognito` (OBSERVED: `academy-frontend/Dockerfile:9-27`, `academy-frontend/fly.toml:5-12`).
- E2E names include `E2E_BASE_URL`, `E2E_API_URL`, `EXPECT_API_SHA`, Cognito names, `E2E_COGNITO_ACCESS_TOKEN`, `E2E_QA_EMAIL` and `E2E_QA_PASSWORD` (OBSERVED: `academy-frontend/e2e/env.ts:3-18`).
- Script-only names include `FE_URL`, `API_ORIGIN`, `E2E_DB`, `EXPECT_FE_HEAD`, `EXPECT_FE_BRANCH`, `EXPECT_API_HEAD`, `EXPECT_API_BRANCH`, `CONTENT_APPROVED`, `QA_EMAIL`, `QA_PASSWORD`, `QA_ENV_FILE` and `ONLY` (OBSERVED: `academy-frontend/scripts/e2e-assessment.cjs:6,9`, `academy-frontend/scripts/e2e-ui1v-local.cjs:16-17,133-136,294`, `academy-frontend/scripts/e2e-org-console-stub.cjs:18-19,26-29`).
- No values, secrets, connection strings, tokens or account identifiers were inspected.

## 8. Relevant tests and evidence — existence only, not results

- Test frameworks/configs include Vitest with jsdom and `tests/**/*.test.tsx`, plus Playwright hosted/smoke/host-redirect/shell-overflow specs (OBSERVED: `academy-frontend/package.json:50-62`, `academy-frontend/vitest.config.ts:5-9`, `academy-frontend/e2e/playwright.config.ts:4-47`, `academy-frontend/e2e/host-redirect.config.ts:6-13`).
- 33 unit tests and 3 E2E specs were inventoried; representative areas include auth screens/guards/source boundaries, API auth headers, build-guard env, lesson phases/reliability, course navigation, bundle offer, capstone redesign, billing staff rebrand and app shell (OBSERVED: `academy-frontend/tests/*.test.tsx`, `academy-frontend/e2e/tests/*.spec.ts`).
- Hosted smoke spec waits for `/v1/tutor/relay` responses and checks hosted behavior; it was not run (REPORTED: `academy-frontend/e2e/tests/hosted-smoke.spec.ts:246,253`).
- Static guard scripts check banned placeholder names and token pairs (OBSERVED: `academy-frontend/scripts/check-placeholders.cjs:1-33`, `academy-frontend/scripts/check-token-pairs.cjs:1-103`).
- Build-guard test scans source for `import.meta.env.VITE_*` references and asserts `.env.example`, Cognito and Google names remain documented (OBSERVED: `academy-frontend/tests/build-guard-env.test.tsx:22-58`, `academy-frontend/tests/build-guard-env.test.tsx:39-44,61-93`).
- Publish workflow is manual `workflow_dispatch`, uses OIDC role assumption, logs into ECR and builds/pushes image with `VITE_*` build args and `GITHUB_SHA` (OBSERVED: `academy-frontend/.github/workflows/publish.yml:3-25`).
- Release attestation reports a different attested commit than current local HEAD; baked build metadata also differs (REPORTED: `academy-frontend/release-ops/mvp-release-attestation.json:1-26`).
- No tests, typecheck, build, lint or hosted E2E run were executed during this audit.

## 9. Contradictions, incomplete areas and unknowns

1. **Docs stale:** README/AGENTS claim canonical vault docs and Cloudflare Workers deploy, while current source uses Node/srvx + Fly/ECR-style artifacts; README also says "fresh scaffold / route stubs only" despite 48 generated routes and full screens (REPORTED: `academy-frontend/README.md:5-31`, `academy-frontend/AGENTS.md:19-27`; OBSERVED: `academy-frontend/fly.toml:1-33`, `academy-frontend/Dockerfile:1-41`, `academy-frontend/server.mjs:1-64`, `academy-frontend/src/routeTree.gen.ts:303-351`).
2. **API env-name drift:** local ignored env has `VITE_API_URL`, while source uses `VITE_API_BASE_URL` (OBSERVED: `academy-frontend/.env:7`, `academy-frontend/src/lib/api/client.ts:39-42`).
3. **Legacy auth residue:** local env keeps Supabase-style names and some comments retain GoTrue, while tests forbid Supabase/Resend/GoTrue in active source (OBSERVED: `academy-frontend/.env:1-4`, `academy-frontend/.gitignore:31,38`, `academy-frontend/src/routes/auth/route.tsx:28`, `academy-frontend/src/routes/auth/reset.tsx:3-4`, `academy-frontend/tests/auth-source-boundaries.test.tsx:24-61`).
4. **Cognito build-secret inconsistency:** Dockerfile requires a BuildKit secret and test forbids Cognito ARG/ENV, while Fly config and publish workflow pass Cognito build args without the observed secret mount (OBSERVED: `academy-frontend/Dockerfile:9-27`, `academy-frontend/tests/build-guard-env.test.tsx:72-81`, `academy-frontend/fly.toml:9-11`, `academy-frontend/.github/workflows/publish.yml:21-23`).
5. **Tutor flag inconsistency:** Fly config enables tutor flag, publish workflow omits it and source default is hidden (OBSERVED: `academy-frontend/fly.toml:7`, `academy-frontend/.github/workflows/publish.yml:20-25`, `academy-frontend/src/lib/tutor/config.ts:6-9`).
6. **Tutor route comment drift:** a source comment says `/v1/relay`; actual client call is `/v1/tutor/relay` (OBSERVED: `academy-frontend/src/routes/tutor/route.tsx:11`, `academy-frontend/src/lib/api/client.ts:1477-1482`).
7. **API host inconsistency:** Fly config and publish workflow document different API hosts; live host is UNKNOWN (OBSERVED: `academy-frontend/fly.toml:6`, `academy-frontend/.github/workflows/publish.yml:20`).
8. **Deployed version unknown:** attested commit, local HEAD and baked build SHA differ; `dist/client/build.json` expected by Dockerfile was absent from observed tree (OBSERVED: `academy-frontend/release-ops/mvp-release-attestation.json:6-25`, `academy-frontend/Dockerfile:28`).
9. **Design-token drift:** docs claim exact v0.3 token/no-warn/two-font conventions, while current config/token CSS defines warn/danger, three fonts and an unmapped `font-sans` use (OBSERVED: `academy-frontend/AGENTS.md:127-141`, `academy-frontend/tailwind.config.js:34-35,43-47`, `academy-frontend/src/styles/tokens.css:1-29,67-82`, `academy-frontend/src/routes/__root.tsx:86`).
10. **Non-HttpOnly advisory cookie:** mirror is client-written and advisory; impact of forged SSR shell/nav state without an access token was not live-tested (OBSERVED: `academy-frontend/src/lib/auth/session-mirror.ts:97-123`).
11. **Missing route guards:** faculty and org routes show no `beforeLoad` guard; API-side enforcement is UNKNOWN (OBSERVED: `academy-frontend/src/routes/faculty/route.tsx:7-10`, `academy-frontend/src/routes/faculty/index.tsx:8-11`, `academy-frontend/src/routes/faculty/escalation-queue/route.tsx:12-15`, `academy-frontend/src/routes/faculty/review/route.tsx:8-11`, `academy-frontend/src/routes/org/route.tsx:33-48`).
12. **UNKNOWN:** canonical vault compliance, deployed commit/image, live API host, deployed tutor flag, actual Cognito group/role configuration, Google IdP state, token persistence mechanism, live contract compatibility, generated-route freshness, security headers, test/build results and whether hosted smoke passed.

## 10. Questions for later verification and related reports

Questions requiring separately authorised live/config verification:
- Which image/commit is deployed, and does it match the attestation or local HEAD?
- Which API host and which `VITE_TUTOR_ENABLED` value are baked into the deployed bundle?
- Are Cognito build settings supplied as secrets, and are stale Supabase/GoTrue names absent in deployment?
- Are faculty and org routes protected by API authorization despite no route-level frontend guards?
- Is the session mirror only affecting shell/nav, never authorization?
- Does the deployed build have CSP and other security headers at platform/proxy level?
- Do hosted smoke/E2E tests currently pass against the deployed API?
- Which design-token baseline is authoritative?

Related audit reports:
- [[academy-repository-audit-summary-v1.0|_AUDIT/00_SUMMARY.md]]
- [[academy-repository-audit-platform-v1.0|_AUDIT/01_platform.md]]
- [[academy-repository-audit-api-v1.0|_AUDIT/02_api.md]]
- [[academy-repository-audit-tutor-v1.0|_AUDIT/03_tutor.md]]
- [[academy-repository-audit-infra-v1.0|_AUDIT/05_infra.md]]

## Vault intake changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Recorded Founder-supplied audit as draft evidence; added vault metadata and cross-report links. Source findings were not independently verified. |
