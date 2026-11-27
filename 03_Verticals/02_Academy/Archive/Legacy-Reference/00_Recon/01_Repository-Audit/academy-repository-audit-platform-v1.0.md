---
title: "Academy Repository Audit — Platform"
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
  - "[[academy-repository-audit-api-v1.0]]"
  - "[[academy-repository-audit-tutor-v1.0]]"
  - "[[academy-repository-audit-frontend-v1.0]]"
  - "[[academy-repository-audit-infra-v1.0]]"
  - "[[academy-authorization-architecture-v1.0-superseded-2026-11-23]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/00_Recon/01_Repository-Audit/academy-repository-audit-platform-v1.0.md"
tags: [academy, audit, repository-inventory, as-is]
---

> **Evidence boundary.** Founder-supplied OpenCode audit; repository and live-system findings have not been independently verified in this vault session. This is a source snapshot, not approval, proof of deployment or a system design. The source records an audit date of 2026-11-25, later than the vault intake date of 2026-11-23; preserve the source date pending clarification. Code paths refer to external Academy repositories, not files in this vault.

# 01 — academy-platform Audit

**Audit date:** 2026-11-25<br>
**Repository:** `academy-platform/`<br>
**Audit order:** 1 of 5 component reports.

## 1. Purpose and scope

`academy-platform` is the schema, migration, contract and content-ingestion foundation for the Academy. The repository README describes it as the "Foundation for MindFleet Academy: Data Model, Migrations, RLS, `@academy/contracts`, and Vector Store" (OBSERVED: `academy-platform/README.md:1-2`). It does not contain a deployed runtime application; its material is SQL, migration metadata, TypeScript pipeline code, OpenAPI contracts, tests and documentation.

This audit inventories the local evidence only. A migration file, contract, workflow or test does not establish that it has been applied, executed, enabled or passed in any environment.

## 2. Repository snapshot and audit limitations

**OBSERVED — Git metadata at audit time:**
- Branch: `main`
- Working tree: clean (`git status --porcelain` returned no entries)
- Latest commit: `739294e7fbe5dfb6a6977ee3c527ce57920c7472`
- Commit date: 2026-11-22T01:13:17+05:30

**OBSERVED — limitations:**
- No database, AWS service, production endpoint or external system was contacted.
- No migration, script, build or test was run.
- No `.env` contents, secret values, credentials, private keys, connection strings, account identifiers, private addresses or learner data were inspected.
- Configuration variable **names** are reported where useful; values are not.
- Finding labels: OBSERVED = local source/config/Git evidence; REPORTED = document claim not independently verified; UNKNOWN = not established from inspected evidence.

## 3. Technology, structure and major responsibilities

**OBSERVED — package and build tooling:**
- Package name is `@academy/contracts`; scripts include contract build, check, tests and DB validation (OBSERVED: `academy-platform/package.json:2`, `academy-platform/package.json:8-12`).
- Dependencies include `pg`, `dotenv`, `tsx` and `yaml`; development dependencies include Redocly, `openapi-typescript` and TypeScript (OBSERVED: `academy-platform/package.json:25-38`).
- TypeScript is strict with Node16 module resolution and includes `pipeline/**/*` and `tests/**/*` (OBSERVED: `academy-platform/tsconfig.json:3-12`).

**OBSERVED — major repository areas:**
- AWS/Aurora migration, bootstrap and rollback trees: `aws-rds-execution-contract.json`, `aws-rds-migrations/`, `aws-rds-bootstrap/`, `aws-rds-rollbacks/`.
- Legacy Supabase migrations and rollbacks remain in the repository but are marked not adopted for AWS execution (OBSERVED: `academy-platform/aws-rds-execution-contract.json:7-9`, `academy-platform/docs/AWS_AURORA.md:22-29`).
- Content ingestion pipeline: `pipeline/parser.ts`, `pipeline/upsert.ts`, `ingest/swap.sh`, `ingest/leakage-grep.sh` and ingest manifests.
- Contract definitions: `contracts/openapi.yaml`, `contracts/package.json`, `contracts/check-conformance.sh`.
- Validation workflows: `.github/workflows/ci.yml`, `.github/workflows/aws-rds-postgres-validation.yml`, `.github/workflows/platform-deploy.yml`, `.github/workflows/leakage-grep.yml`.

## 4. Implemented capabilities by business function

### 4.1 Migration sets and manifests

**AWS/Aurora chain — OBSERVED:**
- The AWS source-of-truth roots are `aws-rds-bootstrap/`, `aws-rds-migrations/` and `aws-rds-rollbacks/`; the docs list 11 forward entries from `20261118000001` through `20261122000001` (OBSERVED: `academy-platform/docs/AWS_AURORA.md:13-19`).
- The forward manifest is `platform-owned-aws-rds-migrations`; legacy Supabase migrations are marked `not-adopted` (OBSERVED: `academy-platform/aws-rds-migrations/manifest.json:2-5`).
- The forward manifest contains 11 ordered artifacts with paths and SHA-256 digests (OBSERVED: `academy-platform/aws-rds-migrations/manifest.json:7-72`).
- The rollback manifest mirrors the forward chain with `.down.sql` counterparts (OBSERVED: `academy-platform/aws-rds-rollbacks/manifest.json:2-5`, `academy-platform/aws-rds-rollbacks/manifest.json:7-72`).
- Bootstrap is separate from the forward chain and describes privileged cluster-level role provisioning for `anon`, `authenticated` and `service_role` (OBSERVED: `academy-platform/aws-rds-bootstrap/manifest.json:2-14`). Bootstrap SQL requires elevated privilege, creates roles as `NOLOGIN`, and performs no table/function grants (OBSERVED: `academy-platform/aws-rds-bootstrap/20261118000000_roles.sql:1-42`).

**AWS execution contract — OBSERVED:**
- Status is `source-only-reviewed`, `executionEnabled: false`, target is `aws-rds`, source of truth is the platform-owned AWS migration set, and legacy Supabase migrations are not adopted (OBSERVED: `academy-platform/aws-rds-execution-contract.json:2-10`).
- Artifact policy requires digests from manifests, no duplicate digests or SQL bodies and resolvable artifact references (OBSERVED: `academy-platform/aws-rds-execution-contract.json:28-36`).
- Target policy is PostgreSQL 17 with TLS required; the runner connection role must not own schema objects (OBSERVED: `academy-platform/aws-rds-execution-contract.json:64-83`).
- Ledger policy forbids implicit ledger provisioning, requires fail-closed behavior and preserves ledger history on rollback (OBSERVED: `academy-platform/aws-rds-execution-contract.json:85-136`).
- Least-privilege rules forbid role provisioning in migrations, `GRANT ALL`, grants to `PUBLIC`, and require bootstrap separation; a scoped exception exists for the Metabase reporting role (OBSERVED: `academy-platform/aws-rds-execution-contract.json:137-152`, `academy-platform/aws-rds-execution-contract.json:652-660`).
- Lock and transaction policies define bounded advisory locking, one runner-owned transaction per artifact, verify-before-commit and same-transaction ledger insert (OBSERVED: `academy-platform/aws-rds-execution-contract.json:153-198`).
- Universal forbidden constructs include secret material, legacy Supabase execution paths, artifact advisory locks, session authorization, external program/network access and TLS downgrade (OBSERVED: `academy-platform/aws-rds-execution-contract.json:1082-1143`).

**Migration runner and workflows — OBSERVED:**
- `pipeline/migrate.ts` requires explicit `--version` and `--name`, supports optional `--apply`, and requires `contract.executionEnabled === true` before applying (OBSERVED: `academy-platform/pipeline/migrate.ts:23-38`, `academy-platform/pipeline/migrate.ts:209`).
- Runner checks manifest SHA-256, role, ledger, advisory lock, predecessor checksum, one-entry-per-invocation and same-transaction ledger insert (OBSERVED: `academy-platform/pipeline/migrate.ts:67-68`, `academy-platform/pipeline/migrate.ts:111-168`, `academy-platform/pipeline/migrate.ts:170-188`, `academy-platform/pipeline/migrate.ts:215-320`).
- CI lints OpenAPI, type-checks, builds contracts and runs `npm test` (OBSERVED: `academy-platform/.github/workflows/ci.yml:26-36`).
- AWS validation uses disposable PostgreSQL 17 with pgvector, runs static suites, applies bootstrap and forward migrations `0001`–`0007`, seeds an FDE fixture, performs assertions and exercises rollbacks (OBSERVED: `academy-platform/.github/workflows/aws-rds-postgres-validation.yml:3-26`, `academy-platform/.github/workflows/aws-rds-postgres-validation.yml:39-51`, `academy-platform/.github/workflows/aws-rds-postgres-validation.yml:66-75`, `academy-platform/.github/workflows/aws-rds-postgres-validation.yml:92-130`, `academy-platform/.github/workflows/aws-rds-postgres-validation.yml:205-249`).
- Platform deploy workflow is manual, requires `confirm=DEPLOY` and explicit version/name, checks CI, enforces source-only gates and runs preflight without `--apply` (OBSERVED: `academy-platform/.github/workflows/platform-deploy.yml:1`, `academy-platform/.github/workflows/platform-deploy.yml:3-20`, `academy-platform/.github/workflows/platform-deploy.yml:38-50`, `academy-platform/.github/workflows/platform-deploy.yml:64-92`).

**Legacy Supabase chain — OBSERVED/REPORTED:**
- A legacy Supabase migration tree and rollback tree remain present (filesystem inventory; no line-based evidence).
- November audits reported 105 and 104 migration files respectively (REPORTED: `academy-platform/docs/audits/2026-11-06/DEEP-AUDIT-2026-11-06.md:20`, `academy-platform/docs/audits/2026-11-06/FULL-STACK-AUDIT-2026-11-06.md:14`).
- Legacy examples include identity/enrollment, onboarding and coupon migrations (OBSERVED: `academy-platform/supabase/migrations/0001_postgres_identities.sql:5,12`, `academy-platform/supabase/migrations/0002_enrollments_consents.sql:2,12`, `academy-platform/supabase/migrations/0009_onboarding.sql:2,11,21`, `academy-platform/supabase/migrations/0053_coupons.sql:34`).
- Legacy Supabase paths are forbidden as AWS execution paths by contract tests and AWS documentation (OBSERVED: `academy-platform/scripts/aws-rds-execution-contract.test.mjs:519`, `academy-platform/docs/AWS_RDS_EXECUTION_CONTRACT.md:26-29`).

### 4.2 Entities, relationships and constraints by domain

**Tenant, identity, profile and consent — OBSERVED:**
- `tenants`, `users`, `identity_links` and `enrollments` use tenant foreign keys, role checks, identity uniqueness and enrollment status/program constraints (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:3-36`).
- `dpdpa_consents`, `consent_events` and profile onboarding fields exist, with grant-source checks (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:38-46`, `academy-platform/aws-rds-migrations/20261118000002_governance_schema.sql:13-40`, `academy-platform/aws-rds-migrations/20261118000005_api_schema_compat.sql:1-18`).
- `profiles` and `signals` tables support learner profile and signal storage (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:331-347`).

**Curriculum, catalogue, access and reporting — OBSERVED:**
- `modules`, `lessons` and `skill_tags` carry module foreign keys and program/status checks (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:48-72`).
- `module_access_policies` and `entitlements` model module/program access and grant provenance (OBSERVED: `academy-platform/aws-rds-migrations/20261118000002_governance_schema.sql:42-91`).
- `programmes`, `programme_interest`, `lesson_voiceovers` and reporting views exist in governance and reporting migrations (OBSERVED: `academy-platform/aws-rds-migrations/20261118000002_governance_schema.sql:190-253`, `academy-platform/aws-rds-migrations/20261118000002_governance_schema.sql:318-331`, `academy-platform/aws-rds-migrations/20261121000002_metabase_reporting_read_only.sql:26-45`).
- `chunks` is tenant-scoped with a 768-dimensional vector and vector/keyword indexes; chapter/section/source provenance was added later (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:132-145`, `academy-platform/aws-rds-migrations/20261122000001_chunks_provenance.sql:4-10`).

**Learning, assessment, activity and certification — OBSERVED:**
- `assessment_items` includes a constraint preventing embedded answer keys (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:72-94`).
- `progress`, `certificates`, `sessions`, `rubrics`, `capstone_submissions`, `assessor_certifications`, `assessor_assignments` and `viva_records` model learning state and certification workflows (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:96-130`, `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:240-315`).
- `assessment_attempts`, assessment keys/draws and `activity_submissions` add attempt and integrity evidence (OBSERVED: `academy-platform/aws-rds-migrations/20261118000002_governance_schema.sql:1-11`, `academy-platform/aws-rds-migrations/20261118000003_integrity_schema.sql:1-41`).
- FDE hardening adds deterministic `activity_id`, sealed submission checks and practice-completion logic (OBSERVED: `academy-platform/aws-rds-migrations/20261118000006_fde_hardening.sql:39-120`, `academy-platform/aws-rds-migrations/20261118000006_fde_hardening.sql:152-184`, `academy-platform/aws-rds-migrations/20261118000007_practice_completion.sql:24-34`).

**Payments, coupons and bundles — OBSERVED:**
- `coupons` and `payments` are tenant/user scoped with provider reference and amount checks (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:349-402`).
- The AWS bundle model uses coupon reservation, settlement and release functions with fixed SKU/price and provider idempotency semantics (OBSERVED: `academy-platform/aws-rds-migrations/20261121000001_bundle_coupon_reservation.sql:1-27`, `academy-platform/aws-rds-migrations/20261121000001_bundle_coupon_reservation.sql:30-76`, `academy-platform/aws-rds-migrations/20261121000001_bundle_coupon_reservation.sql:100-214`, `academy-platform/aws-rds-migrations/20261121000001_bundle_coupon_reservation.sql:225-252`).
- The legacy bundle-seat model is structurally different and includes a seats table and seat limit (OBSERVED: `academy-platform/supabase/migrations/20261114000002_b5_bundle_seats.sql:16-31`, `academy-platform/supabase/migrations/20261114000002_b5_bundle_seats.sql:56,74`).

**Support, audit, admin and organizations — OBSERVED:**
- `audit_log` enforces immutability; `system_errors`, `escalation_queue`, `escalation_messages`, `command_read_log`, gamification and admin capacity tables support operations (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:147-238`, `academy-platform/aws-rds-migrations/20261118000002_governance_schema.sql:117-129`, `academy-platform/aws-rds-migrations/20261118000002_governance_schema.sql:258-316`).
- `organisations`, `org_members` and `org_roster_batches` model tenant organizations (OBSERVED: `academy-platform/aws-rds-migrations/20261118000002_governance_schema.sql:131-188`).
- Founder super-admin authority is represented as an immutable singleton binding with a `SECURITY DEFINER` helper (OBSERVED: `academy-platform/aws-rds-migrations/20261121000003_founder_super_admin_authority.sql:1-21`, `academy-platform/aws-rds-migrations/20261121000003_founder_super_admin_authority.sql:23-99`).

### 4.3 Approved-content ingestion and retrieval data

- Chunking constants are fixed at 512 target tokens, 15% overlap, 768 hard maximum and 1.3 tokens/word (OBSERVED: `academy-platform/pipeline/parser.ts:5-17`).
- Corpus gate admits only `agent_scope === 'tutor'` (OBSERVED: `academy-platform/pipeline/parser.ts:14-17`).
- `ChunkInfo` carries chapter, section, source, tenant and scope provenance (OBSERVED: `academy-platform/pipeline/parser.ts:29-38`).
- Frontmatter parsing, scaffolding exclusion, sectionization, token-window chunking and chunk construction are implemented (OBSERVED: `academy-platform/pipeline/parser.ts:53-88`, `academy-platform/pipeline/parser.ts:90-148`, `academy-platform/pipeline/parser.ts:150-223`).
- Path guard permits only the Academy vault vertical path, and parse manifests record indexed, excluded, rejected and anomalous files (OBSERVED: `academy-platform/pipeline/parser.ts:245-260`, `academy-platform/pipeline/parser.ts:262-334`).
- Upsert supports Ollama/Nomic settings, allow-listed `tutor` scope, batch size 64 and retry limit 3 (OBSERVED: `academy-platform/pipeline/upsert.ts:10-17`).
- Ingest manifest type records build timestamp, vault commit, file outcomes, total chunks and staging table (OBSERVED: `academy-platform/pipeline/upsert.ts:19-31`, `academy-platform/pipeline/upsert.ts:452-468`).
- Embeddings are generated in batches with retries and written as JSON to `chunks.embedding` (OBSERVED: `academy-platform/pipeline/upsert.ts:81-144`, `academy-platform/pipeline/upsert.ts:260-265`, `academy-platform/pipeline/upsert.ts:327-342`).
- Shadow-table path clones `public.chunks`, verifies row count and is atomically renamed by `swap.sh`; live path upserts and prunes stale chunk indexes (OBSERVED: `academy-platform/pipeline/upsert.ts:158-241`, `academy-platform/pipeline/upsert.ts:295-356`, `academy-platform/pipeline/upsert.ts:407-450`, `academy-platform/ingest/swap.sh:1-31`, `academy-platform/ingest/swap.sh:43-64`).
- `swap.sh` is manually gated by `FOUNDER_APPROVED=yes`, runs leakage grep, requires manifest review, verifies counts and retains rollback material (OBSERVED: `academy-platform/ingest/swap.sh:12-20`, `academy-platform/ingest/swap.sh:30-35`, `academy-platform/ingest/swap.sh:43-64`).
- Leakage grep hard-stops on answer-key, marking-standard/rubric, trainer/facilitator-note and `internal-exclude` patterns (OBSERVED: `academy-platform/ingest/leakage-grep.sh:23-29`, `academy-platform/ingest/leakage-grep.sh:41-45`).
- Historical audit reported 47 files producing 1253 chunks and no key material in a 12-file sample (REPORTED: `academy-platform/FULL-STACK-AUDIT-2026-08-12.md:21-27`).

### 4.4 Contracts

- OpenAPI 3.0.3 contract is titled `Academy Platform Core API Contracts` and defines Bearer auth (OBSERVED: `academy-platform/contracts/openapi.yaml:1-13`).
- Current paths are `/tutor/relay`, `/assessment/evaluate` and `/escalations`, with tenant id in the request body (OBSERVED: `academy-platform/contracts/openapi.yaml:14-55`, `academy-platform/contracts/openapi.yaml:56-104`).
- Contract build generates type output and a spec checksum; `check` runs `check-conformance.sh` (OBSERVED: `academy-platform/contracts/package.json:5-10`).
- `check-conformance.sh` performs manual conformance checks but was not observed wired into CI (OBSERVED: `academy-platform/contracts/check-conformance.sh:1-31`, `academy-platform/.github/workflows/ci.yml:26-36`).

## 5. Interfaces with other components and external services

- The platform contract describes tutor relay, assessment evaluation and escalation endpoints (OBSERVED: `academy-platform/contracts/openapi.yaml:14-104`); actual API route implementations are in `academy-api` and are outside this report’s main scope.
- API request identity is expected to supply Cognito-derived claims; this is documented but not implemented in this repository (REPORTED: `academy-platform/docs/AWS_AURORA_AUTH_RLS_PARITY.md:71-79`).
- The chunks schema and provenance fields are consumed by the tutor retrieval path in `academy-tutor`; the database-side vector column is defined here (OBSERVED: `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:132-145`, `academy-platform/aws-rds-migrations/20261122000001_chunks_provenance.sql:4-10`).
- Ingestion reads an Obsidian vault path and writes chunk/provenance material; the vault contents themselves were not inspected (OBSERVED: `academy-platform/pipeline/parser.ts:245-260`).
- Metabase reporting is represented by a curated read-only role/views migration (OBSERVED: `academy-platform/aws-rds-migrations/20261121000002_metabase_reporting_read_only.sql:1-45`).
- Runtime deployment, AWS account state and live database schema are UNKNOWN; no external systems were contacted.

## 6. Identity, authorization, tenant/data boundaries and safeguards

- AWS auth helpers read only the `request.jwt.claims` GUC, fail closed to empty claims and use `SECURITY DEFINER` with a safe `search_path` (OBSERVED: `academy-platform/aws-rds-migrations/20261118000004_auth_compat.sql:1-20`, `academy-platform/aws-rds-migrations/20261118000004_auth_compat.sql:22-136`).
- AWS bootstrap roles `anon`, `authenticated` and `service_role` are `NOLOGIN` and receive no grants in bootstrap SQL (OBSERVED: `academy-platform/aws-rds-bootstrap/20261118000000_roles.sql:23-42`).
- Legacy Supabase migrations contain extensive RLS enablement and policies (OBSERVED: `academy-platform/supabase/migrations/0011_rls_policies.sql:2-23`, `academy-platform/supabase/migrations/0011_rls_policies.sql:28-283`).
- The current AWS migration chain contains no `ENABLE ROW LEVEL SECURITY` or `CREATE POLICY` statements; a parity test explicitly asserts that AWS migrations do not create policies or RLS toggles (OBSERVED: `academy-platform/scripts/aws-rds-auth-rls-parity.test.mjs:77`).
- Contract safety profiles repeatedly forbid policy/RLS constructs in AWS artifacts (OBSERVED: `academy-platform/aws-rds-execution-contract.json:251-252`, `academy-platform/aws-rds-execution-contract.json:295-296`, `academy-platform/aws-rds-execution-contract.json:960-962`).
- `public.offers` is reported as an unresolved schema gap by prior audits, but no AWS table creation for it was observed here (REPORTED/UNKNOWN: `academy-platform/docs/audits/2026-11-06/DEEP-AUDIT-2026-11-06.md:17-27`).
- No conclusion is made about live tenant isolation, live grants or production RLS enforcement.

## 7. Configuration and runtime dependencies — names only

- Migration runner uses `DATABASE_URL` and supports `DATABASE_SSL_DISABLED=true` as a TLS-verification bypass (names only) (OBSERVED: `academy-platform/pipeline/migrate.ts:111-115`).
- Ingestion uses `OLLAMA_HOST`, `NOMIC_API_KEY`, `NOMIC_API_URL` and a TLS-disable option (names only) (OBSERVED: `academy-platform/pipeline/upsert.ts:10-17`, `academy-platform/pipeline/upsert.ts:298-300`).
- Deploy workflow maps an AWS secret reference into `DATABASE_URL` (name/reference only, no value) (OBSERVED: `academy-platform/.github/workflows/platform-deploy.yml:34-35`).
- Ingest swap requires `FOUNDER_APPROVED=yes` as an approval gate (OBSERVED: `academy-platform/ingest/swap.sh:12-20`).
- No secret values, connection strings, endpoints or account identifiers were inspected or recorded.

## 8. Relevant tests and evidence — existence only, not results

- `npm test` runs eight `scripts/*.test.mjs` suites plus `tests/rls.test.ts`; it does not include `pipeline/parser.test.ts` or `scripts/fde_practice_completion_contract.test.mjs` (OBSERVED: `academy-platform/package.json:12`).
- Static RLS test exists and is included in `npm test` (OBSERVED: `academy-platform/tests/rls.test.ts:17-58`, `academy-platform/package.json:12`).
- Parser tests cover scope gate, headings/path anomalies, overlap/target sizes, C5 metadata and `_system` exclusion (OBSERVED: `academy-platform/pipeline/parser.test.ts:101`, `academy-platform/pipeline/parser.test.ts:121`, `academy-platform/pipeline/parser.test.ts:152`, `academy-platform/pipeline/parser.test.ts:183`, `academy-platform/pipeline/parser.test.ts:284`).
- FDE contract tests cover deterministic seed, text/frontmatter and submission shape (OBSERVED: `academy-platform/scripts/fde_activity_evidence_contract.test.mjs:23,40,47,52`).
- AWS execution contract tests assert ordered 11-entry chain, exact rollback pairs, bootstrap separation and rejection of legacy Supabase paths (OBSERVED: `academy-platform/scripts/aws-rds-execution-contract.test.mjs:170,209,313,519,570,733`).
- Leakage workflow scans CI corpus and parser/upsert sources (OBSERVED: `academy-platform/.github/workflows/leakage-grep.yml:23-29`).
- No tests were run during this audit.

## 9. Contradictions, incomplete areas and unknowns

1. **RLS parity contradiction:** parity docs say Aurora must preserve RLS/claim behavior, but AWS migrations contain no policies and contract profiles forbid them (OBSERVED: `academy-platform/docs/AWS_AURORA_AUTH_RLS_PARITY.md:1-10`, `academy-platform/scripts/aws-rds-auth-rls-parity.test.mjs:77`, `academy-platform/aws-rds-execution-contract.json:251-252`).
2. **Role-provisioning exception:** docs/tests generally forbid role provisioning in migrations, while the Metabase migration creates a reporting role under a specific contract allowance (OBSERVED: `academy-platform/docs/AWS_RDS_EXECUTION_CONTRACT.md:44-46`, `academy-platform/aws-rds-execution-contract.json:146`, `academy-platform/aws-rds-migrations/20261121000002_metabase_reporting_read_only.sql:22`).
3. **Execution-state gap:** contract is source-only and deploy workflow runs preflight only, but the runner has an `--apply` path gated by the flag (OBSERVED: `academy-platform/aws-rds-execution-contract.json:6`, `academy-platform/pipeline/migrate.ts:23-38`, `academy-platform/pipeline/migrate.ts:209`, `academy-platform/.github/workflows/platform-deploy.yml:79-92`). External enablement is UNKNOWN.
4. **TLS contradiction:** contract requires TLS, while DB clients support `DATABASE_SSL_DISABLED=true` bypass (OBSERVED: `academy-platform/aws-rds-execution-contract.json:64-83`, `academy-platform/pipeline/migrate.ts:112-115`, `academy-platform/pipeline/upsert.ts:298-300`).
5. **Validation coverage gap:** four later AWS artifacts are present in the manifest/contract but not applied by the PostgreSQL validation workflow (OBSERVED: `academy-platform/aws-rds-migrations/manifest.json:49-72`, `academy-platform/.github/workflows/aws-rds-postgres-validation.yml:98-130`).
6. **Test coverage gap:** `fde_practice_completion_contract.test.mjs` is run by AWS validation but not by `npm test` (OBSERVED: `academy-platform/.github/workflows/aws-rds-postgres-validation.yml:66-75`, `academy-platform/package.json:12`).
7. **Program constraints:** follow-ups describe deferred permissive constraints, while AWS core/API compatibility migrations narrow allowed program values (OBSERVED: `academy-platform/FOLLOW-UPS.md:9-30`, `academy-platform/aws-rds-migrations/20261118000001_core_schema.sql:56`, `academy-platform/aws-rds-migrations/20261118000005_api_schema_compat.sql:1-18`).
8. **UNKNOWN:** live Aurora roles, grants, policies, ledger state, applied migrations, contract conformance at runtime, `public.offers` status, and whether external infrastructure compensates for missing AWS-side RLS policies.

## 10. Questions for later verification and related reports

Questions requiring separately authorised live/database verification:
- Which AWS/Aurora migrations have actually been applied, in what order, and under which ledger?
- How is tenant isolation enforced at runtime on Aurora if AWS migrations do not create RLS policies?
- Is `public.offers` present in the live schema, and if so, how was it created?
- Are the later four AWS migrations validated by any workflow outside this repository?
- Are the two embedding providers dimension-compatible with `vector(768)` in the live ingest path?
- Does any environment set the TLS bypass variable, and under what authority?

Related audit reports:
- [[academy-repository-audit-summary-v1.0|_AUDIT/00_SUMMARY.md]]
- [[academy-repository-audit-api-v1.0|_AUDIT/02_api.md]]
- [[academy-repository-audit-tutor-v1.0|_AUDIT/03_tutor.md]]
- [[academy-repository-audit-frontend-v1.0|_AUDIT/04_frontend.md]]
- [[academy-repository-audit-infra-v1.0|_AUDIT/05_infra.md]]

## Vault intake changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Recorded Founder-supplied audit as draft evidence; added vault metadata and cross-report links. Source findings were not independently verified. |
