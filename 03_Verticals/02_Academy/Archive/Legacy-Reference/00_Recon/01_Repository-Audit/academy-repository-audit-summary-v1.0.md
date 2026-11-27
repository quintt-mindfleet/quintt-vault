---
title: "Academy Repository Audit — Summary"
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
  - "[[academy-repository-audit-platform-v1.0]]"
  - "[[academy-repository-audit-api-v1.0]]"
  - "[[academy-repository-audit-tutor-v1.0]]"
  - "[[academy-repository-audit-frontend-v1.0]]"
  - "[[academy-repository-audit-infra-v1.0]]"
  - "[[academy-authorization-architecture-v1.0-superseded-2026-11-23]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/00_Recon/01_Repository-Audit/academy-repository-audit-summary-v1.0.md"
tags: [academy, audit, repository-inventory, as-is]
---

> **Evidence boundary.** Founder-supplied OpenCode audit; repository and live-system findings have not been independently verified in this vault session. This is a source snapshot, not approval, proof of deployment or a system design. The source records an audit date of 2026-11-25, later than the vault intake date of 2026-11-23; preserve the source date pending clarification. Code paths refer to external Academy repositories, not files in this vault.

# 00 — Current Repository and System Overview

**Date:** 2026-11-25<br>
**Replaces:** the prior 2026-06-19 cross-repo summary in this file.<br>
**Method:** read-only source/configuration/Git inspection, using the Pass 1 response as a starting point and re-checking material findings.

## 1. Purpose, scope and limitations

This file is a current as-is overview of the five Academy repositories in the workspace. It is an inventory only. It does not assess live deployment, security, correctness, production readiness or compliance.

**OBSERVED — scope and limits:**
- The workspace root and `_AUDIT/` are not Git repositories, so there is no root-level working-tree state to report.
- The five application repositories are separate Git repositories; all were inspected without changing branch or working tree.
- No dependencies were installed; no services, migrations, tests, builds, database queries, AWS calls or production endpoints were used.
- No environment-file contents, secret values, credentials, private keys, connection strings, account identifiers, private addresses or learner personal data were inspected or recorded. Configuration variable **names** are reported where useful.
- Paths are workspace-relative; inside each named repository they are repository-relative.

**Evidence labels:** OBSERVED = directly supported by local source, configuration or Git metadata; REPORTED = stated in a document but not independently verified; UNKNOWN = not established from the evidence inspected.

## 2. Repository inventory

| Repository | Apparent responsibility | Branch | Working tree | Latest commit | Latest commit date |
|---|---|---|---|---|---|
| `academy-api` | Main learner/platform HTTP API: profile/consents, curriculum, progress, assessment, capstone/viva, tutor relay/audit, escalations, payments, orgs/admin, certificates, avatars/voiceovers and metrics. OBSERVED: `academy-api/src/app.ts:101-137`; dependencies at `academy-api/package.json:24-38`. | `main` | Clean | `2aee065` | 2026-11-23 |
| `academy-frontend` | Learner, faculty, org and admin UI. OBSERVED: `academy-frontend/README.md:3`, `academy-frontend/src/routeTree.gen.ts:303-350`, `academy-frontend/src/components/ui/AppShell.tsx:77-114`; stack at `academy-frontend/package.json:2-16,18-62`. | `main` | Clean | `17266b2` | 2026-11-22 |
| `academy-infra` | Release-control/tooling repo: Docker packaging, Compose, Fly configs, ECR publish, SSM name matrices, release gates, QA planner, Aurora verifier, Metabase readiness, k6 benchmark and runbooks. OBSERVED: `academy-infra/README.md:1-2`, `academy-infra/release-ops/mvp-release-manifest.json:12-58`, `academy-infra/docker/compose.aws.yml:1-45`. | `main` | Clean | `462984c` | 2026-11-23 |
| `academy-platform` | Data/model authority: PostgreSQL schema, RLS/auth compatibility, migrations/rollbacks, `@academy/contracts`, ingestion and chunk provenance. OBSERVED: `academy-platform/README.md:1-2`, `academy-platform/package.json:2-12`, `academy-platform/aws-rds-migrations/manifest.json:2-74`. | `main` | Clean | `739294e` | 2026-11-22 |
| `academy-tutor` | RAG turn service for the AI tutor: token verification, PII sanitization, retrieval, abstention, grounded generation, citations and metrics. OBSERVED: `academy-tutor/README.md:2`, `academy-tutor/src/api/server.ts:6-16`, `academy-tutor/src/api/tutor.controller.ts:95-108`. | `main` | Clean | `f0bc394` | 2026-11-22 |

**OBSERVED — Git metadata:** commit identifiers and dates above are from each repository’s local Git metadata. **UNKNOWN:** whether any local commit is identical to what is deployed.

## 3. High-level technology and component interaction map

**OBSERVED — principal technologies:**
- **Frontend:** TypeScript, React 19, TanStack Router/Start, Vite, pnpm, Tailwind, Radix, AWS Amplify, Razorpay checkout, Playwright/Vitest — `academy-frontend/package.json:2-16,18-62`.
- **API:** TypeScript/Node, Hono, `pg`, `ioredis`, Zod, Pino, Prometheus, JWT, AWS S3/SES SDKs, Razorpay, Langfuse — `academy-api/package.json:24-38`.
- **Platform:** TypeScript, `tsx`, `pg`, YAML, OpenAPI/Redocly, SQL/pgvector — `academy-platform/package.json:25-38`, `academy-platform/pipeline/upsert.ts:1-17`.
- **Tutor:** TypeScript, Node 22, Express 5, `pg`, `jsonwebtoken`, Prometheus, Smithy SigV4 and AWS credential chain — `academy-tutor/package.json:22-31`, `academy-tutor/Dockerfile:1,13-15`.
- **Infra:** Python stdlib/unittest, Docker/Compose, GitHub Actions YAML, Fly TOML, JSON contracts and k6 — `academy-infra/deploy/release-ops/release_readiness.py:1-18`, `academy-infra/benchmarks/fly-capacity.js:1-53`.

**OBSERVED — interactions:**
- Browser UI uses a typed REST client against a configured API base; the client adds bearer token, request ID, timeouts and auth retry — `academy-frontend/src/lib/api/client.ts:39-42`, `academy-frontend/src/lib/api/client.ts:1093-1124`.
- Browser authenticates through in-app Amplify/Cognito configuration — `academy-frontend/src/lib/auth/cognito.ts:61-104`.
- API validates Cognito JWTs with RS256/JWKS checks — `academy-api/src/middlewares/auth.ts:422-449`; maps identity to canonical user/tenant/role via DB identity links — `academy-api/src/auth/identityMapper.ts:32-69`.
- API uses PostgreSQL with per-request RLS/JWT claim context — `academy-api/src/config/db.ts:4-19`, `academy-api/src/middlewares/rls.ts:24-59`.
- API tutor relay mints a 5-minute `retrieval:read` JWT and calls the tutor turn endpoint — `academy-api/src/routes/relay.ts:57-91`.
- Tutor verifies the bearer token, extracts tenant/user, embeds the query and runs retrieval — `academy-tutor/src/api/tutor.controller.ts:95-128`. Retrieval is tenant-scoped and filters approved chunks by `agent_scope = 'tutor'` — `academy-tutor/src/retrieval/vector.service.ts:18-27`, `academy-tutor/src/retrieval/keyword.service.ts:15-41`.
- Platform ingestion prepares vault chunks and embeddings; corpus swap is Founder-invoked with blue-green rollback — `academy-platform/pipeline/parser.ts:5-17`, `academy-platform/pipeline/upsert.ts:10-31`, `academy-platform/ingest/swap.sh:1-35`. Actual approved corpus contents were not inspected.
- Payments flow from frontend checkout through API order creation/verification and webhook settlement — `academy-frontend/src/routes/payment/$enrollmentId.tsx:14,106-116`, `academy-api/src/services/RazorpayService.ts:15-98`, `academy-api/src/routes/webhooks.ts:35-44`.
- Private object storage supports avatars, certificates and lesson voiceovers — `academy-api/src/services/PrivateStorageService.ts:5,15-18,61`, `academy-api/src/services/CertificateService.ts:105,115`, `academy-api/src/services/VoiceoverService.ts:1,17`.
- Infra packages ECR images for API/frontend/tutor/LiteLLM and defines SSM-backed env-file caches — `academy-infra/docker/compose.aws.yml:1-32`, `academy-infra/deploy/env/README.md:8-23`.

## 4. AWS services and non-AWS integrations evidenced locally

Code/configuration references are **not** evidence of live deployment.

| Service / integration | Status and apparent purpose |
|---|---|
| Amazon Aurora / RDS PostgreSQL | OBSERVED: AWS RDS contract is `source-only-reviewed`, `executionEnabled: false`, target `aws-rds`, with legacy Supabase migrations marked not adopted — `academy-platform/aws-rds-execution-contract.json:5-10`. API uses PostgreSQL with TLS verification for non-loopback hosts — `academy-api/src/config/db.ts:4-19`. UNKNOWN: live cutover or deployed schema. |
| Amazon Cognito | OBSERVED: frontend Amplify configuration — `academy-frontend/src/lib/auth/cognito.ts:61-104`; API JWT verification — `academy-api/src/middlewares/auth.ts:422-449`; QA pool/PKCE configuration — `academy-infra/deploy/launch/qa_bootstrap_spec.json:5-45`. |
| Amazon S3 | OBSERVED: private avatars/certificates/voiceovers — `academy-api/src/services/PrivateStorageService.ts:5,15-18,61`, `academy-api/src/services/CertificateService.ts:105,115`; QA voice bucket with Block Public Access/TLS-only policy — `academy-infra/deploy/launch/qa_bootstrap_spec.json:68-118`. |
| Amazon SES | OBSERVED: API `SESClient`/`SendEmailCommand`, with disabled/read-only no-op mode and enrollment activation as the only wired call site — `academy-api/src/services/NotificationService.ts:1-27,66`; QA sender/config-set evidence — `academy-infra/deploy/launch/qa_bootstrap_spec.json:47-66`. |
| Amazon Bedrock Mantle | OBSERVED: tutor makes signed OpenAI-compatible calls using SigV4 and the AWS default credential chain — `academy-tutor/src/generation/mantle.provider.ts:39-50`; LiteLLM config maps two aliases to Mantle models — `academy-infra/deploy/litellm/config.yaml:2-15`. |
| Amazon ECR / IAM | OBSERVED: publish workflows assume AWS roles and push images — `academy-api/.github/workflows/publish.yml:8-20`, `academy-frontend/.github/workflows/publish.yml:11-25`, `academy-infra/.github/workflows/publish-litellm.yml:1-20`. |
| SSM Parameter Store | OBSERVED: documented as runtime env source under service-scoped paths; `/opt/academy/env/<service>.env` is a boot-time cache — `academy-infra/deploy/env/README.md:8-23`. Values were not inspected. |
| EC2 | UNKNOWN/REPORTED: host-instance role and env-file pattern imply a host-based runtime, but no literal EC2 resource manifest was observed — `academy-infra/deploy/env/README.md:10-22`; REPORTED deployment inventory — `academy-infra/runbooks/production-baseline-register.md:9-15`. |
| KMS | OBSERVED as name/stub only: API has KMS ARN variable names but an explicit simulated fetch with env fallback and no KMS SDK operation — `academy-api/src/services/KmsService.ts:3-35`. |
| CloudFront | OBSERVED: explicitly not required for voice delivery — `academy-infra/deploy/launch/qa_bootstrap_spec.json:79-82`. |
| Razorpay | OBSERVED non-AWS payment integration: order create/fetch and HMAC verification — `academy-api/src/services/RazorpayService.ts:1,15-98`. |
| Nomic / Ollama | OBSERVED non-AWS embedding providers — `academy-tutor/src/generation/embedding.provider.ts:19-47`; see section 5. |
| Langfuse / Prometheus / Metabase | OBSERVED: Langfuse telemetry — `academy-api/src/services/TelemetryService.ts:18-32`; Prometheus metrics — `academy-api/src/app.ts:139-144`, `academy-tutor/src/api/server.ts:12-16`; Metabase reporting role/views — `academy-infra/deploy/metabase/README.md:48-63`, `academy-platform/aws-rds-migrations/20261121000002_metabase_reporting_read_only.sql:13-45`. |

No material current-reference evidence was found for DynamoDB, Lambda, SNS/SQS, CloudWatch as an AWS service, Textract, Transcribe or Polly. Prometheus metrics do not prove CloudWatch use.

## 5. Tutor generation and embedding overview

**OBSERVED — direct AWS/Mantle generation path:**
- The API does not call an LLM SDK; it proxies to the tutor with a scoped JWT and style/history fields — `academy-api/src/routes/relay.ts:22-27,57-91`.
- The current tutor controller uses `MantleProvider` — `academy-tutor/src/api/tutor.controller.ts:16,75`.
- Mantle is called via direct signed HTTP with service `bedrock-mantle`; default model is `openai.gpt-oss-20b`, default region is `ap-south-1`, with timeout/retry defaults — `academy-tutor/src/generation/mantle.provider.ts:39-50,70-76`.
- Mock answers are gated by an explicit local-development flag — `academy-tutor/src/generation/mantle.provider.ts:51-76`.
- `@aws-sdk/client-bedrock-runtime` is declared — `academy-tutor/package.json:24` — but no `BedrockRuntimeClient`, `InvokeModelCommand` or `ConverseCommand` usage was found in current tutor source. Intent is UNKNOWN.

**OBSERVED / REPORTED — LiteLLM:**
- REPORTED: tutor epic docs describe `LiteLLMProvider`, Claude Sonnet/Haiku and LiteLLM-to-Bedrock routing — `academy-tutor/docs/AT-E1-Infrastructure.md:4,8-14`. No LiteLLM source or dependency exists in current `academy-tutor/src` or `academy-tutor/package.json:22-31`.
- OBSERVED: infra still contains a LiteLLM image service and publish workflow — `academy-infra/docker/compose.aws.yml:28-32`, `academy-infra/.github/workflows/publish-litellm.yml:1-20` — and a model-alias config — `academy-infra/deploy/litellm/config.yaml:2-15`.
- OBSERVED: frontend tutor feature flag comments still tie the surface to a live LLM gateway — `academy-frontend/src/lib/tutor/config.ts:6-9`.
- REPORTED: API repo has a deprecated RAGAS/LiteLLM tutor pipeline — `academy-api/devops/pipelines/tutor-deploy.yml:28-35`.
- Apparent role: legacy documentation plus an infrastructure packaging/config path, not the current tutor generation provider. Whether LiteLLM is live is UNKNOWN.

**OBSERVED — Ollama / Nomic embeddings:**
- Tutor query embeddings use Nomic when `NOMIC_API_KEY` is present, otherwise a local Ollama fallback with `nomic-embed-text` — `academy-tutor/src/generation/embedding.provider.ts:4-5,19-21,31,40-47`.
- Platform ingestion mirrors the same choice — `academy-platform/pipeline/upsert.ts:10-17`.
- Infra docs say tutor embeddings must use Ollama, while the Compose embeddings service is commented out — `academy-infra/deploy/env/README.md:27-28,54-55`, `academy-infra/docker/compose.aws.yml:34-42`.
- Apparent role: local/test fallback in current code; intended deployment requirement in infra docs. Actual live branch is UNKNOWN.

**UNKNOWN — live environment:**
- Actual environment values, deployed model/provider, LiteLLM runtime status, Ollama/Nomic selection, corpus/index state and whether current local commits are deployed were not inspected. No secret values were read.

## 6. Major contradictions and uncertainties needing deeper inspection

1. **Deployment target:** Fly manifests exist in API/frontend/tutor; AWS ECR/SSM/Compose describes a lift-and-shift; frontend docs still say Cloudflare. OBSERVED: `academy-api/fly.toml:1-12`, `academy-frontend/fly.toml:1-33`, `academy-tutor/fly.toml:1-13`, `academy-infra/docker/compose.aws.yml:1-32`, `academy-frontend/README.md:20-25`. REPORTED legacy/continuity targets: `academy-infra/runbooks/railway-temporary-continuity-deployment.md:1-26`. Current live target UNKNOWN.
2. **Database target:** AWS RDS contract is source-only and marks Supabase migrations not adopted — OBSERVED: `academy-platform/aws-rds-execution-contract.json:5-10`. REPORTED audits still describe Supabase — `MINDFLEET-FULL-AUDIT-2026-11-06.md:11`, `academy-platform/docs/audits/2026-11-06/FULL-STACK-AUDIT-2026-11-06.md:5-18`. Live DB cutover UNKNOWN.
3. **AI provider/model:** docs describe LiteLLM/Claude while current code uses Mantle with `openai.gpt-oss-20b` — OBSERVED/REPORTED: `academy-tutor/docs/AT-E1-Infrastructure.md:4-14`, `academy-tutor/src/generation/mantle.provider.ts:39-41,70-76`. Infra LiteLLM config still exists — `academy-infra/deploy/litellm/config.yaml:2-15`. Which path is live UNKNOWN.
4. **API scope:** README/package describe a narrow gateway/auth/assessment API, while source mounts payments, orgs/admin, certificates, tutor relay, escalations and programmes — OBSERVED: `academy-api/README.md:1-2`, `academy-api/package.json:4`, `academy-api/src/app.ts:101-137`.
5. **JWT verification asymmetry:** API enforces RS256/JWKS/issuer checks — `academy-api/src/middlewares/auth.ts:422-449`; tutor verifies configured key and `retrieval:read` scope, accepting RS256/HS256 with a placeholder-key fallback and no observed issuer/JWKS validation — `academy-tutor/src/retrieval/jwt.service.ts:5-15`. Security posture not assessed.
6. **KMS claim vs implementation:** comments/logging imply KMS key sourcing, but no KMS SDK call exists — `academy-api/src/services/KmsService.ts:3-35`. Actual key provenance UNKNOWN.
7. **Contract drift:** API OpenAPI is marked deprecated — `academy-api/docs/openapi.yaml:1-14`; platform contract has only three paths — `academy-platform/contracts/openapi.yaml:14,35,56`; source API mounts many routes — `academy-api/src/app.ts:101-137`.
8. **Env provenance unresolved:** records show PENDING/BLOCKED/REFUSED states and no verified deployed values — `academy-infra/deploy/env/provenance.md:27-56,79-80,112-127`. Values were not inspected.
9. **Historical reports conflicted with current local code:** the replaced 2026-06 audit described tutor retrieval as mocked and infra as empty; current source has real retrieval services and populated infra tooling — prior `00_SUMMARY.md:17,25-26` compared with `academy-tutor/src/retrieval/vector.service.ts:18-27` and `academy-infra/docker/compose.aws.yml:1-45`. The refreshed component reports below supersede those historical claims.

## 7. Audit index

| File | Status |
|---|---|
| `_AUDIT/00_SUMMARY.md` (this report) | **Refreshed and reconciled in this work unit.** Current repository and system overview only. |
| [[academy-repository-audit-platform-v1.0|_AUDIT/01_platform.md]] | **Refreshed in this work unit.** Platform/data-model authority, AWS/Aurora migration chain, contracts, ingestion and RLS/auth contrast. |
| [[academy-repository-audit-api-v1.0|_AUDIT/02_api.md]] | **Refreshed in this work unit.** API routes, identity/authorization/RLS, tutor relay, assessment, payments/webhooks, orgs/admin and integrations. |
| [[academy-repository-audit-tutor-v1.0|_AUDIT/03_tutor.md]] | **Refreshed in this work unit.** Tutor turn flow, scoped token handling, retrieval/abstention, Mantle generation, embedding providers and docs drift. |
| [[academy-repository-audit-frontend-v1.0|_AUDIT/04_frontend.md]] | **Refreshed in this work unit.** Consolidated frontend audit; supersedes and replaces the split frontend reports. |
| [[academy-repository-audit-infra-v1.0|_AUDIT/05_infra.md]] | **Refreshed in this work unit.** Infra/release-control audit; supersedes and replaces the stale empty-scaffold infra report. |

The obsolete historical files `_AUDIT/04_frontend-deployed.md`, `_AUDIT/05_frontend-local.md`, `_AUDIT/06_frontend-diff.md` and `_AUDIT/07_infra.md` have been removed. All five component reports are complete; no further source-only repository pass is pending in this work unit.

## 8. Open items requiring separately authorised verification

- Establish the actual deployed target, commit/image SHAs and service health for API, frontend, tutor, LiteLLM and Metabase.
- Confirm whether the live database is AWS RDS/Aurora or legacy/mixed Supabase, and whether any migration ledger matches the AWS manifest.
- Verify identity flows and authorization enforcement across frontend Cognito/Amplify, API JWT/JWKS/identity mapping/RLS, tutor scoped-token checks and platform founder authority.
- Resolve current LLM routing: direct tutor Mantle HTTP versus LiteLLM/Bedrock, and embedding selection: Nomic versus Ollama.
- Verify SSM/Fly secret completeness and deployed env provenance without reading or recording values.
- Confirm whether RAGAS, E2E and contract-test gates exist outside `academy-infra`, whether they have passed, and which release policy/exception is approved.

The component audits remain AS-IS source/config evidence only; none of the open items was verified by live-system access.

## Vault intake changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Recorded Founder-supplied audit as draft evidence; added vault metadata and cross-report links. Source findings were not independently verified. |
