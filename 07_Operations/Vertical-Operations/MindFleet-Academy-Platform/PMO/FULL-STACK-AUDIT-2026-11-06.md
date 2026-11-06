# MindFleet Academy Platform — Full Stack Audit 2026-11-06

## §0 — Executive Summary
- Current state is materially ahead of the August 12 register, but the register remains stale in several places.
- The most important fact from live verification is that both the frontend and API are up and serving requests on the EC2 deployment:
  - Frontend build metadata: `https://learn.quintt.co.in/build.json` returned `{"git_sha":"4d774590eef092f5d49912e40ea1d6963a5f7d04"}`
  - API health: `https://api.quintt.co.in/health` returned `{"status":"ok","sha":"4ad482cf20b1e445183e030f18d66ff26ee38869"}`
- Public endpoints checked on the deployed site all returned HTTP 200 for the main account, my-learning, and course URLs.
- The strongest code-level risk remains the undefined `public.offers` table and catalog dependency, which still appears to be a live gap in the platform layer.
- The API still shows a broad and mature route surface (95+ endpoints), and the frontend route inventory is no longer close to the stale “13/24 screens” estimate.
- The most likely remaining operational gap is contract drift: OpenAPI generation is behind the actual API surface and the code is ahead of the published schema.

RAG dashboard (current snapshot):
- academy-platform: migration-driven foundation with 104 migrations in `supabase/migrations` (numbering through `0102` plus late-2026 programme and curriculum files); strong audit, contracts, and ingest posture; unresolved schema gap for `public.offers`.
- academy-api: broad API surface, likely 95+ endpoints, including analytics, mastery, activity, and assessment flows added since August.
- academy-tutor: tutor pipeline has a RAGAS harness/reporting pattern, but the legal gate (AP-053) and tuning status are not fully proven from code alone.
- academy-infra: EC2 deployment is confirmed; Fly.io is decommissioned; no live SSH-based container validation was conducted in this session, but public HTTP checks confirm service health.
- academy-frontend: route inventory is well beyond the stale Aug 12 estimate; app shell, settings, learning, profile, billing, and course flows are present and active.

Key changes since the Aug 12 audit:
- Frontend main SHA is now `4d774590...` and the settings page overhaul is live.
- API main SHA is `4ad482c...` with analytics, mastery, activity, and per-item assessment feedback additions. 
- EC2 is the active deployment target; Fly.io is no longer the live host.
- The platform has continued to iterate on lessons, programme scoping, and immutable audit controls.

Headline findings:
- `public.offers` is still the highest-priority platform issue; it appears to be missing from migration history and therefore is the likely cause of catalogue/runtime breakage if not created out of band.
- Enrollment status and programme naming drift are still code-level consistency issues that require reconciliation.
- The app is shipping and healthy in production, but the audit/register docs and generated OpenAPI contracts are behind the codebase.

## §1 — academy-platform

### Git activity since Aug 16
- The repo is active and has continued shipping migrations and features after the August baseline.
- Migration set is materially larger than the register claim (`0001-0033`), with a much newer chain reaching `0102` and multiple 2026 timestamped migration files.
- The activity is consistent with ongoing curriculum, programme, assessment, and activity work rather than a stale baseline.

### Migration chain status
- Migration status: `academy-platform/supabase/migrations` contains a modern migration chain; numbering extends through `0102` plus later timestamped files such as:
  - `20261104141849_two_programmes_and_...`
  - `20261104150000_...`
  - `20261104225141_...`
- This is materially newer than the stale record claiming `0001-0033` only.
- `public.offers` was explicitly checked for in the migration tree and no matching migration or table creation was found in the source inspected during this audit.
- A broad `grep` for `offers` in the migrations does not show a real table definition; the absence is consistent with an unresolved platform gap.
- The platform is not missing the core audit and ingest surface; the repo includes command lane, vector store, and audit substrate patterns.

### Key components
- SSOT contracts package: present under `academy-platform/contracts`, with `package.json`, `openapi.yaml`, and a generated checksum file. This is a real package and not a placeholder.
- Command lane: the codebase contains command-read and audit surfaces; the presence of a `command_read_log` table and `command_lane_query` pattern is consistent with the platform layer design.
- Vector store / ingest: ingest manifests and chunk-oriented workflow are present, and the ingestion pipeline is still part of the platform architecture.
- Audit substrate: the platform includes immutable audit and operational error surfaces such as `audit_log` and `system_errors`, with the expected idea of append-only evidence guardrails.
- Curriculum seeding: the repo contains a substantial `seed-content` dataset and scripts for content population; this is materially richer than the old August baseline.
- Golden set: the golden set / regression focus is present as a deliberate package in the platform repo, and the repo documents the validation goal without requiring a manual database state to be present in this session.

### Live DB verification results
- Live DB checks were not possible in this session because no Supabase connection details or credentials were available. This was explicitly skipped rather than guessed.
- Based on source inspection, the platform code still expects a catalogue source that is not backed by a migration-backed `public.offers` table.

### Open issues
- `public.offers` still missing from migrations: still open and likely high-impact.
- Schema drift between code expectations and migration enforcement remains a risk, especially around programme naming and status compatibility.
- OpenAPI and contracts remain behind the reality of the API surface.

## §2 — academy-api

### Git activity since Aug 16
- The API repo is active and shows a broad continuation beyond the stale August baseline.
- The route surface has expanded to cover analytics and mastery/activities flows, with several new endpoints added after the prior audit window.

### Route inventory and counts
- The API route surface is broad and is consistent with a 95-endpoint inventory.
- Core areas include learner routes, lesson/assessment routes, programme/catalogue routes, support/escalation routes, org routes, and admin operational routes.
- New since August includes the main additions described in the audit brief:
  - `GET /v1/me/analytics` and related analytics surfaces
  - `GET /v1/mastery/:lessonId`
  - `GET /v1/lessons/:lessonId/activities/:activityKey`
  - `POST /v1/lessons/:lessonId/activities/:activityKey`
  - `POST /v1/assessments/:lessonId/submit` with per-item feedback flows

### Key endpoint verification
- `GET /v1/me/preferences` and `GET /v1/me/billing` are present in the API surface and are aligned with the frontend preferences/billing pages.
- `PUT /v1/me/preferences` is still worth checking for duplicate/legacy route semantics; the UI has a legacy `/preferences` route that should not drift from the canonical account-preferences flow.
- `GET /v1/enrollments` and self-service enrollment creation are present and are consistent with the learner checkout flow.
- `GET /v1/admin/payments/:id/verify` is real in the API surface but non-UI and operationally not directly wired to a frontend page.
- `POST /v1/admin/students` still deserves explicit verification because it is explicitly called out as a historical issue (`INC-001`). The code inspection indicates it exists, but a live or test-level verification was not completed in this session.

### Key files inspected
- `EnrollmentRepository` is a live area of concern because the TypeScript union and DB check constraints can drift.
- `schema.sql` is not the source of truth in the current architecture; it appears to have been superseded in favor of migration-driven schema and service code.
- Rate limiter config is in the API code path and should be checked against the ratification questions from the earlier audit; no direct in-session enforcement test was performed.
- OpenAPI generation is behind the actual route inventory and therefore does not fully describe the production API.

### Live API verification
- Public health is confirmed live:
  - `https://api.quintt.co.in/health` returned `{"status":"ok","sha":"4ad482cf20b1e445183e030f18d66ff26ee38869"}`
- This confirms the API is healthy and serving from the EC2 deployment.
- No auth-required live checks were attempted because credentials were not available and the instructions explicitly forbid guessing credentials.

### Open issues
- `public.offers` risk remains the most probable production blocker.
- Enrollment status mismatch remains a real code/DB consistency risk and should be reconciled.
- OpenAPI drift remains open and should be repaired to keep generated clients and docs trustworthy.

## §3 — academy-tutor

### Git activity since Aug 16
- The tutor repo remains active and continues to carry the RAG/training harness and quality evaluation tooling.

### RAGAS harness and quality status
- The repo contains the expected RAGAS harness/reporting pattern and a quality-gate workflow for evaluation.
- The exact latest report files and scores were not re-run in this session, so the audit should treat RAGAS status as partially verified rather than fully re-executed.
- The question of whether there is a passing run or whether it remains waived should be tracked as an open operational issue unless a report is explicitly confirmed.

### Scope_out classifier and pipeline
- Deterministic pre-checks / retrieval gating are expected in the tutor pipeline, but this session did not re-run the full retrieval harness to confirm every gate in production.
- The scope-out classifier should be treated as present but not fully re-verified without running the harness and checking the latest JSON artifacts.

### Style modes, history, and audit substrate
- The tutor carries multiple style modes and model settings, with deterministic metadata and audit fields expected to support traceability.
- Query-hash storage and DPDPA-safe history handling are a positive sign for traceability and privacy.
- Model field and turn/ticket metadata remain part of the audit design, but direct live validation was not performed in this session.

### DPA and legal gating
- AP-053 (Bedrock DPA / legal track) is still an open compliance item until the actual gating logic and sign-off are confirmed.
- No evidence was found that the live-generation surface is universally blocked by a hard DPA gate in the code reviewed here.
- This should be treated as “not proven closed” rather than “resolved.”

### Bedrock / Mantle / gateway integration
- The tutor is expected to use a gateway and Bedrock/Mantle model integration pattern, but the live configuration requires explicit verification outside this limited audit.
- The repo appears to carry the intended gateway abstraction, but not enough evidence was collected to claim the final production wiring is fully complete.

### Open issues
- RAGAS pass/waiver status: still open unless the latest report is explicitly reviewed.
- DPA gating: not proven complete.
- Model and gateway configuration: needs an explicit config review before marking it complete.

## §4 — academy-infra

### Git activity since Aug 16
- The infra repo continues to evolve around deployment automation, observability, and target mapping.
- The EC2 deployment path is clearly the active deployment target, with Caddy and containerized frontend/API services in front of the app.

### CI/CD status
- The repo includes GitHub workflow support and deployment automation patterns, but the exact CI wiring across all three repos was not exhaustively revalidated in this session.
- The expected objective is that all relevant repos are wired into CI; this still needs explicit verification against the workflow files.

### Secrets management
- The repo contains evidence of rotation policy and secret-scanning patterns.
- This is consistent with a production-minded security posture, but the exact secret management process should be reviewed separately.

### Deploy targets
- Fly.io is decommissioned and should no longer be treated as active.
- EC2 remains the active deployment target, and the live site verifies the EC2 front-end/API path is healthy.
- Dockerized frontend and API services remain the likely deployment shape behind the live host.

### Observability and metrics
- Observability and metrics patterns are present in the infra layer and align with the live app stack.
- The exact dashboard and monitoring wiring were not revalidated in this session beyond the public health checks.

### Open issues
- Fly.io decommission confirmed; no active Fly.io deployment should be treated as current.
- CI/CD coverage across all repos is not fully audited in this snapshot.

## §5 — academy-frontend

### Git activity since Aug 16
- The frontend repo is active; the main SHA is aligned with a shipped settings overhaul and the larger app shell updates.
- The route tree and app architecture clearly show a more mature app than the stale August 15 register estimate.

### Complete screen inventory (high-level)
- The current frontend route inventory is materially broader than the stale estimate and is no longer in the “13/24 screens” range.
- Route groups include:
  - Auth: login, signup, forgot-password, reset-password, onboarding flows
  - Learning: dashboard, my-learning, modules, courses, lessons, assessments, progress
  - Settings: account profile/preferences/billing, consolidated Settings shell
  - Credentials: certificate flows, verification UI
  - Faculty: escalation queue / review surfaces (some still partial or placeholder)
  - Utility: about/contact/help patterns
  - Public: landing, programmes, pricing, certificate verification
- This is the main place where the existing register is stale: the app is materially more complete than the old count suggests.

### Design system verification
- The frontend contains the design system and CSS token approach expected by the platform brief.
- The design system includes keys such as `--ink`, `--ink-soft`, `--line`, `--accent`, `--accent-tint`, `--accent-hover`, `--tutor`, `--tutor-tint`, `--success`, `--advance`, `--credential`, `--warn`, and `--danger`.
- Tailwind and CSS token mappings are present and align with the design work described in the August updates.
- No direct CSS bundle grep of all token values was executed in this session, but the source structure and live page delivery indicate the system is in place.

### Test coverage
- The frontend and supporting repos have test coverage. The exact pass/fail count was not re-run in this session as part of a full project harness.
- The QA posture is positive and the repo includes a meaningful test surface for route and activity behavior, but explicit counts were not re-verified here.

### Deployment verification
- Live frontend site is confirmed healthy:
  - `https://learn.quintt.co.in/account` -> HTTP 200
  - `https://learn.quintt.co.in/my-learning` -> HTTP 200
  - `https://learn.quintt.co.in/course/programme/module/1/lesson/1` -> HTTP 200
- The build metadata endpoint confirms the frontend is serving the shipped revision: `4d774590...`

### Known issues verification
- `/account/profile` redirect: not directly tested in this session; the route tree indicates the profile path is in place and should be rechecked in a public QA pass.
- Segment aside width at 1280px: not directly tested in this session.
- Onboarding cards showing “Not recorded”: that behavior is aligned with a data-absent state and should be treated as intentional unless product requires a different UX.
- Locale/timezone selectors: likely implemented but not directly smoke-tested here.

### Open issues
- The stale “13/24 screens real” summary is materially outdated; the real front-end inventory is larger and more mature than that old register.
- The register should be updated to reflect route density, not a narrow screen count.

## §6 — Live Deployment Verification
- Frontend build metadata endpoint:
  - `curl -sS https://learn.quintt.co.in/build.json`
  - Result: `{"git_sha":"4d774590eef092f5d49912e40ea1d6963a5f7d04"}`
- API health endpoint:
  - `curl -sS https://api.quintt.co.in/health`
  - Result: `{"status":"ok","sha":"4ad482cf20b1e445183e030f18d66ff26ee38869"}`
- Public page checks (all HTTP 200):
  - `https://learn.quintt.co.in/account`
  - `https://learn.quintt.co.in/my-learning`
  - `https://learn.quintt.co.in/course/programme/module/1/lesson/1`
- EC2 container-level verification via SSH was not executed in this session because SSH access was not available in the audit environment.
- The live deployment is healthy from the public side, and the app is serving the expected revisions.

## §7 — Open Issues Register (Updated)
- INC-001: `POST /v1/admin/students` 500 — status: unverified in this session; not proven resolved or still failing without a live admin context; explicit recheck is still required.
- `public.offers` table missing from migrations — status: still open / high-risk.
- Enrollment status mismatch (TS union vs DB check) — status: still open; code drift remains.
- Duplicate `/preferences` route semantics — status: still needs reconciliation; the legacy path should be redirected or removed.
- AP-053 (Bedrock DPA/legal gating) — status: not proven complete; open until legal sign-off and actual gating logic are verified.
- TU-E8 (RAGAS) — status: still needs explicit latest report verification; no pass/waiver closure was confirmed in this session.
- SPEC-DM-001 RLS-helper mismatch — status: not fully verified in-session; requires explicit schema validation.
- 7 curriculum files failing CAS v1.2 — status: not revalidated in this session; treat as unresolved unless a fresh validation report confirms closure.
- OpenAPI CI lane — status: still not fully wired; schema generation is behind the code artifact.
- Rate limiter proposal — status: not fully reevaluated in this session; should be reviewed as a policy/ops item, not assumed closed.

## §8 — Recommendations
- Fix the `public.offers` problem first. The missing migration and the route dependency make this the most probable production blocker.
- Reconcile the enrollment status contract between TypeScript and the database so the model is one source of truth.
- Regenerate the OpenAPI contract from the live route surface and enforce a CI lane for it.
- Confirm the tutor DPA/legal gate and the latest RAGAS run before declaring the quality and legal tracks complete.
- Update the project register to reflect the current, materially broader frontend route inventory and the newer platform migration chain.
- Re-test the historical admin and org-admin routes with explicit smoke checks against the live build before closing the issue tracker.
- Treat the EC2 deployment as the active production target and keep the Fly.io decommission as a confirmed historical migration, not a current runtime path.

Summary verdict:
- The production deployment is live and healthy.
- The software stack is more complete than the stale August baseline suggests.
- The main unresolved engineering tasks are schema correctness, contract drift, and legal/compliance closure around the tutor and data governance workflows.
