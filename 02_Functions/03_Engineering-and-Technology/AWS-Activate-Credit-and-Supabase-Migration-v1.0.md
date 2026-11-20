---
title: "AWS Activate Credit — Documentation and Supabase Migration Benefits Analysis"
type: adr
status: superseded-for-current-delivery
version: v1.3
last_updated: 2026-11-13
tags: [aws, activate, credit, supabase, migration, infrastructure, cost]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[Enterprise-Production-Readiness-Plan-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# AWS Activate Credit — Documentation and Supabase Migration Benefits Analysis

> **Current-state pointer — 13 Nov 2026.** This analysis retains its credit, service-option and
> historical migration rationale. It is not the current production-cutover runbook or release authority.
> The active authority is `[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]`.
>
> Platform PR #33 (including PR #34) is merged to `academy-platform/main` at
> `d15dcba2ff3bd477d099fea540ca5d2566600245`, completing a canonical schema-1 execution/safety
> contract in **source control only**. It does not prove or authorise deployment, migration/bootstrap
> execution, Local Mac execution, AWS/production/database/secrets access, or data mutation. Infra PR #7
> remains blocked until it consumes this schema-1 contract and real Platform artifacts, then completes
> independent review.
>
> **Active cutover policy superseding older execution language below.** The AWS MVP must remove every
> active Supabase/Resend runtime, package, endpoint, configuration, CI, deploy, credential and
> environment trace; Razorpay is the sole external production exception. Cognito is invite/password-reset
> only, with no dual-auth route. Certificates regenerate on demand to private S3, not by bulk Supabase
> Storage copy. No deployment or production operation is implied by this document or by the Platform
> source merge. Full production-live remains a later G1–G7, Founder-browser, named-pilot,
> observation/rollback and Founder-rollout decision.

## 1. Credit Details

| Field | Value |
|-------|-------|
| **Program** | AWS Activate - FOUNDERS |
| **Credit ID** | 10070096768 |
| **Credit type** | Promotion |
| **Status** | Active |
| **Issued amount** | $1,000.00 |
| **Amount remaining** | $1,000.00 |
| **Estimated remaining** | $999.01 |
| **Start date** | 2026-11-01 |
| **Expiration date** | 2028-12-01 |
| **AWS Account ID** | 486208158119 |

**Validity: ~25 months** (November 2026 through December 2028).

## 2. Current Usage

The credit is already being consumed by the existing AWS deployment:

| Service | Monthly Cost | Notes |
|---------|-------------|-------|
| AmazonEC2 | ~$0.23 | EC2 t4g.large (frontend + API containers) |
| AmazonVPC | ~$0.47 | VPC networking |
| AWSDataTransfer | ~$0.0003 | Data transfer (minimal) |
| AmazonS3 | ~$0.00007 | S3 storage (minimal) |
| AWSSecretsManager | ~$0.000015 | Secrets management |
| awskms | ~$0.19 | Key Management Service |
| **Total (Oct 2026)** | **~$0.89** | |

At current usage, the $1,000 credit would last **~1,100 months** (92 years). The credit is not the binding constraint — engineering time is.

## 3. Applicable Services — Platform-Relevant Subset

The credit applies to 200+ AWS services. Below are the services most relevant to the MindFleet Academy Platform, organized by what they replace or enable.

### 3.1 Database Migration (Supabase → AWS)

| AWS Service | Replaces | Role |
|-------------|----------|------|
| **Amazon RDS** (PostgreSQL) | Supabase Postgres | Managed Postgres with backups, PITR, read replicas, encryption |
| **AWS Database Migration Service** | — | One-time migration from Supabase to RDS |
| **Amazon Aurora DSQL** | — | Alternative if Postgres compatibility needed |
| **Amazon ElastiCache** (Redis) | Supabase cache | Session store, rate limiting, caching layer |
| **Amazon OpenSearch Service** | Supabase full-text search | Course/lesson search |
| **Amazon S3** | Supabase Storage | File uploads, certificate storage, audit log archival |

### 3.2 Authentication

| AWS Service | Replaces | Role |
|-------------|----------|------|
| **Amazon Cognito** | Supabase Auth | User pools, SSO/SAML, MFA, MFA — enterprise auth |
| **AWS Identity and Access Management** | — | IAM for AWS resource access |

### 3.3 API & Compute

| AWS Service | Role |
|-------------|------|
| **Amazon EC2** | Frontend, API, tutor, litellm containers (already using) |
| **AWS Lambda** | Serverless compute (future: email, cleanup jobs) |
| **Amazon API Gateway** | Optional API gateway layer |
| **AWS App Runner** | Alternative container hosting |
| **Amazon ECS** | Container orchestration (future: multi-instance) |
| **Amazon ECR** | Container registry (already using) |

### 3.4 Observability

| AWS Service | Replaces | Role |
|-------------|----------|------|
| **Amazon CloudWatch** | Supabase dashboard | Logs, metrics, alarms, dashboards |
| **AWS X-Ray** | — | Distributed tracing |
| **Amazon Managed Grafana** | — | SLO dashboards |
| **Amazon Managed Service for Prometheus** | — | Metrics collection |

### 3.5 Security & Compliance

| AWS Service | Role | Enterprise Plan Task |
|-------------|------|---------------------|
| **AWS WAF** | Web Application Firewall | 1.3.3 Security headers + WAF |
| **Amazon GuardDuty** | Threat detection | 1.6.9 Uptime monitoring |
| **AWS Security Hub** | Security posture management | 1.9.10 SOC 2 controls checklist |
| **AWS Inspector** | Container vulnerability scanning | 1.3.2 Dependency scanning |
| **AWS Certificate Manager** | TLS certificates | 1.7.3 Security headers (TLS) |
| **AWS CloudTrail** | API audit logging | 1.6.7 Auth event logging |
| **AWS Config** | Resource compliance tracking | 1.9.10 SOC 2 controls |
| **AWS Firewall Manager** | Centralized WAF rules | 1.3.3 Security headers |

### 3.6 Networking

| AWS Service | Role |
|-------------|------|
| **Amazon CloudFront** | CDN (replaces Supabase's CDN) |
| **Amazon Route 53** | DNS (already using) |
| **AWS Global Accelerator** | Global routing |
| **AWS Direct Connect** | Dedicated network connection (future) |

### 3.7 Messaging & Email

| AWS Service | Replaces | Role |
|-------------|----------|------|
| **Amazon SES** | — | Transactional email |
| **Amazon SNS** | Supabase Realtime (partial) | Pub/sub notifications |
| **Amazon SQS** | — | Job queue (dead-letter queue for reliability) |

### 3.8 AI / ML

| AWS Service | Replaces | Role |
|-------------|----------|------|
| **Amazon Bedrock** | OpenAI API | LLM inference (Claude, Llama, etc.) |
| **Amazon Bedrock Foundation Models** | — | Foundation model access |
| **Amazon SageMaker** | — | Model training, bias testing |
| **Amazon Comprehend** | — | NLP (future: content analysis) |

### 3.9 Backup & DR

| AWS Service | Role | Enterprise Plan Task |
|-------------|------|---------------------|
| **AWS Backup** | Managed backups | 1.4.4 Backup + restore test |
| **Amazon RDS** | PITR, read replicas, Multi-AZ | 1.4.4, 1.5.1 SLOs |
| **AWS Elastic Disaster Recovery** | DR orchestration | 1.4.5 RPO/RTO documentation |

### 3.10 CI/CD

| AWS Service | Role |
|-------------|------|
| **AWS CodePipeline** | CI/CD orchestration |
| **AWS CodeBuild** | Build environment |
| **AWS CodeDeploy** | Deployment automation |
| **AWS CodeArtifact** | Package registry |
| **AWS CloudFormation** | Infrastructure as Code |

## 4. Supabase Migration — Benefits Analysis

### 4.1 Why Migrate Now

| Factor | Current (Supabase Free) | After Migration (AWS) |
|--------|------------------------|----------------------|
| **Monthly cost** | $0 (free plan) | ~$13-26/mo (RDS t4g.micro/small) — covered by credit |
| **Database size limit** | 5 GB | No hard limit (scale with instance size) |
| **Storage limit** | 5 GB | S3: virtually unlimited |
| **MAU limit** | 50,000 | Cognito: 50,000 free tier, then $0.0055/MAU |
| **API requests/mo** | 50,000 | No limit |
| **Backups** | 7-day retention (free) | RDS automated backups + PITR (35-day retention) |
| **Encryption at rest** | Yes (Supabase managed) | RDS encryption at rest (enabled) |
| **Read replicas** | Paid feature | RDS read replica (included) |
| **Connection pooling** | Supabase pooler (limited) | RDS Proxy or PgBouncer (full control) |
| **Multi-AZ** | Not available | RDS Multi-AZ (enterprise DR) |
| **SSO/SAML** | Paid feature (Pro) | Cognito: built-in |
| **MFA** | Paid feature (Pro) | Cognito: built-in |
| **Audit logging** | Limited | CloudTrail + CloudWatch (full audit trail) |
| **Data residency** | Fixed region (Supabase) | Full control (choose region) |

### 4.2 What We Lose by Leaving Supabase

| Capability | Impact | Mitigation |
|------------|--------|-----------|
| **Auto-generated REST API** | Supabase generates CRUD API from schema. Our `academy-api` already wraps Supabase, so this is mostly redundant. | Already have a custom API layer (101 endpoints). Continue using it. |
| **Realtime subscriptions** | If used for live progress updates. | Replace with SNS or WebSocket on the custom API. |
| **Edge Functions** | Serverless functions at the DB edge. | Replace with AWS Lambda. |
| **Auth UI components** | Supabase provides pre-built auth UI. | Use Cognito UI library or build custom (already have custom auth pages). |
| **Migration tooling** | Supabase migration tooling. | Our migrations are raw SQL files. No change needed. |
| **Supabase Studio** | DB management UI. | Use AWS RDS console or TablePlus/DBeaver. |

### 4.3 Migration Risk

| Risk | Severity | Mitigation |
|------|----------|-----------|
| RLS policy recreation | High | Supabase auto-generates some RLS policies. Audit and recreate on RDS. |
| Connection pooling change | Medium | RDS Proxy or PgBouncer configuration needed. |
| Auth migration (if Cognito) | High | Phased approach: keep Supabase Auth initially, migrate to Cognito in Phase 3. |
| Realtime replacement | Medium | Only if realtime features are actively used. Audit first. |
| Migration downtime | Medium | Use AWS DMS for data migration; minimal downtime window. |
| Application code changes | Medium | `academy-api` already abstracts Supabase. Change connection string and test. |

### 4.4 Recommended Migration Approach

**Phase 1: Database (Weeks 1-2)**
- Set up RDS Postgres instance (same region as EC2: ap-south-1)
- Enable encryption at rest, automated backups, PITR
- Recreate RLS policies on RDS
- Use AWS DMS or `pg_dump`/`pg_restore` for data migration
- Update `academy-api` connection string
- Test all 101 endpoints against RDS

**Phase 2: Storage (Week 3)**
- Set up S3 bucket for file uploads
- Replace Supabase Storage URLs with S3 pre-signed URLs
- Migrate existing files (certificates, uploads)

**Phase 3: Auth (Weeks 4-5)** — **COMMITTED to Amazon Cognito.** Supabase Auth is decommissioned in the same cutover.
- Set up Cognito user pool
- Implement Cognito auth flow in frontend
- Migrate existing users
- Enable MFA for admin accounts
- **Verify the learner's mobile number with an Amazon SNS OTP on the onboarding screen before the account is created**

**Phase 4: Observability (Week 6)**
- Set up CloudWatch logs for API and frontend
- Configure CloudWatch alarms
- Set up CloudWatch dashboards

**Phase 5: Cache (Week 7)**
- Set up ElastiCache (Redis) for sessions and caching
- Replace Supabase cache usage

## 5. Benefits to Quintuple Technology

### 5.1 Direct Financial Benefits

| Benefit | Amount | Notes |
|---------|--------|-------|
| AWS credit | $1,000 | 25 months of coverage at current usage |
| Supabase Pro avoided | $25/mo ($300/yr) | No longer need to upgrade Supabase |
| Scale without Supabase limits | — | No 5 GB DB limit, no 50K MAU limit |
| Bedrock vs OpenAI API | Potential savings | Bedrock pricing may be lower for some models |

### 5.2 Strategic Benefits

1. **Single-cloud commitment.** All infrastructure in AWS. Aligns with the "ALL DEPLOYMENT HAPPENS ONLY IN AWS" constraint. Eliminates Supabase as a dependency.

2. **Enterprise procurement readiness.** AWS is a recognized name in Indian college and government procurement. "We run on AWS" is a credibility signal that "We run on Supabase" is not.

3. **Full infrastructure control.** RDS gives us: read replicas, Multi-AZ, PITR, encryption at rest, connection pooling, monitoring. Supabase limits what we can configure.

4. **Enterprise readiness acceleration.** Many tasks in the Enterprise Production Readiness Plan are directly covered by the credit:
   - Secrets Manager (1.2.1) ✅ already using
   - CloudWatch (1.6.1-1.6.6) ✅ covered
   - WAF (1.3.3) ✅ covered
   - GuardDuty (1.6.9) ✅ covered
   - Security Hub (1.9.10) ✅ covered
   - X-Ray (1.6.4) ✅ covered
   - Backup (1.4.4) ✅ covered
   - CloudFront (1.8.1) ✅ covered
   - Certificate Manager (1.3.3) ✅ covered
   - SES (1.9.7 email) ✅ covered
   - SNS/SQS (1.5.4 DLQ) ✅ covered
   - Bedrock (1.11.6 model fallback) ✅ covered
   - Cognito (1.1.2 SSO, 1.1.1 MFA) ✅ covered
   - Database Migration Service (Supabase → RDS) ✅ covered

5. **AI cost optimization.** Amazon Bedrock is covered by the credit. This means LLM inference costs for the tutor are offset by the credit, reducing the per-query cost while the platform is in early growth.

6. **Disaster recovery.** RDS Multi-AZ and AWS Backup enable true DR capabilities that Supabase free tier cannot provide. This is required for enterprise SLAs (99.9% uptime).

7. **Compliance alignment.** AWS services map directly to SOC 2, ISO 27001, and GDPR/DPDP requirements. Supabase's compliance posture is inherited; AWS's is certified and auditable.

### 5.3 What This Does NOT Solve

- **Engineering time.** The credit covers infrastructure costs but not the effort to migrate. The Supabase migration is a 4-7 week engineering project.
- **Third-party API costs.** Razorpay fees, domain registration, and any non-AWS services are not covered.
- **AWS Support.** Developer support is covered by credit, but Business Support ($100/mo) would need separate budget if required for SLA commitments.
- **Bedrock model costs beyond credit.** Bedrock is covered, but at scale the credit will be consumed. Post-credit, Bedrock costs apply.

## 6. Enterprise Readiness Plan Impact

The credit directly accelerates 18 of the 87 tasks in the Enterprise Production Readiness Plan (M43). The table below maps credit-covered services to specific tasks:

| Enterprise Plan Task | AWS Service | Credit Covered |
|---------------------|-------------|----------------|
| 1.2.1 Secrets manager | AWS Secrets Manager | ✅ Already using |
| 1.3.3 Security headers + WAF | AWS WAF | ✅ |
| 1.4.4 Backup + restore test | AWS Backup + RDS | ✅ |
| 1.4.5 RPO/RTO documentation | RDS PITR + Multi-AZ | ✅ |
| 1.5.4 Dead-letter queue | Amazon SQS | ✅ |
| 1.6.1 Structured logging | Amazon CloudWatch | ✅ |
| 1.6.3 Metrics collection | CloudWatch + Managed Prometheus | ✅ |
| 1.6.4 Distributed tracing | AWS X-Ray | ✅ |
| 1.6.5 Alerting | CloudWatch alarms | ✅ |
| 1.6.6 SLO dashboard | Managed Grafana | ✅ |
| 1.6.7 Auth event logging | CloudTrail + CloudWatch | ✅ |
| 1.6.9 Uptime monitoring | CloudWatch + Route 53 | ✅ |
| 1.7.3 Progressive rollout | CloudFormation + CodeDeploy | ✅ |
| 1.8.1 Caching strategy | CloudFront + ElastiCache | ✅ |
| 1.9.7 Email | Amazon SES | ✅ |
| 1.11.6 Model fallback chain | Amazon Bedrock | ✅ |
| 1.1.1 MFA enforcement | Amazon Cognito | ✅ |
| 1.1.2 SSO/SAML | Amazon Cognito | ✅ |

**18 of 87 tasks (21%) have their infrastructure costs covered by the credit.**

## 7. Decision

**Approved:** Migrate the database from Supabase to AWS RDS PostgreSQL. The $1,000 AWS Activate credit covers the infrastructure costs for ~25 months. The migration eliminates Supabase as a dependency, aligns with the AWS-only deployment constraint, and accelerates 18 enterprise readiness tasks.

**Approved:** Document the AWS Activate credit in the vault. Credit ID 10070096768, $1,000, valid through 2028-12-01.

**Approved:** Phase the migration: database first (Weeks 1-2), storage second (Week 3), auth third (Weeks 4-5), observability fourth (Week 6), cache fifth (Week 7).

**Approved (Founder, 2026-11-12):** Auth on **Amazon Cognito**, transactional email on **Amazon SES**, and OTP phone verification on **Amazon SNS**. Supabase Auth and Resend are **fully decommissioned** in the same cutover — identity, email and verification all stay in AWS. The onboarding screen verifies the learner's mobile number with an SNS OTP before the account is created.

---

## 8. Local clone first — execution plan (v1.1)

> **Refined sequencing, decided 7 Nov 2026.** The five-phase RDS plan above (§4.4) remains the target. Before it, one validation step: clone production locally, develop and verify there, then execute the RDS cutover in a single event.

### 8.1 Sequencing (locked)

1. **Local clone** — full `pg_dump` from cloud Supabase → local stack (Docker Supabase, port 54422). The local stack **is** the local PostgreSQL; no separate standalone PG is needed.
2. **Develop and verify locally** — including the FDE content pipeline (12 FDE modules × 3 lessons, seeded into the local PG, **not** into Supabase).
3. **RDS cutover, one event** — schema + production data + FDE content migrate to RDS together. FDE content never enters Supabase; it seeds into the new database.

### 8.2 Local clone rules (corrected v1.1, 2026-11-11)

> **Corrected per technical review (findings B1–B6).** The original approach
> (full `pg_dump` + `pg_restore --clean`) was unsafe: it would drop/replace
> local auth/storage objects, overwrite migration history, strip API grants,
> and hit a pgvector schema mismatch. The corrected approach restores **data
> only** — the migration chain stays authoritative for schema.

- **Cloud stays live.** The dump/restore copies cloud → local. The cloud Supabase is untouched and keeps serving academy until the AWS migration completes.
- **Data-only restore.** `pg_dump` runs with `--data-only --schema=public` for the public schema, plus a separate `--table=auth.users --table=auth.identities` data-only dump. No DDL, no schema objects, no `--clean`, no `--no-privileges` on the restore (the migration chain's GRANTs remain intact). This avoids: (a) `DROP SCHEMA public` from `--clean`; (b) pgvector schema mismatch (prod has it in `extensions`, local in `public` — data-only bypasses the type entirely); (c) API permission loss from `--no-privileges`; (d) auth FK violations (auth users restored first).
- **Gate on prod head.** Before anything else, check `SELECT version FROM supabase_migrations.schema_migrations ORDER BY version DESC LIMIT 5` on production. Two branches:
  - **Prod at exactly `20261104150000`** (pre-onboarding) → the ordering trap applies. Reset local to that version, restore data, then `supabase migration up` applies `225141` (backfill fills `granted_by` before the constraint validates).
  - **Prod at head (`225141+`)** → the trap doesn't apply. Reset local to head, restore data directly. The backfill is a no-op (data already has `granted_by`).
- **`supabase db reset --version` for schema pinning.** Use `--version 20261104150000 --no-seed` to atomically pin the local schema to the pre-onboarding state. The `--no-seed` flag avoids seed auth-user collisions with the prod dump's UUIDs.
- **`supabase migration up --local` for the delta.** Never `psql -f` — the CLI records applied migrations in `schema_migrations`, keeping the chain honest for later resets. `psql -f` bypasses the ledger and causes re-application failures on the next reset.
- **Apply the idempotency fix to `225141` first.** Lines 141–150 use bare `ADD CONSTRAINT` with no `DROP IF EXISTS` guard. Apply BUILD-PLATFORM-028 (prepend `DROP CONSTRAINT IF EXISTS <name>` before each `ADD CONSTRAINT`) and commit before the migration runs. The local run executes the file once, but the RDS cutover replay and any partial-failure recovery need idempotency.
- **CLI pinned.** Supabase CLI stays at v2.107.0 through the local migration. Do not upgrade mid-migration.
- **Verification baseline** (production counts, measured 3 Nov): progress 70 · certificates 1 · enrollments 16 · assessment_attempts 280 · lessons 25. Additional post-migration check: `SELECT count(*) FROM public.enrollments WHERE status = 'active' AND granted_by IS NULL` must return 0.
- **Runbook script:** `02_Functions/03_Engineering-and-Technology/Build-Packets/run-local-clone-migration.sh` — executable, gates on prod head, branches on the result, data-only restores, `migration up` for the delta, pre/post verification.

### 8.3 RDS sizing and costing (locked)

- **One RDS instance hosts multiple databases.** The instance is compute + memory + storage; databases are logical containers inside it, each with its own catalog and RLS. Instance cost is per-instance, not per-database — one instance with the academy DB and the website DB costs the same compute as one with the academy DB alone.
- **Target spend: ~$14–20/month** — `db.t3.micro` (or slightly larger) + gp3 storage, within the Activate credit window.
- **Website DB (funneling-only):** stays on the Supabase free tier for now (zero AWS cost). If it moves to AWS, it rides the same RDS instance as a second database for storage-only cost (~$1–2/month). A separate RDS instance for the website is rejected unless its traffic grows to academy-scale.

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.3 | 2026-11-13 | Reclassified this as historical decision support and pointed current cutover/release decisions to the Production-Live Delivery Tracker. Recorded the Platform schema-1 source-contract merge at `d15dcba2ff3bd477d099fea540ca5d2566600245` as source-only and restated the active AWS-only cutover constraints. | Arena |
| v1.2 | 2026-11-12 | **Auth, email and verification committed to AWS.** Auth → **Amazon Cognito** (Supabase Auth decommissioned); transactional email → **Amazon SES** (Resend decommissioned); OTP phone verification → **Amazon SNS** on the onboarding screen (mobile number verified before account creation). All identity, email and verification stay in AWS; Supabase and Resend fully decommissioned in the RDS cutover. Phase 3 (auth) is no longer deferred. | Anand Ganesan (Founder & MD) |
| v1.1 | 2026-11-07 | Local clone first (§8): **corrected 2026-11-11 per technical review (B1–B6).** Data-only `pg_dump` from cloud Supabase (public + auth.users/identities) → local stack (Docker, 54422); no DDL, no `--clean`, no `--no-privileges` on restore; migration chain stays authoritative for schema. Gate on prod head, branch on result (pre-onboarding trap vs head-restore). `supabase db reset --version` for schema pinning, `--no-seed` for auth collision avoidance, `supabase migration up` for delta (not `psql -f`). Idempotency fix applied to `225141` (BUILD-PLATFORM-028). Cloud stays live until the AWS migration; FDE content seeds into local PG (not Supabase) and migrates to RDS in one cutover. RDS sizing/costing locked (§8.3): one instance hosts multiple databases; ~$14–20/month; website DB stays on Supabase free tier while funneling-only. CLI pinned at v2.107.0 through the local migration. Runbook script: `Build-Packets/run-local-clone-migration.sh`. | AG via session decision |
| v1.0 | 2026-11-07 | Initial document. Credit details (ID 10070096768, $1,000, exp 2028-12-01). 200+ applicable services mapped to platform needs. Supabase migration benefits analysis with 5-phase approach. 18 of 87 enterprise readiness tasks have infrastructure covered by credit. Benefits analysis: single-cloud commitment, enterprise procurement readiness, full infrastructure control, enterprise readiness acceleration, AI cost optimization, DR capabilities, compliance alignment. | Anand Ganesan (Founder & MD) |
