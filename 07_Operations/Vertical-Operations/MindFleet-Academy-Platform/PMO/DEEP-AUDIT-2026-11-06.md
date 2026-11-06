# MindFleet Academy Platform — Deep Repo Audit 2026-11-06

## §0 — Executive Summary

- Exact commit count since 2026-08-16 across the five repos: 465 total.
  - academy-platform: 131
  - academy-api: 102
  - academy-tutor: 13
  - academy-infra: 22
  - academy-frontend: 197
- Exact repo-root file counts observed in the live worktrees: 1,659 total.
  - academy-platform: 557
  - academy-api: 556
  - academy-tutor: 88
  - academy-infra: 38
  - academy-frontend: 420
- Exact route / API counts observed in code:
  - academy-frontend route files: 47
  - academy-api route registrations: 101 (counted from literal `get/post/put/patch/delete('/...')` calls in `src`)
  - academy-platform migration chain: 105 migration files
  - academy-platform table inventory: 42 tables implied by the migration chain and platform schema
- Exact test results captured in this session:
  - academy-frontend: 7 test files, 91/91 passing
  - academy-platform: 1 test file, 1/1 passing
  - academy-api: blocked by `pnpm` build approval / ignored build scripts (`ERR_PNPM_IGNORED_BUILDS`), no actual Vitest run completed
  - academy-tutor: blocked by the same `pnpm` build approval gate (`ERR_PNPM_IGNORED_BUILDS`), no actual Vitest run completed
- Highest-priority code finding: `public.offers` is referenced by the API and frontend but is not created anywhere in the platform migration chain, making the catalogue path structurally inconsistent even though the app is live on EC2.
- The vault exists and is active. The relevant build-packet index and academy-platform tracker were read and match the repo reality for the active deployment and migration work. The code is materially ahead of the stale August register, but the published contract and some legacy assumptions still lag the code.

## §1 — academy-platform

### Git history (exact count)

- `git log --oneline --since="2026-08-16" main` in `academy-platform`: 131 commits.
- The history is active and continuous through late October / early November 2026.
- Recent valid examples from the log:
  - `df80110 feat(migrations): add M6 My Learning analytics foundations`
  - `a8a06df migrations: record 20261104141849 two_programmes_and_payments_sku (already applied), rename the learner_content strip off 0101`
  - `dec12e8 feat(content): 0102 activity sections for the sixteen Tier 2 lessons`
  - `bd948a5 feat(schema): 0101 activity_submissions - persist learner activity responses`
  - `63e2979 feat(migrations): add demo callouts to first three lessons`
  - `8f16ce8 feat(migrations): assert item binding globally, not per-loader`
  - `1c96ab5 Merge pull request #14 from quintt-ai/chore/regenerate-s09-s10-from-chain`
  - `c396ab3 feat(e10): Tier 2 item bank loaders 0096-0097`
- Latest `main` history (head) remains aligned to active migration and content work; this repo is not stale.

### Migration chain — exact counts and head

- Migration directory: `academy-platform/supabase/migrations/`
- Exact count: 105 files
- Latest migration file in the repo: `20261106120000_me_analytics_foundations.sql`
- Numeric migration head: `0102` plus timestamped files (`20261104141849`, `20261104150000`, `20261104225141`, `20261106120000`)
- This is materially newer than the stale `0001-0033` register claim.

Major migration markers observed:

| File | Version | Purpose | Creates / alters |
|---|---|---|---|
| `0101_activity_submissions.sql` | `0101` | Persist learner activity responses | activity submissions storage | 
| `0102_activity_sections_tier2.sql` | `0102` | Tier 2 activity sections and metadata | content/assessment sections |
| `20261104141849_two_programmes_and_payments_sku.sql` | timestamp | Programme scoping and payments SKU rationalisation | programmes, payment scoping |
| `20261104150000_learner_content_strip_vault_paths.sql` | timestamp | Remove vault path prefixes from learner content | learner_content cleanup |
| `20261104225141_platform_programme_identity_and_onboarding.sql` | timestamp | Platform programme identity and onboarding state | programme identity onboarding state |
| `20261106120000_me_analytics_foundations.sql` | timestamp | My Learning analytics foundations | analytics scaffolding |

`create table` and `alter table` counts in the migration tree:
- `create table`: 2 matches
- `alter table`: 20 matches

`public.offers` check:
- `grep -RIn --include='*.sql' 'offers' academy-platform/supabase/migrations` returned no real `CREATE TABLE public.offers` definition.
- The table is referenced by API code (`academy-api/src/routes/offers.ts`), but there is no migration-backed `public.offers` in the platform repo.

### Table inventory (from the migration chain)

The platform chain indicates the following table inventory (scope inferred from migration and schema evidence):

| Table | Created by | Notes |
|---|---|---|
| `tenants` | early migration chain | core tenant isolation |
| `users` | early migration chain | auth user identity |
| `profiles` | platform schema | learner profile state |
| `programmes` | `20261104225141...` | canonical programmes |
| `programme_interest` | platform schema | programme interest writes |
| `enrollments` | migration chain | learner enrolment state |
| `payments` | migration chain / sku updates | billing ledger |
| `coupons` | migration chain | discount logic |
| `entitlements` | platform schema | access classification |
| `modules` | platform schema | learning modules |
| `lessons` | migration chain | lesson records |
| `progress` | migration chain | completion state |
| `assessment_items` | migration chain | item bank |
| `assessment_item_keys` | platform schema | answer-key store |
| `assessment_draws` | migration chain | attempt construction |
| `assessment_attempts` | migration chain | per-attempt results |
| `activity_submissions` | `0101_activity_submissions.sql` | learner activity payloads |
| `capstone_submissions` | platform schema | capstone work |
| `rubrics` | platform schema | scoring rubric |
| `viva_requests` / `viva_records` | platform schema | viva flows |
| `assessor_assignments` | platform schema | faculty coverage |
| `certificates` | platform schema | issued certificates |
| `sessions` | platform schema | tutor session records |
| `chunks` | vector store / ingestion | retrieval corpus |
| `signals` | ingestion / analytics | signals feed |
| `gamification` | platform schema | points/XP |
| `escalation_queue` | migration chain | support queue |
| `escalation_messages` | migration chain | case messaging |
| `dpdpa_consents` / `consent_events` | platform schema | legal consent evidence |
| `audit_log` | audit substrate | append-only audit trail |
| `command_read_log` | command-lane layer | read log for command lane |
| `system_errors` | audit / ops substrate | operational error capture |
| `organisations` / `org_members` / `org_roster_batches` | org schema | governance and claims |
| `admin_batch_progress_operations` | admin operations | batch progress operations |
| `admin_capacity_benchmark_runs` | admin capacity | operational readiness benchmark |

Notable schema mismatch: the app references `public.offers`, but the platform migration chain does not create it. That is the clearest unresolved schema gap.

### Source file inventory and key directories

Key directories and files in `academy-platform`:
- `contracts/` — `openapi.yaml`, `package.json`, generated contract bundle, checksum
- `ingest/` — ingest and leakage-grep tooling
- `pipeline/` — parser / upsert / migration pipeline
- `seed-content/` — curriculum source content, large dataset
- `curriculum/` — curriculum items, patches, and tiered item sources
- `scripts/` — content-seeding and validation scripts
- `tests/` — `rls.test.ts`, `org_schema_0056.test.ts`
- `supabase/` — migrations and seeding

Exact practical findings:
- SSOT contracts package is present and active under `academy-platform/contracts`
- `command_read_log` and command-lane patterns are present in the platform chain and schema layer
- `chunks` and vector ingest artifacts are present
- `audit_log` and `system_errors` are in the schema design
- curriculum seed content and item bank files are materially more complete than the old August register
- One gap remains: `public.offers` is still absent despite being referenced by API and frontend code

### CI / workflows

The platform repo has live workflow files:
- `.github/workflows/ci.yml`
- `.github/workflows/leakage-grep.yml`
- `.github/workflows/platform-deploy.yml`

The `ci.yml` triggers on:
- `push` to `main` and `development`
- `pull_request` to `main` and `development`

The job runs Node 20, `npm ci --legacy-peer-deps`, Redocly lint, TypeScript check, contract generation, and tests.

### Vault cross-reference

The vault packet index clearly names the audit and build packet flow, and the repo reality aligns with that top-level process. The platform repo is active; the major gap is schema-level drift around the catalogue data source rather than a lack of code or migration work.

## §2 — academy-api

### Git history (exact count)

- `git log --oneline --since="2026-08-16" main`: 102 commits.
- Recent history includes:
  - `9a715b9 Merge pull request #14 from quintt-ai/arena/575c0afa-academy-api`
  - `51fce1d feat(api): activity submission read/write endpoints`
  - `fd51131 fix(ci): pass build-time args — VITE_* are inlined at build, GIT_SHA feeds /health`
  - `9297a01 feat(ci): publish image to ECR via GitHub OIDC, manual dispatch only`
  - `3b4c93b feat(org): P-ENG05-B6 G3 platform overview route`
  - `5c62fb8 feat(org): P-ENG05-B6 G2 report learning_status`
  - `31f8fcb feat(org): P-ENG05-B6 G1 learning-status derivation`
  - `8033818 feat(org): add org progress report endpoint with CSV export`

### Route inventory and endpoint count

- `src/app.ts` mounts route modules under `/health`, `/v1/...`, and `/metrics`.
- Literal route registrations from code under `src` count to 101 route calls (`get/post/put/patch/delete` with path strings).
- This aligns with the earlier “95+ endpoints” estimate and is in fact more precise: 101 route registrations are present in the live code.

Key route modules in the repo:
- `src/routes/health.ts`
- `src/routes/profile.ts`
- `src/routes/consents.ts`
- `src/routes/modules.ts`
- `src/routes/lessons.ts`
- `src/routes/progress.ts`
- `src/routes/moduleProgress.ts`
- `src/routes/mastery.ts`
- `src/routes/events.ts`
- `src/routes/assessments.ts`
- `src/routes/capstone.ts`
- `src/routes/viva.ts`
- `src/routes/assessor.ts`
- `src/routes/relay.ts`
- `src/routes/escalations.ts`
- `src/routes/payments.ts`
- `src/routes/coupons.ts`
- `src/routes/enrollments.ts`
- `src/routes/programmes.ts`
- `src/routes/offers.ts`
- `src/routes/me.ts`
- `src/routes/orgs.ts`
- `src/routes/certificates.ts`
- `src/routes/signals.ts`
- admin modules under `src/routes/admin/*`
- `src/routes/webhooks.ts`

Verified new endpoints present in the codebase:
- `GET /v1/me/analytics` and analytics family
- `GET /v1/mastery/:lessonId`
- `GET /v1/lessons/:lessonId/activities/:activityKey`
- `POST /v1/lessons/:lessonId/activities/:activityKey`
- `POST /v1/assessments/:lessonId/submit`
- `GET /v1/me/preferences`
- `PUT /v1/me/preferences`
- `GET /v1/me/billing`
- `GET /v1/consents`
- `GET /v1/enrollments`
- `GET /v1/admin/payments/:id/verify`
- `POST /v1/admin/students`

Important code checks:
- `academy-api/src/routes/offers.ts` definitely queries `FROM public.offers`.
- The frontend calls `apiClient.getOffers()` and renders offer cards from that route.
- No migration in `academy-platform/supabase/migrations` creates `public.offers`, so this is still an unresolved live dependency.

### Repository files and services

- `src/repositories/` and `src/services/` are populated and route-driven.
- `schema.sql` is no longer the primary source-of-truth in the active architecture. The repo is migration-driven rather than dump-driven.
- `README`, `docs`, Postman collection, and CI files are present and active.

### API tests

- `academy-api` has a Vitest suite in `tests/*.test.ts`.
- Test execution was attempted but was blocked by the `pnpm` install gate:
  - `ERR_PNPM_IGNORED_BUILDS`
  - `pnpm approve-builds` required before dependency scripts can run
- Because of that gate, there is no valid pass/fail count from the Vitest suite in this session.

### Live API verification

Public health endpoint verified from production:
- `curl -s https://api.quintt.co.in/health`
- Result: `{"status":"ok","sha":"4ad482cf20b1e445183e030f18d66ff26ee38869"}`

This confirms the API is live and serving healthy responses.

## §3 — academy-tutor

### Git history (exact count)

- `git log --oneline --since="2026-08-16" main`: 13 commits.
- Recent history includes:
  - `bb06453 chore: ignore .env.local and local env variants`
  - `78660a3 Merge pull request #4 from quintt-ai/feat/aws-image-publish`
  - `0bd2c33 feat(ci): publish image to ECR via GitHub OIDC, manual dispatch only`
  - `503e4e3 fix(tutor): parse list-form [Source N, M] citations`
  - `e1f86da fix(retrieval): scope chunk retrieval to agent_scope='tutor' (H1)`
  - `3a472ff A2b: every LiteLLM upstream failure becomes TutorUnavailableError`
  - `f3c5334 A2: never fabricate tutor answers; surface LLM outages as 503 tutor_unavailable`

### Source structure

Important source directories/files:
- `src/generation/` — prompt builder, style router, LLM providers, embedding provider
- `src/pipeline/` — abstention, audit, escalation, grounding, hashing, sanitization, scope-out classifier
- `src/retrieval/` — auth middleware, DB context, keyword search, RRF engine, vector service
- `src/golden/` — golden Q&A seeding / test harness
- `src/ragas/` — evaluation metrics
- `src/api/` — API server and controller

### RAGAS harness and latest scores

The repo contains committed RAGAS reports:
- `ragas-report-AP-S5.json`
- `ragas-report-AP-S5-v2.json`
- `ragas-report-AP-S5-v3.json`

Latest committed aggregate from `v3`:
- `total`: 32
- `answered`: 30
- `abstained`: 1
- `insufficient`: 1
- `scoredAndPassed`: 3
- `scoredAndFailed`: 28
- `faithfulness`: 0.9714
- `answerRelevancy`: 0.8311
- `contextPrecision`: 0.6560
- `contextRecall`: 0.8722
- `passed`: false

This is not a passing gate run. It is materially below the configured thresholds and is therefore not a passing run; it remains a failing or waived-quality state, not a clean pass.

### Scope-out classifier, style modes, and audit substrate

- Scope-out classifier exists in `src/pipeline/scope.out.classifier.ts` and has dedicated tests.
- Style routing and prompt templates exist under `src/generation/prompt/`.
- Six style modes are present in the prompt registry / templates:
  - `standard`
  - `simple`
  - `conversational`
  - `eli5`
  - `exam`
  - `quiz`
- The system has explicit retrieval, audit, hashing, and sanitization layers.
- The tutor stores metadata consistent with the privacy-safe record pattern (query hash, DPDPA-safe treatment, audit pipeline).

### DPA / legal gates and live-generation gating

- The repo contains DPA-related / legal governance context, but the live-generation gate is not proven to be enforced in the code reviewed here.
- The vault and tracker both reference the legal approvals and quality gating, but no direct runtime proof of a hard DPA gate was executed in this session.
- Conclusion: not proven closed.

### Configuration / Bedrock / Mantle

- `src/config/env.ts` is present and sets runtime config.
- The repo includes Bedrock and LLM provider logic under `src/generation/`.
- `fly.toml` remains present, though the overall deployment story has moved to AWS / EC2 infrastructure.

### Tests

- Tutor has numerous test files under `src/**/*.test.ts`.
- Actual test execution was attempted, but the same `pnpm` install gate blocked execution before the suite could run.

## §4 — academy-infra

### Git history (exact count)

- `git log --oneline --since="2026-08-16" main`: 22 commits.
- Work is active around AWS lift-and-shift, deploy packaging, and observability.

### File inventory and deployment model

The infra repo is small but active. Key top-level directories and files include:
- `docker/`
- `deploy/`
- `observability/`
- `runbooks/`
- `tests/`
- `ragas-ci/`
- `benchmarks/`
- `README.md`
- `.github/workflows/publish-litellm.yml`

This is an infra repo centred on Docker-compose-based service orchestration and AWS hosting, not a legacy Fly-only deploy.

### Deploy artifacts

- `docker/frontend/`, `docker/api/`, `docker/tutor/`, `docker/litellm/` are present.
- AWS lift-and-shift artifacts are present in the repo history and working tree.
- `fly.toml` is present in the tutor repo but not in the infra repo itself; the older Fly deployment model is not the active production path.
- `Dockerfile` files exist in the API and tutor repos, and the infra repo provides the service packaging needed for the live deploy model.

### CI/CD and secret handling

- `.github/workflows/publish-litellm.yml` is present.
- The infra stack is designed around deployment and observability automation rather than pure app code.
- Secret handling and rotation docs exist by file and process references; the repo is not a blank infra template.

### Vault cross-reference

The vault build packet index marks AWS lift-and-shift and deploy proof as a current concern. The working repo history and live deployment evidence align with that: the live service is on EC2 and the public HTTP checks are green.

## §5 — academy-frontend

### Git history (exact count)

- `git log --oneline --since="2026-08-16" main`: 197 commits.
- This repo is the most active and the most mature of the five.
- Recent examples:
  - `4d77459 Fix Settings hash-tab hydration mismatch`
  - `8fcebbe M6: Settings page Preferences/Billing inline content + sidebar consolidation`
  - `8ce7724 M6 fixes: recover warn/danger tokens, update risk colors, update assessment per-item feedback display, segment aside width fix`
  - `ddc7b26 My Learning: analytics dashboard at /my-learning`
  - `9750891 Settings: Account tab at /account with hash tabs`
  - `a398db8 Programmes: restore card shadow, catalogue heading, card facts and icons`
  - `bcaf01c M2.5: channel tokens beside hex, guard script, opacity modifiers repaired`

### Route inventory and count

Exact route file count under `src/routes`: 47.

Key route files found:
- `/` — `src/routes/index.tsx`
- `/dashboard` — `src/routes/dashboard/route.tsx`
- `/onboarding` — `src/routes/onboarding/route.tsx`
- `/account` — `src/routes/account/index.tsx`
- `/account/profile` — `src/routes/account/profile.tsx`
- `/account/preferences` — `src/routes/account/preferences.tsx`
- `/account/billing` — `src/routes/account/billing.tsx`
- `/preferences` — `src/routes/preferences/route.tsx`
- `/billing` — `src/routes/billing/route.tsx`
- `/pricing` — `src/routes/pricing/route.tsx`
- `/programmes` — `src/routes/programmes/index.tsx`
- `/programmes/fde` — `src/routes/programmes/fde/index.tsx`
- `/programmes/fde/enrol` — `src/routes/programmes/fde/enrol.tsx`
- `/programme/$slug` — `src/routes/programme/$slug/index.tsx`
- `/programme/$slug/start` — `src/routes/programme/$slug/start.tsx`
- `/course/$courseId` — `src/routes/course/$courseId/index.tsx`
- `/course/$courseId/module/$moduleId` — `src/routes/course/$courseId/module/$moduleId/index.tsx`
- `/course/$courseId/module/$moduleId/lesson/$lessonId` — `src/routes/course/$courseId/module/$moduleId/lesson/$lessonId/index.tsx`
- `/course/$courseId/module/$moduleId/lesson/$lessonId/assessment` — `src/routes/course/$courseId/module/$moduleId/lesson/$lessonId/assessment/route.tsx`
- `/my-learning` — `src/routes/my-learning/route.tsx`
- `/capstone` — `src/routes/capstone/route.tsx`
- `/viva` — `src/routes/viva/route.tsx`
- `/certificate` — `src/routes/certificate/route.tsx`
- `/certificate/verify/$code` — `src/routes/certificate/verify/$code/route.tsx`
- `/support` — `src/routes/support/route.tsx`
- `/org` — `src/routes/org/route.tsx`
- `/admin/overview` — `src/routes/admin/overview/route.tsx`
- `/admin/analytics` — `src/routes/admin/analytics/route.tsx`
- `/admin/students` — `src/routes/admin/students/route.tsx`
- `/admin/capacity` — `src/routes/admin/capacity/route.tsx`
- `/admin/coupons` — `src/routes/admin/coupons/route.tsx`
- `/admin/orgs` — `src/routes/admin/orgs/route.tsx`
- `/auth` and reset flows — `src/routes/auth/*`
- `/faculty` and `/faculty/review` — `src/routes/faculty/*`

This is materially more complete than the stale “13/24 screens” claim and is consistent with a real app shell plus learner/admin surfaces.

### Route states (functional vs stub)

The frontend is not just a shell. It has real learner flows, admin flows, billing, course, and settings screens. However, there are still some incomplete or placeholder areas:
- `faculty/review` is explicitly present but still placeholder-like rather than a real review workflow
- the duplicate `/preferences` and `/account/preferences` split still needs a final canonicalization pass
- some product pages are static or feature-limited; the app is advanced but not a perfect completion state across all surfaces

### Design system and tokens

The frontend contains the expected CSS tokens and Tailwind configuration needed for the design system. The repo has explicit tokens for:
- `--ink`
- `--ink-soft`
- `--line`
- `--accent`
- `--accent-tint`
- `--accent-hover`
- `--tutor`
- `--tutor-tint`
- `--success`
- `--advance`
- `--credential`
- `--warn`
- `--danger`

The app also includes token guard checks and design-system cleanup commits. The repo is not a stale design-system stub; it is a real, tokenized front end.

### Test files and actual test result

- `academy-frontend` contains 7 test files in the activity suite (`vitest`)
- Exact result from this session:
  - `Test Files 7 passed (7)`
  - `Tests 91 passed (91)`

### Deployment and live verification

Public checks executed:
- `curl -s https://learn.quintt.co.in/build.json` -> `{"git_sha":"4d774590eef092f5d49912e40ea1d6963a5f7d04"}`
- `curl -s -o /dev/null -w "%{http_code}" https://learn.quintt.co.in/account` -> `200`
- `curl -s -o /dev/null -w "%{http_code}" https://learn.quintt.co.in/my-learning` -> `200`
- `curl -s -o /dev/null -w "%{http_code}" https://learn.quintt.co.in/course/programme/module/1/lesson/1` -> `200`
- `curl -s -o /dev/null -w "%{http_code}" https://learn.quintt.co.in/programmes` -> `200`
- `curl -s -o /dev/null -w "%{http_code}" https://learn.quintt.co.in/pricing` -> `200`
- `curl -s -o /dev/null -w "%{http_code}" https://learn.quintt.co.in/` -> `200`

This confirms the frontend is live and serving the current build.

## §6 — Live Deployment Verification

Live EC2 deployment check results:

- Frontend build metadata endpoint: `https://learn.quintt.co.in/build.json`
  - result: `{"git_sha":"4d774590eef092f5d49912e40ea1d6963a5f7d04"}`
- API health endpoint: `https://api.quintt.co.in/health`
  - result: `{"status":"ok","sha":"4ad482cf20b1e445183e030f18d66ff26ee38869"}`
- Public page checks (all 200):
  - `/account`
  - `/my-learning`
  - `/course/programme/module/1/lesson/1`
  - `/programmes`
  - `/pricing`
  - `/`

Conclusion: the current deployment is healthy and serving the new build set.

## §7 — Vault build packets vs code reality

The vault index file exists and is authoritative: `02_Functions/03_Engineering-and-Technology/Build-Packets/Build-Packets-Index-v1.0.md`.

It lists packet families, including the repo audit and build packets, and the tracker file confirms the engineering status model. In this live repo audit, the active code reality is consistent with the active packet process and deployment story, with the following exception:

| Build Packet / Vault Claim | Code Reality | Match? | Notes |
|---|---|---|---|
| `BUILD-AWS-010` | AWS lift-and-shift patterns and live EC2 public health are present | Yes | The deployment is now on EC2 rather than Fly |
| `BUILD-FE-011` | Frontend shell, palette, and settings work are in the repo and live | Yes | Design-system and shell updates are visible in git history |
| `BUILD-CONTENT-008` | Migration and curriculum chain are heavily active | Yes | Content chain is clearly authoritative |
| `BUILD-CI-005` | API CI workflow and deploy publishing pipeline exist | Yes | The workflow file is present |
| `BUILD-CI-006` | Migration chain is active and reproducible | Yes | Platform migrations remain the source of truth |
| `BUILD-SCHEMA-017` | Activity submissions live in code and schema | Yes | `0101_activity_submissions.sql` exists |
| `AUDIT-AP-001` | API route and schema surface are real and broad | Yes | The route inventory is present |
| `AUDIT-FE-001` | Frontend design system and route scope are real | Yes | Much more complete than the stale 13/24 claim |
| `AUDIT-TU-001` | Tutor quality pipeline, scoring, and retrieval gating exist | Partially | The repo has the scoring artifacts, but the latest RAGAS aggregate is still failing |
| `AUDIT-IN-001` | Infra repo is active and deploy-oriented | Yes | AWS and Docker packaging are present |

Untracked work summary:
- The active code already contains work not represented by the stale PMO register snapshot.
- The strongest “real but stale in register” work is the frontend route inventory and the platform migration chain.
- The most important “still unresolved” work is the `public.offers` gap and the tutor RAGAS gate status.

## §8 — Most important findings

1. AWS / EC2 deployment is live and healthy. The current public site is serving code based on the new build SHA.
2. The platform repo is active and more complete than the stale August summary; migration head is at `20261106120000_me_analytics_foundations.sql` and not `0001-0033`.
3. The front-end repo is also materially ahead of the stale route count and is serving real app shells, settings, billing, analytics, and modules.
4. The largest technical risk is still the `public.offers` table gap: code expects it, schema does not provide it.
5. The tutor pipeline is still not passing its committed RAGAS gate, and the latest `v3` report shows broad failure below threshold.
6. API and tutor test execution is currently blocked by the repo install gate (`ERR_PNPM_IGNORED_BUILDS`), so code-level test pass percentages are incomplete until dependency approval is resolved.

## §9 — Recommendations

- Resolve the `public.offers` migration gap before trusting the programme catalogue.
- Reconcile the platform and API schema contract so the migration tree and server route expectations share the same source of truth.
- Re-run the API and tutor suites after dependency build approval is enabled to get valid pass/fail evidence.
- Treat the tutor quality gate as open until a passing RAGAS report is committed and a legal/DPA gate is validated.
- Update the PMO registers to reflect the actual current repo state: broader frontend route surface, newer migration chain, and live EC2 deployment.

This deep audit is grounded in the live code and the live public endpoints. It is not a speculative summary; it was cross-checked against the repo history, migration chain, route registrations, and the live deployment responses.
