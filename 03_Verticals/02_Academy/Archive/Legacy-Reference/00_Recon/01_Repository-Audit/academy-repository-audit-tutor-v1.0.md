---
title: "Academy Repository Audit — Tutor"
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
  - "[[academy-repository-audit-frontend-v1.0]]"
  - "[[academy-repository-audit-infra-v1.0]]"
  - "[[academy-authorization-architecture-v1.0-superseded-2026-11-23]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/00_Recon/01_Repository-Audit/academy-repository-audit-tutor-v1.0.md"
tags: [academy, audit, repository-inventory, as-is]
---

> **Evidence boundary.** Founder-supplied OpenCode audit; repository and live-system findings have not been independently verified in this vault session. This is a source snapshot, not approval, proof of deployment or a system design. The source records an audit date of 2026-11-25, later than the vault intake date of 2026-11-23; preserve the source date pending clarification. Code paths refer to external Academy repositories, not files in this vault.

# 03 — academy-tutor Audit

**Audit date:** 2026-11-25<br>
**Repository:** `academy-tutor/`<br>
**Audit order:** 3 of 5 component reports.

## 1. Purpose and scope

`academy-tutor` is the TypeScript RAG turn service for the AI Tutor. The README describes it as the "TypeScript RAG pipeline, turn execution, and retrieval engine for the AI Tutor" (OBSERVED: `academy-tutor/README.md:1-2`). Current source centers on an Express `/v1/tutor/turn` route, retrieval over `chunks`, abstention/scope-out gates, grounded generation through a direct signed Bedrock Mantle request, Prometheus metrics and health checks.

This audit covers local source, config, docs, scripts and workflow evidence only. No service was started, no test or evaluation was run, no database/AWS/Fly/LiteLLM/Nomic/Ollama endpoint was contacted, and no secret value was inspected.

## 2. Repository snapshot and audit limitations

**OBSERVED — Git metadata at audit time:**
- Branch: `main`
- Working tree: clean (`git status --porcelain` returned no entries)
- Latest commit: `f0bc39458c3bf519ae0672945b8f0e03f2a01f91`
- Commit date: 2026-11-22T01:17:17+05:30

**OBSERVED — limitations:**
- Local `.env` exists and is gitignored; only variable names were observed, never values (OBSERVED: `academy-tutor/.env:1-12`, `academy-tutor/.gitignore:3,6-7`).
- Test/evaluation reports document PASS/FAIL claims, but no test or evaluation was executed here.
- RLS policy definitions are not in this repository; tenant isolation depends on external database policies (OBSERVED: `academy-tutor/src/retrieval/db.context.ts:21-39`).
- Finding labels: OBSERVED = local source/config/Git evidence; REPORTED = document claim not independently verified; UNKNOWN = not established from inspected evidence.

## 3. Technology, structure and major responsibilities

- Runtime deps are `@aws-crypto/sha256-js`, `@aws-sdk/client-bedrock-runtime`, `@aws-sdk/credential-provider-node`, `@smithy/signature-v4`, `express`, `jsonwebtoken`, `pg` and `prom-client` (OBSERVED: `academy-tutor/package.json:22-31`).
- Scripts provide `start`, `dev` and `test = vitest run`; no build/lint/typecheck/eval npm script was observed (OBSERVED: `academy-tutor/package.json:6-10`).
- Dev deps include TypeScript, tsx and Vitest (OBSERVED: `academy-tutor/package.json:32-40`).
- `tsconfig.json` enables strict mode, `noUncheckedIndexedAccess` and `exactOptionalPropertyTypes`, with `skipLibCheck: true` (OBSERVED: `academy-tutor/tsconfig.json:24-25`, `academy-tutor/tsconfig.json:36`, `academy-tutor/tsconfig.json:42`).
- Express app mounts `/v1` and `/metrics`; default port is 3001 (OBSERVED: `academy-tutor/src/api/server.ts:6-16`, `academy-tutor/src/config/env.ts:2`).
- Dockerfile uses Node 22 Alpine, creates an empty `.env`, exposes 3001 and runs `npm start` (OBSERVED: `academy-tutor/Dockerfile:1-15`).
- Fly config declares a Singapore region, forced HTTPS, auto-stop off and `min_machines_running = 0`; no `[env]` block is present (OBSERVED: `academy-tutor/fly.toml:1-13`).
- CI uses Node 20, `npm ci` and `npm test`; no build/typecheck/lint/eval step was observed (OBSERVED: `academy-tutor/.github/workflows/ci.yml:3-7`, `academy-tutor/.github/workflows/ci.yml:19`, `academy-tutor/.github/workflows/ci.yml:22-25`).
- Publish workflow is manual `workflow_dispatch`, uses OIDC permissions and builds/pushes an ECR image with a placeholder IAM role (OBSERVED: `academy-tutor/.github/workflows/publish.yml:3-4`, `academy-tutor/.github/workflows/publish.yml:8`, `academy-tutor/.github/workflows/publish.yml:13-19`).

## 4. Implemented capabilities by business function

### 4.1 Tutor turn request flow

- `POST /v1/tutor/turn` is the current turn route (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:95`).
- Request fields are `session_id`, `query`, optional `style_mode` and `history` (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:100`, `academy-tutor/src/types/contracts.ts:10-16`).
- Bearer token is required; missing token returns 400 and invalid token returns 401 (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:102-106`, `academy-tutor/src/api/tutor.controller.ts:114-120`).
- `GET /health` calls provider `healthCheck()` (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:86-93`).
- Turn IDs are Crockford ULIDs generated from timestamp plus crypto entropy (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:25-67`).
- History is sanitized with regex redactions before embedding (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:122-123`, `academy-tutor/src/pipeline/sanitization.service.ts:3-5`, `academy-tutor/src/pipeline/sanitization.service.ts:15-17`).
- Query embedding, scope-out pre-check, retrieval, dedupe/RRF, abstention decision and grounding generation occur sequentially in the controller (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:128`, `academy-tutor/src/api/tutor.controller.ts:135`, `academy-tutor/src/api/tutor.controller.ts:161-218`, `academy-tutor/src/api/tutor.controller.ts:220-248`, `academy-tutor/src/api/tutor.controller.ts:250-279`).
- Response contract includes `audit_ref`, `decision`, `answer`, optional citations, abstention fields, chunk IDs/scores, model and latency (OBSERVED: `academy-tutor/src/types/contracts.ts:21-35`).
- Abstain responses observed with `escalation_triggered:false`; answer responses observed without `escalation_triggered` (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:142-155`, `academy-tutor/src/api/tutor.controller.ts:231-244`, `academy-tutor/src/api/tutor.controller.ts:264-277`).
- `TutorUnavailableError` maps to 503 `{error:'tutor_unavailable',retryable:true}`; other errors map to 500 with details (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:281-293`).
- Metrics counters/histograms cover decisions, abstention reasons, model calls/tokens, latency and `fallback_mock` (OBSERVED: `academy-tutor/src/metrics/metrics.ts:11-68`, `academy-tutor/src/metrics/metrics.ts:50`).

### 4.2 Retrieval and corpus boundary

- Vector search uses pgvector cosine distance `1 - (embedding <=> $1::vector)`, filters `agent_scope='tutor'`, default min similarity 0.10 and limit 10 (OBSERVED: `academy-tutor/src/retrieval/vector.service.ts:22-46`).
- Vector result fields are `chunk_id` from `id`, `document_id` from `file_path`, `content`, `score`, `section_heading` and `chapter_id` (OBSERVED: `academy-tutor/src/retrieval/vector.service.ts:4-11`, `academy-tutor/src/retrieval/vector.service.ts:52-59`).
- Keyword search uses `ts_rank_cd(search_vector, websearch_to_tsquery('english',$1))`, filters `agent_scope='tutor'`, requires a match and limits to 10 (OBSERVED: `academy-tutor/src/retrieval/keyword.service.ts:19-41`).
- RRF fusion uses k=60, top_k=8, score sum `1/(k+rank)` and deterministic chunk-id tie-break (OBSERVED: `academy-tutor/src/retrieval/rrf.engine.ts:14-15`, `academy-tutor/src/retrieval/rrf.engine.ts:22-32`, `academy-tutor/src/retrieval/rrf.engine.ts:59-65`).
- Dedupe enforces strict dimension checks and applies same-document cosine threshold 0.90, keeping the higher score (OBSERVED: `academy-tutor/src/retrieval/dedupe.service.ts:33-34`, `academy-tutor/src/retrieval/dedupe.service.ts:59-62`, `academy-tutor/src/retrieval/dedupe.service.ts:72-92`).
- Candidate embeddings are loaded by `SELECT id, embedding::text AS embedding FROM chunks WHERE id = ANY($1::uuid[])` (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:172-193`).
- Tenant context is set in a transaction with `request.jwt.claims`, Cognito-sub claim, tenant GUC and optional role; rollback occurs on error (OBSERVED: `academy-tutor/src/retrieval/db.context.ts:21-39`).
- Vector/keyword SQL contains no explicit tenant predicate; tenant isolation depends on external RLS policy behavior (OBSERVED: `academy-tutor/src/retrieval/vector.service.ts:42-46`, `academy-tutor/src/retrieval/keyword.service.ts:37-41`).
- `MOCK_RETRIEVAL` is parsed but no consuming implementation was observed in vector/keyword services (OBSERVED: `academy-tutor/src/config/env.ts:11`).

### 4.3 Scope-out, abstention and grounding

- Abstention gate requires at least 2 chunks and max similarity threshold 0.70; reason codes include `no_chunks` and `low_score` (OBSERVED: `academy-tutor/src/pipeline/abstention.service.ts:11-13`, `academy-tutor/src/pipeline/abstention.service.ts:23-45`).
- Scope-out classifier combines a keyword gate or exemplar cosine threshold 0.88 and skips LLM call after keyword match (OBSERVED: `academy-tutor/src/pipeline/scope.out.classifier.ts:43-47`, `academy-tutor/src/pipeline/scope.out.classifier.ts:68-99`).
- Scope-out fixtures contain 12 apparatus keywords and 11 fixed exemplar phrases (OBSERVED: `academy-tutor/src/pipeline/scope.out.exemplars.ts:31-44`, `academy-tutor/src/pipeline/scope.out.exemplars.ts:46-66`).
- Local cosine in scope-out truncates to `Math.min(a.length,b.length)` and does not enforce dimension equality, unlike dedupe (OBSERVED: `academy-tutor/src/pipeline/scope.out.classifier.ts:116-129`, `academy-tutor/src/retrieval/dedupe.service.ts:33-34`).
- Six style modes are registered with a standard fallback (OBSERVED: `academy-tutor/src/generation/prompt/style.router.ts:16-21`, `academy-tutor/src/generation/prompt/style.router.ts:28-37`).
- Prompt templates require strict grounding in provided context and `[Source X]` citations (OBSERVED: `academy-tutor/src/generation/prompt/templates/standard.prompt.ts:12`, `academy-tutor/src/generation/prompt/templates/exam.prompt.ts:12`).
- Grounding builds `[Source N | ID | Doc]` context, truncates history to last 3 turns and calls generation with `temperature:0.1`, `maxTokens:1000` (OBSERVED: `academy-tutor/src/pipeline/grounding.service.ts:106-129`).
- Citation markers are parsed from output, retried once with an enforcement suffix, then deterministic Source 1..N fallback is applied if still uncited (OBSERVED: `academy-tutor/src/pipeline/grounding.service.ts:42-91`, `academy-tutor/src/pipeline/grounding.service.ts:131-152`).
- Governance/grounding/citation constraints are not defined in the persona charter (OBSERVED: `academy-tutor/src/persona/charter.ts:10-13`).
- No claim-by-claim verification against retrieved chunks was observed beyond prompt instructions and citation parsing (OBSERVED: `academy-tutor/src/pipeline/grounding.service.ts:42-152`, `academy-tutor/src/generation/prompt/templates/standard.prompt.ts:12`).

### 4.4 Generation provider and embeddings

- Current provider is `MantleProvider`, constructed by the controller (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:75`).
- Source defaults are Mantle base URL constant, model `openai.gpt-oss-20b`, region `ap-south-1`, signing service `bedrock-mantle`, timeout 30000 ms and retries 3 (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:39-50`).
- Provider uses AWS default credential chain and SigV4 signing with SHA-256, not the declared Bedrock Runtime SDK (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:70-84`, `academy-tutor/src/generation/mantle.provider.ts:188-216`, `academy-tutor/package.json:24`).
- Generation posts an OpenAI-style body to `/chat/completions` with signed headers and `AbortController`; response parses `choices[0].message.content` and usage (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:128-152`, `academy-tutor/src/generation/mantle.provider.ts:158-166`).
- Provider-level default temperature is 0.7; grounding path supplies 0.1 (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:141`, `academy-tutor/src/pipeline/grounding.service.ts:126-129`).
- Empty completion, timeout, credential, network and HTTP failures are treated as upstream failures; typed `TutorUnavailableError` is returned after retries (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:160-164`, `academy-tutor/src/generation/mantle.provider.ts:222-250`).
- Mock gate is opt-in by named variable and returns a fixed fabricated answer string on upstream failure (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:51-52`, `academy-tutor/src/generation/mantle.provider.ts:76`, `academy-tutor/src/generation/mantle.provider.ts:174-180`).
- Health check is signed `GET /models` with a 5-second timeout and boolean `response.ok` (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:252-274`).
- Embedding provider states a 768-dimension assumption but does not validate it (OBSERVED: `academy-tutor/src/generation/embedding.provider.ts:1-11`, `academy-tutor/src/generation/embedding.provider.ts:18-58`).
- Nomic model `nomic-embed-text-v1.5` is used when a named API key is present; otherwise Ollama model `nomic-embed-text` at a default local host is used (OBSERVED: `academy-tutor/src/generation/embedding.provider.ts:19-21`, `academy-tutor/src/generation/embedding.provider.ts:31`, `academy-tutor/src/generation/embedding.provider.ts:47`).
- No model seed or top_p parameter was observed in generation responses (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:138-143`).

### 4.5 Audit and escalation ownership

- `AuditClient` class POSTs to the API tutor-audit path with 3 retries and throws `AUDIT_FAIL: G2 hard-stop constraint violated.` (OBSERVED: `academy-tutor/src/pipeline/audit.service.ts:12-54`).
- Its fallback DLQ is only `console.error` (OBSERVED: `academy-tutor/src/pipeline/audit.service.ts:51-54`).
- `EscalationService` is fire-and-forget POST with 2 retries (OBSERVED: `academy-tutor/src/pipeline/escalation.service.ts:11-45`).
- Neither `AuditClient` nor `EscalationService` is instantiated by the current turn controller; comments/flags indicate audit and escalation are handled upstream by the API relay (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:3-18`, `academy-tutor/src/api/tutor.controller.ts:225`, `academy-tutor/src/api/tutor.controller.ts:238`, `academy-tutor/src/api/tutor.controller.ts:259`).
- No `AUDIT_FAIL` 500 path was observed in the controller error handling (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:281-293`).
- Deterministic query hash service exists but is not imported by the controller (OBSERVED: `academy-tutor/src/pipeline/hash.service.ts:3-13`, `academy-tutor/src/api/tutor.controller.ts:3-18`).

## 5. Interfaces with other components and external services

- **API relay:** supplies the scoped G1 JWT and consumes the tutor turn response; API-side relay evidence is in [[academy-repository-audit-api-v1.0|_AUDIT/02_api.md]].
- **Database:** `pg` transaction context sets JWT/tenant claims for retrieval; actual RLS policies are external to this repo (OBSERVED: `academy-tutor/src/retrieval/db.context.ts:21-39`).
- **Bedrock Mantle:** direct SigV4-signed HTTP chat-completions and models health endpoint (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:39-50`, `academy-tutor/src/generation/mantle.provider.ts:128-152`, `academy-tutor/src/generation/mantle.provider.ts:252-274`).
- **LiteLLM:** no current source file or `src/**` implementation was observed; docs and ignored/local env variable names refer to it (REPORTED: `academy-tutor/docs/AT-E1-Infrastructure.md:4-14`, OBSERVED: `academy-tutor/.env:6-7`).
- **Embeddings:** Nomic via named key/URL or Ollama via named host/model (OBSERVED: `academy-tutor/src/generation/embedding.provider.ts:19-21`, `academy-tutor/src/generation/embedding.provider.ts:31`, `academy-tutor/src/generation/embedding.provider.ts:47`).
- **API audit/escalation:** client classes exist but current controller delegates side effects upward (OBSERVED: `academy-tutor/src/pipeline/audit.service.ts:12-54`, `academy-tutor/src/pipeline/escalation.service.ts:11-45`, `academy-tutor/src/api/tutor.controller.ts:225,238,259`).
- **Metrics:** Prometheus registry exposed at `/metrics` (OBSERVED: `academy-tutor/src/metrics/metrics.ts:11-68`, `academy-tutor/src/api/server.ts:13-16`).
- **Evaluation:** native TypeScript RAGAS-style metrics and a manual harness exist; stored reports claim remote runs and failing gates (OBSERVED: `academy-tutor/src/ragas/metrics.ts:4-11`, `academy-tutor/scripts/ragas.harness.ts:14,25-26,29-40`, REPORTED: `academy-tutor/ragas-report-AP-S5-v3.json:2-4,23-24,29`).

## 6. Identity, authorization, tenant/data boundaries and safeguards

- JWT verification currently accepts RS256 and HS256 with a placeholder fallback key (OBSERVED: `academy-tutor/src/retrieval/jwt.service.ts:5-8`).
- Only `scope === 'retrieval:read'` is checked; no issuer, audience, JWKS, key ID or `token_use` validation was observed (OBSERVED: `academy-tutor/src/retrieval/jwt.service.ts:10-13`, `academy-tutor/src/retrieval/jwt.service.ts:16-24`).
- `tenant_id` and `sub` are taken from JWT claims and passed into tenant context, but missing tenant is not explicitly required or validated before `withTenantContext` (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:111-116`, `academy-tutor/src/api/tutor.controller.ts:161-163`).
- A separate auth middleware exists with 401 missing-header, claim attachment and 403 validation paths, but it is not mounted in the current server/controller flow (OBSERVED: `academy-tutor/src/retrieval/auth.middleware.ts:4-30`, `academy-tutor/src/api/server.ts:6-16`, `academy-tutor/src/api/tutor.controller.ts:95-120`).
- `db.context.ts` comments claim RS256/JWKS Cognito issuer validation in the retrieval auth layer, but the observed JWT service does not implement it (OBSERVED: `academy-tutor/src/retrieval/db.context.ts:3-5`, `academy-tutor/src/retrieval/jwt.service.ts:5-25`).
- Scope-out classifier prevents apparatus questions from reaching generation when keyword/exemplar gates fire (OBSERVED: `academy-tutor/src/pipeline/scope.out.classifier.ts:43-47`, `academy-tutor/src/pipeline/scope.out.classifier.ts:68-99`).
- Sanitization regexes redact emails, phone-like strings and SSN-like strings from history (OBSERVED: `academy-tutor/src/pipeline/sanitization.service.ts:3-5`, `academy-tutor/src/pipeline/sanitization.service.ts:15-17`).
- No request size limit or rate-limit middleware was observed in the tutor server; upstream gateway controls are UNKNOWN (OBSERVED: `academy-tutor/src/api/server.ts:6-16`).
- Configurable Nomic URL receives a named API key as Bearer token; no TLS-verification override was observed (OBSERVED: `academy-tutor/src/generation/embedding.provider.ts:19-29`).

## 7. Configuration and runtime dependencies — names only

- Validated config names/default categories: `PORT`, `ACADEMY_API_URL`, `G1_JWT_PUBLIC_KEY`, `DATABASE_URL`, `BEDROCK_REGION`, `MANTLE_BASE_URL`, `MANTLE_MODEL`, `MANTLE_TIMEOUT_MS`, `MANTLE_MAX_RETRIES`, `MOCK_RETRIEVAL` (OBSERVED: `academy-tutor/src/config/env.ts:1-12`).
- Source constants use default region `ap-south-1`, model `openai.gpt-oss-20b`, 30000 ms timeout and 3 retries (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:39-50`).
- Embedding config names: `NOMIC_API_KEY`, `NOMIC_API_URL`, `OLLAMA_HOST` (OBSERVED: `academy-tutor/src/generation/embedding.provider.ts:19-21`).
- Mock gate name: `TUTOR_ALLOW_MOCK`; it is read directly from process environment and is not declared in validated config (OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:76`, `academy-tutor/src/config/env.ts:1-12`).
- Ignored/local env names include `LITELLM_BASE_URL`, `LITELLM_API_KEY`, `NOMIC_API_KEY`, `NOMIC_API_URL` and a duplicate `G1_JWT_PUBLIC_KEY`; no current `src/**` LiteLLM consumer was observed (OBSERVED: `academy-tutor/.env:1-12`).
- Script-only names include `JWT_SECRET`, `TUTOR_BASE_URL`, `G1_JWT_PRIVATE_KEY`, `G1_PRIVATE_KEY_PATH`, `HOME` and `DATABASE_URL` (OBSERVED: `academy-tutor/scripts/generate-token.ts:10`, `academy-tutor/scripts/e2e-test.ts:5`, `academy-tutor/scripts/ragas.harness.ts:73-82`, `academy-tutor/scripts/acceptance-multiturn.ts:19,21`).
- Test-only names include `TUTOR_TEST_GENERATE`, `TUTOR_TEST_LOW_SCORE`, `NOMIC_API_KEY`, `OLLAMA_HOST` and `G1_JWT_PUBLIC_KEY` (OBSERVED: `academy-tutor/src/api/tutor.controller.test.ts:14,47,157,159,182-183,188,192,217-218`, `academy-tutor/src/generation/embedding.provider.test.ts:15-20,66`, `academy-tutor/src/retrieval/jwt.service.test.ts:15`).
- No secret values, credential contents, private keys, connection strings or account identifiers were inspected.

## 8. Relevant tests and evidence — existence only, not results

- Test script is Vitest (OBSERVED: `academy-tutor/package.json:9`); no separate Vitest/Jest config file was observed.
- Provider tests exist for Mantle and embeddings, including SigV4, mock-gate and token-metric cases (OBSERVED: `academy-tutor/src/generation/mantle.provider.test.ts:1,57-98,162-221,238-254`, `academy-tutor/src/generation/embedding.provider.test.ts:1`).
- Retrieval tests exist for JWT, DB context, vector, keyword, RRF and dedupe (OBSERVED: `academy-tutor/src/retrieval/jwt.service.test.ts:1`, `academy-tutor/src/retrieval/db.context.test.ts:1`, `academy-tutor/src/retrieval/vector.service.test.ts:1`, `academy-tutor/src/retrieval/keyword.service.test.ts:1`, `academy-tutor/src/retrieval/rrf.engine.test.ts:1`, `academy-tutor/src/retrieval/dedupe.service.test.ts:1`).
- JWT tests explicitly identify a pre-G1 HS256 contract and cover HS256 wrong-key rejection and middleware scope checks (OBSERVED: `academy-tutor/src/retrieval/jwt.service.test.ts:6-8`, `academy-tutor/src/retrieval/jwt.service.test.ts:64-69`, `academy-tutor/src/retrieval/jwt.service.test.ts:111-124`).
- Pipeline tests exist for hash, sanitization, abstention, grounding, audit, escalation and scope-out (OBSERVED: `academy-tutor/src/pipeline/hash.service.test.ts:1`, `academy-tutor/src/pipeline/sanitization.service.test.ts:1`, `academy-tutor/src/pipeline/abstention.service.test.ts:1`, `academy-tutor/src/pipeline/grounding.service.test.ts:1`, `academy-tutor/src/pipeline/audit.service.test.ts:1`, `academy-tutor/src/pipeline/escalation.service.test.ts:1`, `academy-tutor/src/pipeline/scope.out.classifier.test.ts:1`).
- Controller tests mock provider/JWT/retrieval and cover 503 outage and low-score abstention cases (OBSERVED: `academy-tutor/src/api/tutor.controller.test.ts:1,8-27,156-185,187-220`).
- Prompt, RAGAS metric and golden-seed tests exist (OBSERVED: `academy-tutor/src/generation/prompt/prompt.builder.test.ts:1`, `academy-tutor/src/generation/prompt/style.router.test.ts:1`, `academy-tutor/src/ragas/metrics.test.ts:1`, `academy-tutor/src/golden/golden.qa.seed.test.ts:1`).
- Stored RAGAS reports claim remote runs with failing outcomes; no later passing report was observed (REPORTED: `academy-tutor/ragas-report-AP-S5.json:2-4,23-24,29`, `academy-tutor/ragas-report-AP-S5-v2.json:2-4,23-24,29`, `academy-tutor/ragas-report-AP-S5-v3.json:2-4,23-24,29`).
- No tests, build, typecheck, lint or evaluations were run during this audit.

## 9. Contradictions, incomplete areas and unknowns

1. **Provider docs vs source:** docs claim LiteLLM file/provider and Claude Sonnet/Haiku routing, while source uses direct signed Mantle requests with `openai.gpt-oss-20b` (REPORTED: `academy-tutor/docs/AT-E1-Infrastructure.md:4-14`, `academy-tutor/docs/AT-E3-Governance.md:46`, `academy-tutor/docs/AT-E4-Prompting.md:34,44`; OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:39-41,145-152`).
2. **Route/shape drift:** docs and old scripts use `/api`, `/health`, `/tutor/query`, `jwtToken`, `styleMode` and `status`, while current source uses `/v1`, `/v1/health`, `/v1/tutor/turn`, Bearer token, `style_mode` and `decision` (REPORTED: `academy-tutor/docs/API-Report.md:4-14,29-50,60`; OBSERVED: `academy-tutor/src/api/server.ts:10`, `academy-tutor/src/api/tutor.controller.ts:86-100,264-267`).
3. **Auth weakness:** mixed RS256/HS256 acceptance, placeholder fallback key and no issuer/audience/JWKS checks conflict with G1-style scoped-token expectations (OBSERVED: `academy-tutor/src/retrieval/jwt.service.ts:5-25`, `academy-tutor/src/retrieval/db.context.ts:3-5`).
4. **Tenant validation gap:** tenant is consumed but not explicitly required; SQL has no tenant predicate and depends on external RLS (OBSERVED: `academy-tutor/src/api/tutor.controller.ts:111-116,161-163`, `academy-tutor/src/retrieval/vector.service.ts:42-46`, `academy-tutor/src/retrieval/keyword.service.ts:37-41`).
5. **Audit/escalation split:** docs describe tutor-owned hard-stop audit and escalation, but current controller does not instantiate those classes; API relay owns those side effects (REPORTED: `academy-tutor/docs/AT-E3-Governance.md:16-33,50-55`; OBSERVED: `academy-tutor/src/api/tutor.controller.ts:3-18,225,238,259,281-293`).
6. **Embedding dimension inconsistency:** stated 768 dimensions are not validated; tests use 1–3 dimensions in places, and scope-out cosine handles mismatched dimensions differently from dedupe (OBSERVED: `academy-tutor/src/generation/embedding.provider.ts:1-11,18-58`, `academy-tutor/src/generation/embedding.provider.test.ts:23,41,56`, `academy-tutor/src/pipeline/scope.out.classifier.ts:116-129`, `academy-tutor/src/retrieval/dedupe.service.ts:33-34`).
7. **Node version mismatch:** CI uses Node 20 while Dockerfile uses Node 22 (OBSERVED: `academy-tutor/.github/workflows/ci.yml:19`, `academy-tutor/Dockerfile:1`).
8. **Region/name drift:** docs describe Mumbai/via LiteLLM while source default region is `ap-south-1` and Fly region is Singapore (REPORTED: `academy-tutor/docs/AT-E1-Infrastructure.md:9`; OBSERVED: `academy-tutor/src/generation/mantle.provider.ts:39-50`, `academy-tutor/fly.toml:2`).
9. **Eval state:** stored RAGAS reports list failing gates; no passing replacement was observed (REPORTED: `academy-tutor/ragas-report-AP-S5-v3.json:23-29`).
10. **UNKNOWN:** deployed provider path, real production key configuration, whether `TUTOR_ALLOW_MOCK` is enabled, actual RLS policy behavior, Nomic/Ollama production egress, upstream rate limiting, whether LiteLLM exists outside this repo, and whether the manual ECR publish links to a live Fly deployment.

## 10. Questions for later verification and related reports

Questions requiring separately authorised live/config verification:
- Which provider path is live: direct Mantle HTTP, LiteLLM gateway, Bedrock Runtime SDK or mock?
- Is the G1 verification key strictly RS256 with no HS256 fallback, and are issuer/audience/token-use enforced anywhere upstream?
- Which service owns audit hard-stop and escalation in the deployed request path?
- Are RLS policies present on the DB used by vector/keyword retrieval, and do they enforce tenant scope?
- Is Nomic or Ollama used for embeddings, and what dimension is actually stored?
- Is `TUTOR_ALLOW_MOCK` disabled in production?
- Which stored RAGAS report is authoritative, and has any later evaluation passed?
- Are there upstream request size/rate-limit controls for `/v1/tutor/turn`?

Related audit reports:
- [[academy-repository-audit-summary-v1.0|_AUDIT/00_SUMMARY.md]]
- [[academy-repository-audit-platform-v1.0|_AUDIT/01_platform.md]]
- [[academy-repository-audit-api-v1.0|_AUDIT/02_api.md]]
- [[academy-repository-audit-frontend-v1.0|_AUDIT/04_frontend.md]]
- [[academy-repository-audit-infra-v1.0|_AUDIT/05_infra.md]]

## Vault intake changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Recorded Founder-supplied audit as draft evidence; added vault metadata and cross-report links. Source findings were not independently verified. |
