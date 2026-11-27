---
title: "Academy Repository Audit — Infra"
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
  - "[[academy-repository-audit-frontend-v1.0]]"
  - "[[academy-authorization-architecture-v1.0-superseded-2026-11-23]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/00_Recon/01_Repository-Audit/academy-repository-audit-infra-v1.0.md"
tags: [academy, audit, repository-inventory, as-is]
---

> **Evidence boundary.** Founder-supplied OpenCode audit; repository and live-system findings have not been independently verified in this vault session. This is a source snapshot, not approval, proof of deployment or a system design. The source records an audit date of 2026-11-25, later than the vault intake date of 2026-11-23; preserve the source date pending clarification. Code paths refer to external Academy repositories, not files in this vault.

# 05 — academy-infra Audit

**Audit date:** 2026-11-25<br>
**Repository:** `academy-infra/`<br>
**Audit order:** 5 of 5 component reports.

This report supersedes the historical `_AUDIT/07_infra.md`, which described an empty scaffold. Current local source contains release contracts, Docker/Compose artifacts, Fly configs, deployment/readiness scripts, operational runbooks and tests. All release/execution materials inspected are source-only unless explicitly stated otherwise.

## 1. Purpose and scope

The README still describes `academy-infra` as "Cloudflare/Supabase deploy, CI/CD, observability, RAGAS CI gate, runbooks, E2E harness, and contract tests" (REPORTED: `academy-infra/README.md:2`). Current material is instead centered on AWS-only source-only cutover readiness: release manifest/attestations, negative proof, QA contracts, environment provenance, Compose/Docker artifacts, LiteLLM/Metabase Fly configs, Aurora migration tooling and runbooks (OBSERVED: `academy-infra/release-ops/mvp-release-manifest.json:2-12`, `academy-infra/release-ops/aws-only-negative-proof.json:4-9`, `academy-infra/docker/compose.aws.yml:3-45`).

No AWS, Fly, Cloudflare, Supabase, database, registry or hosted endpoint was contacted. No secret value, account identifier, endpoint value, credential, encrypted value or connection string was inspected.

## 2. Repository snapshot and audit limitations

**OBSERVED — Git metadata at audit time:**
- Branch: `main`
- Working tree: clean (`git status --porcelain` returned no entries)
- Latest commit: `462984cb8c34f3e2357ac974e4272d2815594207`
- Commit date: 2026-11-23T00:08:33+05:30

**OBSERVED — limitations:**
- Release manifest pins an older `academy-infra` commit and notes tracked artifacts changed after that pin (OBSERVED: `academy-infra/release-ops/mvp-release-manifest.json:40`, `academy-infra/release-ops/academy-infra-attestation.json:4-10`).
- Runtime states in runbooks are reported historical observations, not live verification (REPORTED: `academy-infra/runbooks/production-baseline-register.md:3-5`, `academy-infra/runbooks/production-baseline-register.md:45-53`).
- No SSM/Fly secret list was run; env provenance records names only and zero values verified (OBSERVED: `academy-infra/deploy/env/provenance.md:3-5`, `academy-infra/deploy/env/provenance.md:133-135`, `academy-infra/deploy/env/CHECK.md:97-104`).
- Finding labels: OBSERVED = local source/config/Git evidence; REPORTED = document claim not independently verified; UNKNOWN = not established from inspected evidence.

## 3. Technology, structure and major responsibilities

- Only one GitHub workflow was observed: `publish-litellm.yml`, manual `workflow_dispatch` only, with ECR login/build/push and no deploy step (OBSERVED: `academy-infra/.github/workflows/publish-litellm.yml:2-20`).
- Release manifest is schema version 1, source-only, `executionEnabled: false`, immutable commit authority only (OBSERVED: `academy-infra/release-ops/mvp-release-manifest.json:2-11`).
- Manifest pins four components — platform, API, frontend and infra — with commit IDs, attestation paths/hashes and rollback targets (OBSERVED: `academy-infra/release-ops/mvp-release-manifest.json:13-52`).
- Contract refs, artifact hashes and validation refs are pinned; manifest explicitly authorises no runtime action (OBSERVED: `academy-infra/release-ops/mvp-release-manifest.json:53-59`, `academy-infra/release-ops/mvp-release-manifest.json:60-116`).
- Repo contains Python/AWS CLI tooling under `deploy/aurora/` and `deploy/launch/`, Node/k6 benchmarking, Docker/Compose files, Fly configs and offline tests (OBSERVED: `academy-infra/deploy/aurora/single_migration_executor.py:2-6`, `academy-infra/deploy/launch/bootstrap_qa_core.py:2-12`, `academy-infra/benchmarks/fly-capacity.js:1`, `academy-infra/tests/aurora/test_single_migration_executor.py:4-8`).
- Observability, command-centre, E2E and contract-test directories are effectively marker-only; claimed RAGAS CI gate and E2E harness are not implemented here (OBSERVED: `academy-infra/observability/.gitkeep`, `academy-infra/command-centre/.gitkeep`, `academy-infra/ragas-ci/.gitkeep`, `academy-infra/tests/e2e/.gitkeep`, `academy-infra/tests/contract/.gitkeep`).

## 4. Implemented capabilities by business function

### 4.1 Release authority and gates

- Release manifest status is `source-only-reviewed-pending-authorisation`, with `executionEnabled: false` (OBSERVED: `academy-infra/release-ops/mvp-release-manifest.json:6-11`).
- Infra attestation declares `aws-source-only-runner`, attested-commit authority and no mutable branch authority (OBSERVED: `academy-infra/release-ops/academy-infra-attestation.json:5-9`).
- Attestation pins four source artifacts and states no secret, credential, account, live endpoint or runtime instruction (OBSERVED: `academy-infra/release-ops/academy-infra-attestation.json:11-29`).
- AWS-only negative proof targets `aws-only`, declares zero active Supabase/Resend traces and names Razorpay as the external exception (OBSERVED: `academy-infra/release-ops/aws-only-negative-proof.json:4-9`).
- Negative proof covers runtime, manifest, env template, deploy config, CI and credential contract classes; docs/tests/guards/legacy evidence are explicitly nonblocking when non-execution is shown (OBSERVED: `academy-infra/release-ops/aws-only-negative-proof.json:67-112`, `academy-infra/release-ops/aws-only-negative-proof.json:141-212`).
- Negative proof scanning policy skips `.env`, uses text files only, does not emit matched lines, and declares expected gate PASS at current source state (OBSERVED: `academy-infra/release-ops/aws-only-negative-proof.json:231-275`).
- Release operations runbook says current pack is source-only reviewed with execution disabled and no deploy/migrate/scrape/provider contact (OBSERVED: `academy-infra/runbooks/academy-release-operations.md:3-5`, `academy-infra/runbooks/academy-release-operations.md:12-14`).
- Preflight is read-only and expected to return BLOCK while active blocked-vendor findings exist; PASS requires zero active Supabase/Resend traces and future enablement needs separate authorisation (OBSERVED: `academy-infra/runbooks/academy-release-operations.md:9`, `academy-infra/runbooks/academy-release-operations.md:21-39`).
- Runtime acceptance matrix is source-only, `executionEnabled: false`, defaults all cases to `pending-authorisation`, and forbids passed/executed/verified-live status (OBSERVED: `academy-infra/release-ops/runtime-acceptance-matrix.json:4-8`).
- Health-alerting, backup/restore/rollback and restricted-QA contracts all declare `executionEnabled: false` (OBSERVED: `academy-infra/release-ops/health-alerting-contract.json:4-5`, `academy-infra/release-ops/backup-restore-rollback-contract.json:4-5`, `academy-infra/release-ops/restricted-qa-contract.json:3-5`).

### 4.2 Runtime topology artifacts

- Compose defines four services: API, frontend, tutor and LiteLLM, using ECR image names and `env_file` caches (OBSERVED: `academy-infra/docker/compose.aws.yml:3-32`).
- Published internal/host ports are API 8000→3000, frontend 3000→3000, tutor 8001→3001 and LiteLLM 4000→4000 (OBSERVED: `academy-infra/docker/compose.aws.yml:8,20,26,32`).
- Services use `restart: unless-stopped`; API healthcheck targets `/health` (OBSERVED: `academy-infra/docker/compose.aws.yml:6,18,24,30`, `academy-infra/docker/compose.aws.yml:9-14`).
- Website is deliberately absent from Compose; no profiles or build contexts were observed in the service definitions (OBSERVED: `academy-infra/docker/compose.aws.yml:2-45`).
- Ollama embeddings service is commented out, with port 11434 and a model cache (OBSERVED: `academy-infra/docker/compose.aws.yml:34-42`).
- API Dockerfile pins a Node base digest and exports internal port 3000 (OBSERVED: `academy-infra/docker/api/Dockerfile:1,10,12,19-26`).
- Frontend Dockerfile uses `VITE_*` build args and a BuildKit secret mount for Cognito names, then a production runner on port 3000 (OBSERVED: `academy-infra/docker/frontend/Dockerfile:9-15`, `academy-infra/docker/frontend/Dockerfile:18-28`, `academy-infra/docker/frontend/Dockerfile:34-41`).
- Tutor Dockerfile installs local package files, exposes 3001 and runs `npm start` (OBSERVED: `academy-infra/docker/tutor/Dockerfile:5-15`).
- Docker LiteLLM Dockerfile copies a `config.yaml` from its build context; no such file was observed in that directory, while the workflow builds the `deploy/litellm` context (OBSERVED: `academy-infra/docker/litellm/Dockerfile:1-3`, `academy-infra/.github/workflows/publish-litellm.yml:17-20`).
- LiteLLM Fly config exists with internal port 4000, forced HTTPS, auto-stop off and shared 1x/2 GB VM (OBSERVED: `academy-infra/deploy/litellm/fly.toml:1-13`).
- Metabase Fly config exists with a mounted volume, internal port 3000, `/api/health` check and shared 2x/4 GB VM (OBSERVED: `academy-infra/deploy/metabase/fly.toml:1-25`).

### 4.3 LiteLLM, Metabase, Aurora and QA tooling

- LiteLLM config defines two Bedrock model entries and references named env values for API key and master key (OBSERVED: `academy-infra/deploy/litellm/config.yaml:1-15`).
- Metabase docs describe source-only RDS readiness, least-privilege reporting principal, curated aggregate views, base-table denial and no tenant identifiers (REPORTED: `academy-infra/deploy/metabase/README.md:3-6`, `academy-infra/deploy/metabase/README.md:28-46`).
- Metabase env names include app DB target/credential refs, reporting DB credential ref, SSL mode, encryption key and Jetty/timezone settings (OBSERVED: `academy-infra/deploy/metabase/.env.example:10-18`).
- Aurora single-migration executor uses Python stdlib plus a read-only Node validator and fails closed for AWS-mode execution operations (OBSERVED: `academy-infra/deploy/aurora/single_migration_executor.py:2-6`, `academy-infra/deploy/aurora/single_migration_executor.py:30-34`).
- Aurora executor pins legacy hotfix identity/paths, platform contract/validator pins and bundle/Node pins (OBSERVED: `academy-infra/deploy/aurora/single_migration_executor.py:68-85`, `academy-infra/deploy/aurora/single_migration_executor.py:89-107`, `academy-infra/deploy/aurora/single_migration_executor.py:117-132`).
- Aurora executor forbids secret env names and unsafe CLI flags, permanently disables legacy runtime, and permits credentials only through whitelisted child env rather than argv (OBSERVED: `academy-infra/deploy/aurora/single_migration_executor.py:187-203`, `academy-infra/deploy/aurora/single_migration_executor.py:205-242`, `academy-infra/deploy/aurora/single_migration_executor.py:551-607`).
- Aurora runbook states canonical contract is pinned, execution disabled, PR unmerged and no live action; future execution requires re-pinned contract, ledger, least-privilege role and Founder approval (OBSERVED: `academy-infra/runbooks/aurora-single-migration-20261118170637.md:3-7`, `academy-infra/runbooks/aurora-single-migration-20261118170637.md:50-70`).
- QA bootstrap spec defines public SPA client with PKCE/code flow, DB-backed role authority, HTTPS-only origins, no wildcards, SES/private-S3 checks and read-only QA invariants (OBSERVED: `academy-infra/deploy/launch/qa_bootstrap_spec.json:7-33`, `academy-infra/deploy/launch/qa_bootstrap_spec.json:47-66`, `academy-infra/deploy/launch/qa_bootstrap_spec.json:68-100`, `academy-infra/deploy/launch/qa_bootstrap_spec.json:120-155`).
- QA bootstrap script is dry-run by default; AWS CLI execution requires explicit execute and confirmation flags (OBSERVED: `academy-infra/deploy/launch/bootstrap_qa_core.py:2-12`, `academy-infra/deploy/launch/bootstrap_qa_core.py:45-61`).
- Release readiness script scans sibling `academy-*` repos and refuses execute mode before validation (OBSERVED: `academy-infra/deploy/release-ops/release_readiness.py:14-17`, `academy-infra/deploy/release-ops/release_readiness.py:148-160`, `academy-infra/deploy/release-ops/release_readiness.py:753-779`).

### 4.4 Environment and secret governance

- SSM is described as source of truth, with local `/opt/academy/env/<service>.env` caches consumed by Compose `env_file` (OBSERVED: `academy-infra/deploy/env/README.md:3-15`).
- Provenance document records names only; no row is SET and no SSM value is verified (OBSERVED: `academy-infra/deploy/env/provenance.md:3-5`, `academy-infra/deploy/env/provenance.md:133-135`).
- `CHECK.md` states runtime Fly config has no `[env]` block and that Fly secrets cannot be proven from `fly.toml` alone; Fly secret listing was not run (OBSERVED: `academy-infra/deploy/env/CHECK.md:6-23`, `academy-infra/deploy/env/CHECK.md:97-104`).
- Cross-service internal names for tutor/API/LiteLLM/Ollama are documented as Compose service names/ports rather than external values (OBSERVED: `academy-infra/deploy/env/README.md:48-55`).
- Provenance rows are PENDING/REFUSED/BLOCKED; refused examples include payment, founder-alert, tutor LiteLLM key and trophy names; blocked examples include Redis, Langfuse and Bedrock/LiteLLM key names (OBSERVED: `academy-infra/deploy/env/provenance.md:100-119`).
- Secrets rotation policy is REPORTED governance: Founder/infra-owner ownership, quarterly and on-incident rotation, no committed/CI-log/customer-facing secrets, leakage grep and old-credential invalidation (REPORTED: `academy-infra/runbooks/secrets-rotation-policy.md:3-5`, `academy-infra/runbooks/secrets-rotation-policy.md:11-23`, `academy-infra/runbooks/secrets-rotation-policy.md:45-70`).

## 5. Interfaces with other components and external services

- **ECR:** LiteLLM publish workflow logs in and pushes an image; no deploy step or other app publish workflows were observed in this repo (OBSERVED: `academy-infra/.github/workflows/publish-litellm.yml:8-20`).
- **Compose:** API/frontend/tutor/LiteLLM services are defined; website is absent and Ollama is commented out (OBSERVED: `academy-infra/docker/compose.aws.yml:2-45`).
- **Fly:** LiteLLM and Metabase Fly configs exist; no live app state was verified (OBSERVED: `academy-infra/deploy/litellm/fly.toml:1-13`, `academy-infra/deploy/metabase/fly.toml:1-25`).
- **AWS SSM:** env name matrices and provenance exist; no value was SET or verified in this audit (OBSERVED: `academy-infra/deploy/env/ssm-parameters.txt:1-82`, `academy-infra/deploy/env/provenance.md:3-5,133-135`).
- **RDS/Aurora:** source-only migration executor and manifest exist; no database or migration ledger was contacted (OBSERVED: `academy-infra/deploy/aurora/single_migration_executor.py:30-34`, `academy-infra/runbooks/aurora-single-migration-20261118170637.md:50-70`).
- **Cognito/SES/private S3:** QA bootstrap spec defines validation intent; no provider call was made (OBSERVED: `academy-infra/deploy/launch/qa_bootstrap_spec.json:20-33`, `academy-infra/deploy/launch/qa_bootstrap_spec.json:47-100`).
- **LiteLLM/Bedrock Mantle:** config defines two model entries and named key refs; current tutor source in `academy-tutor` uses direct Mantle HTTP, and cross-repo live routing is UNKNOWN (OBSERVED: `academy-infra/deploy/litellm/config.yaml:1-15`).
- **Metabase:** Docker/Fly/env artifacts exist; live RDS connection and credential provenance are UNKNOWN (OBSERVED: `academy-infra/deploy/metabase/Dockerfile:1`, `academy-infra/deploy/metabase/fly.toml:1-25`, `academy-infra/deploy/metabase/.env.example:10-18`).
- **Razorpay:** only external exception named in AWS-only negative proof; no direct integration code exists in this repo (OBSERVED: `academy-infra/release-ops/aws-only-negative-proof.json:6-9`).

## 6. Identity, authorization, tenant/data boundaries and safeguards

- Release authority is immutable commit identifiers; mutable branch names are explicitly not authoritative (OBSERVED: `academy-infra/release-ops/mvp-release-manifest.json:9-11`, `academy-infra/release-ops/academy-infra-attestation.json:5-9`).
- Restricted QA allows named learner actors only, requires HTTPS, and forbids service-role/direct-DB/production paths (OBSERVED: `academy-infra/release-ops/restricted-qa-contract.json:6-23`).
- QA spec states JWT role claims are not trusted and role authority is database-backed (OBSERVED: `academy-infra/deploy/launch/qa_bootstrap_spec.json:20-33`).
- QA invariants require read-only mode, no lazy provisioning, no wildcard CORS, no service role, no production write DB and no production SSM paths (OBSERVED: `academy-infra/deploy/launch/qa_bootstrap_spec.json:120-155`, `academy-infra/deploy/env/qa-ssm-parameters.txt:1-10`).
- Private S3 QA policy pins HTTPS origins, GET/HEAD only, no credentials in browser, prefix-scoped IAM and bounded presign TTL (OBSERVED: `academy-infra/deploy/launch/qa_bootstrap_spec.json:68-100`).
- Aurora executor forbids privileged DB roles, literal DSNs, secret CLI inputs, traversal and wildcards; required TLS modes exclude disable/allow/prefer (OBSERVED: `academy-infra/deploy/aurora/single_migration_executor.py:185-186`, `academy-infra/deploy/aurora/single_migration_executor.py:190-200`, `academy-infra/deploy/aurora/single_migration_executor.py:292-298`, `academy-infra/deploy/aurora/single_migration_executor.py:692-721`).
- Metabase reporting is least-privilege and source-only, with base-table denial and no tenant identifiers in curated views (REPORTED: `academy-infra/deploy/metabase/README.md:28-46`).
- Health alert contract forbids secrets and sensitive alert content; probes are placeholders only (OBSERVED: `academy-infra/release-ops/health-alerting-contract.json:29-45`, `academy-infra/release-ops/health-alerting-contract.json:47-79`).
- No live access control, deployed secret completeness, tenant isolation or provider configuration was verified.

## 7. Configuration and runtime dependencies — names only

- Prod API SSM names include database, Cognito, tutor URL, allowed origins, founder webhook, pseudonym salt, trophy, JWT, Razorpay, AWS region, storage buckets, completion mode, coupon cap, profile/stall settings, logging, Redis, KMS, Langfuse and release/capacity metadata (OBSERVED: `academy-infra/deploy/env/ssm-parameters.txt:13-52`).
- Prod tutor SSM names include database, API URL, G1 public key, Bedrock region, mock retrieval, LiteLLM settings, mock gate and Ollama host (OBSERVED: `academy-infra/deploy/env/ssm-parameters.txt:55-66`).
- Frontend build-time names include API base, tutor flag, Cognito names, Google flag, Git SHA and org mock flag (OBSERVED: `academy-infra/deploy/env/ssm-parameters.txt:72-75`).
- LiteLLM names include Bedrock Mantle API key and LiteLLM master key (OBSERVED: `academy-infra/deploy/env/ssm-parameters.txt:78-80`, `academy-infra/deploy/litellm/config.yaml:5,11,15`).
- QA SSM names include Cognito issuer/client/JWKS/accepted issuers/token uses/role trust, QA allowed origins, integration-read-only mode, lazy provisioning, SES delivery/config, voice bucket/region/prefix/TTL and read-only DB settings (OBSERVED: `academy-infra/deploy/env/qa-ssm-parameters.txt:13-32`).
- Unproven/absent-source names include KMS_*, LANGFUSE_*, REDIS_URL, release/region/VM metadata, Bedrock/LiteLLM keys, tutor mock flag and org mock flag (OBSERVED: `academy-infra/deploy/env/CHECK.md:106-126`, `academy-infra/deploy/env/provenance.md:100-119`).
- Aurora forbidden env names include AWS credential env vars and several service secrets; no values were read (OBSERVED: `academy-infra/deploy/aurora/single_migration_executor.py:187-203`).
- k6 benchmark names include `BASE_URL`, `AUTH_TOKEN`, `MODULE_ID`, `LESSON_ID`, `TARGET_VUS` and `DURATION` (OBSERVED: `academy-infra/benchmarks/fly-capacity.js:5-13`).
- No secret values, account identifiers, private endpoints or connection strings were inspected.

## 8. Relevant tests and evidence — existence only, not results

- Offline release-readiness tests exist, including no secrets/endpoints/account IDs, manifest hash and execute refusal checks (OBSERVED: `academy-infra/tests/release-ops/test_release_readiness.py:19,199,208,267,294,303`).
- QA bootstrap tests exist, including dry-run/no-AWS-subprocess assertions and Founder gate/wildcard/secret/CORS isolation cases (OBSERVED: `academy-infra/tests/launch/test_bootstrap_qa_core.py:90,109,143,202,253,304,350`).
- Metabase RDS readiness tests exist and are offline (OBSERVED: `academy-infra/tests/metabase/test_metabase_rds_readiness.py:32-91`).
- Aurora executor tests exist and claim offline, no cloud/database/network behavior; cases cover secret gating, TLS sentinel, legacy fail-closed, no secrets in argv, executionEnabled rejection, Node hardening and subprocess allowlist (OBSERVED: `academy-infra/tests/aurora/test_single_migration_executor.py:4-8`, `academy-infra/tests/aurora/test_single_migration_executor.py:36,582,610,740,964,991,1320,1336,1655,1692,2083`).
- Aurora fixture provenance explicitly says the fixture is test-only, non-authoritative and never runtime contract (OBSERVED: `academy-infra/tests/aurora/fixtures/platform-contract-cee13b95f4368f642e8d6e338e601e1c2445a0de/PROVENANCE.md:6-8`).
- `tests/e2e/.gitkeep` and `tests/contract/.gitkeep` exist, but no implemented E2E or contract harness was observed in this repo (OBSERVED: `academy-infra/tests/e2e/.gitkeep`, `academy-infra/tests/contract/.gitkeep`).
- Release policy and runbooks are documents, not executed gates (REPORTED: `academy-infra/runbooks/production-release-policy.md:3,12,14-18`).
- No tests, scripts, validators, builds or deployments were executed during this audit.

## 9. Contradictions, incomplete areas and unknowns

1. **README stale:** README claims Cloudflare/Supabase deploy, RAGAS CI gate, E2E harness and contract tests; current repo has AWS-only source-only release material, one LiteLLM publish workflow, no Cloudflare config and marker-only RAGAS/E2E/contract directories (REPORTED: `academy-infra/README.md:2`; OBSERVED: `academy-infra/.github/workflows/publish-litellm.yml:2-20`, `academy-infra/ragas-ci/.gitkeep`, `academy-infra/tests/e2e/.gitkeep`, `academy-infra/tests/contract/.gitkeep`).
2. **Gate target vs preflight:** negative proof declares expected PASS, while release runbook expects current preflight BLOCK while active blocked-vendor findings exist (OBSERVED: `academy-infra/release-ops/aws-only-negative-proof.json:274`, `academy-infra/runbooks/academy-release-operations.md:25`).
3. **Source-only vs execution paths:** most contracts are execution-disabled, but founder-gated QA/Aurora code contains real AWS CLI/execution paths; those paths remain separately authorised and untested here (OBSERVED: `academy-infra/deploy/env/CHECK.md:106-126`, `academy-infra/deploy/aurora/single_migration_executor.py:30-34`, `academy-infra/runbooks/qa-launch-core-bootstrap.md:4,56`, `academy-infra/deploy/launch/bootstrap_qa_core.py:828-934`).
4. **Legacy vendor reports:** secrets rotation and Railway continuity docs mention Supabase/Cloudflare/service-role/token stores, while current AWS-only negative proof requires zero active Supabase/Resend traces (REPORTED: `academy-infra/runbooks/secrets-rotation-policy.md:11-20`, `academy-infra/runbooks/railway-temporary-continuity-deployment.md:3-7`; OBSERVED: `academy-infra/release-ops/aws-only-negative-proof.json:4-9`).
5. **History vs current target:** production baseline reports Fly/Supabase historical runtime state, while current release material targets AWS RDS/Aurora/Cognito/SES/private S3 and declares Supabase historic-only (REPORTED: `academy-infra/runbooks/production-baseline-register.md:9-15,45-53`; OBSERVED: `academy-infra/deploy/metabase/README.md:3-6`, `academy-infra/deploy/env/CHECK.md:130-143`).
6. **Deploy authority gap:** Compose and Dockerfiles describe runtime services, but only LiteLLM image publish exists; no deploy workflow for API/frontend/tutor/embeddings was observed (OBSERVED: `academy-infra/docker/compose.aws.yml:3-32`, `academy-infra/.github/workflows/publish-litellm.yml:2-20`).
7. **Manifest pin drift:** manifest pins an older `academy-infra` commit; current HEAD is later and some pinned artifacts changed (OBSERVED: `academy-infra/release-ops/mvp-release-manifest.json:40`, `academy-infra/release-ops/academy-infra-attestation.json:4-10`).
8. **LiteLLM build-context mismatch:** `docker/litellm/Dockerfile` copies local `config.yaml`, but no file was observed there; workflow builds `deploy/litellm`, where config exists (OBSERVED: `academy-infra/docker/litellm/Dockerfile:1-3`, `academy-infra/.github/workflows/publish-litellm.yml:17-20`, `academy-infra/deploy/litellm/config.yaml:1-15`).
9. **Ollama inactive:** embeddings service is commented out; upstream image/tag and runtime activation are UNKNOWN (OBSERVED: `academy-infra/docker/compose.aws.yml:34-42`).
10. **Env provenance gaps:** no SSM values were SET/verified; Redis, Langfuse, KMS, Bedrock/LiteLLM keys, VM/capacity metadata and frontend build args have unresolved provenance (OBSERVED: `academy-infra/deploy/env/provenance.md:3-5,100-119,133-135`, `academy-infra/deploy/env/CHECK.md:106-126`).
11. **Observability/QA gaps:** health probes are placeholders, runtime acceptance cases are pending, no scrape/alert evidence exists, and restricted QA cases are pending authorisation (OBSERVED: `academy-infra/release-ops/health-alerting-contract.json:32,41,79`, `academy-infra/release-ops/runtime-acceptance-matrix.json:4-8`, `academy-infra/release-ops/restricted-qa-contract.json:85`).
12. **UNKNOWN:** live deployment target, account/ECR values, deployed SHAs, Fly secret completeness, SSM values, applied migration ledger, service health, Metabase RDS connection, LiteLLM gateway health, actual RAGAS gate, E2E/contract harness, capacity benchmark acceptance and approval/exception status.

## 10. Questions for later verification and related reports

Questions requiring separately authorised live/config verification:
- What is actually deployed, where, and at which commit/image for API, frontend, tutor, LiteLLM and Metabase?
- Are Fly secrets exactly the subset of the SSM name matrix, and which values are actually set?
- Which vendor set is active in production: AWS-only, Supabase-assisted, Fly/Railway continuity or mixed?
- Was any Aurora/RDS migration applied, and does the ledger match the platform manifest?
- Where is the real LiteLLM gateway deployed, if any, and does tutor traffic use it or direct Mantle?
- Is Ollama active anywhere, and which embedding provider is production-authoritative?
- Do RAGAS, E2E and contract test gates exist outside this repository, and have they passed?
- Which release policy/exception is approved, by whom, and with what expiry?

Related audit reports:
- [[academy-repository-audit-summary-v1.0|_AUDIT/00_SUMMARY.md]]
- [[academy-repository-audit-platform-v1.0|_AUDIT/01_platform.md]]
- [[academy-repository-audit-api-v1.0|_AUDIT/02_api.md]]
- [[academy-repository-audit-tutor-v1.0|_AUDIT/03_tutor.md]]
- [[academy-repository-audit-frontend-v1.0|_AUDIT/04_frontend.md]]

## Vault intake changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Recorded Founder-supplied audit as draft evidence; added vault metadata and cross-report links. Source findings were not independently verified. |
