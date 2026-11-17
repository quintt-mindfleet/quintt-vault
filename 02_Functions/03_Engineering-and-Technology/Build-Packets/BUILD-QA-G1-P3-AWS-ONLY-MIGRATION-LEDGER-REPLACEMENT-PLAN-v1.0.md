---
title: "BUILD-QA-G1/P3 — AWS-only migration-ledger replacement plan"
type: build-plan
status: w1-source-only-implemented-human-review-complete-stacked-pr-open
version: v1.0
date: 2026-11-13
gate: G1
work_item: P3
owner: Founder / Academy Platform Engineering
review_owner: Arena 1
classification: internal
scope: AWS-only replacement planning for Supabase-specific migration bookkeeping discovered while validating Academy API PR #21
related:
  - "[[RESULTS-QA-G1-P3-API-ANALYTICS-HANDOFF-PR-21-CI-2026-11-13-v1.0]]"
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[DESIGN-QA-G1-P3-AWS-RDS-MIGRATION-RUNNER-LEDGER-CONTRACT-v1.0]]"
tags: [build-plan, quintuple-academy, G1, P3, aws-only, rds, migrations, supabase-decommission]
---

# BUILD-QA-G1/P3 — AWS-only migration-ledger replacement plan

## 1. Decision and present boundary

The Founder reaffirmed the target architecture: Supabase is to be decommissioned; database, compute,
identity, and supporting infrastructure must be AWS-only, with Cognito as the intended identity
direction. This plan refines the already-approved AWS migration direction in
`[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]`; it does not authorize infrastructure execution.

While Academy API PR #21 initialized the Platform migration chain in an ephemeral CI PostgreSQL
database, migration 105/115 wrote to `supabase_migrations.schema_migrations`. The source discovery
established that this is migration-source-only and is not called by API runtime source. A temporary
CI ledger fixture is technically possible, but the Founder selected AWS-only replacement planning
rather than a further compatibility-fixture extension.

**Current rule:** Do not add the ledger fixture, do not alter legacy Platform migrations, do not
merge API PR #21, and do not treat CI failure as a bypass. The bounded W1 source-only runner is now
implemented and human-reviewed; that result does not authorize its merge, target-migration additions,
or any infrastructure/database action.

## 2. Proven source facts

At Platform source `683c0961d0c6f23f2fc9b6b8c3c987748c9aeaea`:

- migration 105/115, `20261113160000_fde_learner_content_pack.sql`, inserts its version/name record
  into `supabase_migrations.schema_migrations`;
- eight following migrations use the same `INSERT (version, name) ... ON CONFLICT DO NOTHING` form;
- no tracked Platform migration creates the `supabase_migrations` schema or ledger table;
- no tracked Academy API runtime source references that ledger; and
- the bare CI bootstrap applies the sorted SQL files directly, so the assumed Supabase-managed ledger
  is unavailable.

The distinct Supabase Storage/Auth source dependencies remain separately established:

- Platform migration `20261104225141_platform_programme_identity_and_onboarding.sql` assumes
  `storage.*` and `auth.uid()` primitives for avatars; and
- Academy API certificate handling makes Supabase Storage REST calls.

The reported empty AWS target buckets are:

```text
quintt-academy-avatars-prod-486208158119-ap-south-1-an
quintt-academy-certificates-prod-486208158119-ap-south-1-an
```

Their security/versioning/encryption configuration still requires separate verification. Their
creation does not integrate application source or move any data.

## 3. Target state

| Current dependency | AWS-only target | Required ownership boundary |
|---|---|---|
| `supabase_migrations.schema_migrations` | An application-owned, RDS-compatible migration runner and ledger | Platform engineering; no Supabase schema assumed in RDS or CI. |
| Supabase Postgres | Amazon RDS PostgreSQL | AWS database and controlled migration/cutover procedure. |
| Supabase Storage avatars | Private S3 avatar bucket | API/IAM/Cognito-scoped upload and retrieval contract. |
| Supabase Storage certificates | Private S3 certificate bucket | API-managed certificate object access and audit boundary. |
| Supabase Auth / `auth.uid()` | Amazon Cognito subject claims and AWS IAM/API authorization | Cognito identity and API authorization design. |

A target migration ledger must use an explicit, application-owned schema/table name and an explicit
runner contract. The final name, version type, checksum policy, lock/concurrency semantics, and
idempotency strategy are design decisions still to be made; they must not be guessed or silently
inferred from the Supabase ledger.

## 4. Ordered implementation work packages

### W1 — Migration-runner and ledger contract

1. Inventory all Platform migrations that write to `supabase_migrations.schema_migrations` and all
   deployment/local/CI migration runners that assume Supabase-managed state.
2. Select and document the AWS/RDS migration runner and its application-owned ledger contract:
   table schema, version/name/checksum fields, atomic application, lock behavior, and forward-only
   recovery behavior.
3. Create database-independent source-contract tests for ordering, duplicate prevention, and the
   absence of `supabase_migrations` references in the AWS runner path.
4. Obtain source review before any Platform migration or runner implementation.

**Acceptance:** a reviewable Platform source change can initialize a fresh RDS-compatible schema and
record migration state without `supabase_migrations`, a Supabase CLI dependency, or a test shim.

#### W1 outcome — source discovery passed; contract design remains pending

Read-only W1 discovery passed at API `8bf2031` and immutable Platform source `683c096`. It maps the
current runner/ledger boundary as follows:

| Source path | Observed role | AWS-only replacement implication |
|---|---|---|
| Academy API CI workflow and `scripts/init-test-db.ts` | Checks out Platform source, applies CI fixtures, sorts and executes every migration file with direct `client.query(sql)`. | Replace the bare bootstrap and Supabase Auth-role assumptions with an AWS/RDS test runner contract. |
| Platform `platform-deploy.yml` | GitHub serialization plus Supabase CLI link, dry-run, and push. | Replace with an AWS/RDS runner retaining review, dry-run, serialization, and audit controls. |
| Platform local clone/head-restore scripts | Read Supabase ledger heads, reset by version, restore data, then use `supabase migration up --local`. | Replace ledger/head semantics and runner; preserve transition/recovery evidence. |
| Nine ledger-writing migrations | Ten version/name `ON CONFLICT DO NOTHING` inserts into `supabase_migrations.schema_migrations`. | Replace migration bookkeeping without rewriting historical applied state silently. |
| Platform rollbacks | Twenty-six rollback files exist, but no production runner invokes them. | Define explicit AWS rollback model rather than infer one. |

Observed facts constrain—but do not decide—the new contract: direct CI ordering is JavaScript filename
sort; 53/115 migrations contain matched top-level `BEGIN`/`COMMIT` while 62 do not; no inspected
source provides database-level deployment locking; ledger source records only version/name; checksum
guidance warns of Supabase checksum drift but no runner-owned checksum register was found; and rollback
execution is unresolved. No source evidence establishes target ledger schema/types/keys/checksums,
transaction granularity, locking, retro-version behavior, historical RDS reconciliation, AWS execution
identity, or target dry-run/audit semantics. These are W1 design decisions, not implementation facts.

The W1 discovery itself made no source edit, test, migration, cloud/database action, or
configuration/secret inspection.

The Founder accepted the recommended W1 design contract:
`[[DESIGN-QA-G1-P3-AWS-RDS-MIGRATION-RUNNER-LEDGER-CONTRACT-v1.0]]`. It locks Platform-owned AWS
migration assets/runner, an application-owned `platform_migrations` ledger, raw-byte SHA-256 manifest
integrity, an advisory-lock/transaction-normalized apply model, plan/apply separation, and forward-only
correction with RDS snapshot/PITR recovery. Its separately authorized bounded source-only implementation
is committed at `9bdb1c6` and stacked Platform PR [#25](https://github.com/quintt-ai/academy-platform/pull/25)
is open. Isolated Node proof passed 9/9 and the Founder reported human source review complete with no
concerns. PR #25 has zero displayed automatic checks and remains open/unmerged.

### W2 — Existing migration-chain transition

1. Determine whether to transform the existing migration source into an AWS bootstrap chain or to
   introduce a governed RDS bootstrap/manifest path; preserve the historical Supabase chain for
   audit and rollback evidence.
2. Define how previously applied Supabase versions map to the AWS ledger without replaying destructive
   statements against existing data.
3. Prove the plan against a non-production, isolated RDS-compatible database only after W1 source
   review and separate authorization.

**Acceptance:** transition/recovery behavior is explicit and reversible; no applied history is
silently rewritten and no production database is touched by a test command.

### W3 — Storage source replacement

1. Replace the Platform avatar Storage/Auth migration block with AWS-native storage semantics.
2. Preserve `avatar_path` as an object-key abstraction while replacing Supabase policy behavior with
   Cognito-derived identity checks and API/IAM-governed S3 access.
3. Replace Academy API certificate Supabase Storage REST calls with a private S3 object interface.
4. Add source tests that prohibit direct Supabase Storage URLs/clients in the target path and that
   preserve private certificate access.

**Acceptance:** application storage source uses only S3/IAM/Cognito-compatible boundaries; neither
bucket is public and no browser-facing AWS credentials are introduced.

### W4 — Identity and data transition

1. Complete the Cognito identity mapping and API authorization cutover contract.
2. Prepare a controlled RDS schema/data migration and validation plan, including tenant isolation,
   backups, rollback, and reconciliation evidence.
3. Prepare a source-reviewed object migration plan for existing avatar/certificate objects, with
   checksums/counts and no learner-data exposure in logs.

**Acceptance:** all cutover plans are Founder-approved and independent non-production evidence exists
for identity, data, and object migration correctness.

### W5 — Production cutover and decommission

Only after W1–W4 pass their separately authorized acceptance gates:

1. execute the approved RDS/S3/Cognito production cutover;
2. validate application health, tenant isolation, private object access, and migration-ledger state;
3. retain rollback-ready backups and an explicit rollback window; and
4. decommission Supabase only after the cutover acceptance record and explicit Founder authorization.

**Acceptance:** an auditable production result proves AWS-only operation before the Supabase account,
projects, credentials, and data are removed.

## 5. Immediate P3 posture

PR #21 remains open and unmerged. Its current automatic CI cannot pass because the bare bootstrap
has reached an unfulfilled Supabase migration-ledger precondition. No branch-protection bypass,
manual CI success claim, deployment, certificate issuance, credential claim, data migration, or
production readiness claim is permitted.

The earlier test-only `storage` fixture remains a bounded CI artifact. It must be removed as part of
the AWS-only migration-runner/storage replacement; it is not a production dependency or an approved
Supabase retention mechanism.

## 6. Explicit non-authorizations

This plan does not authorize:

- any further changes to Academy Platform or Academy API source beyond the already reviewed bounded W1 runner diff;
- a database migration, RDS change, data export/import, or database access;
- AWS bucket policy/IAM/Cognito/RDS configuration or cloud access;
- object upload, learner-data access, certificate issuance, or credential claims;
- a deployment, CI bypass, PR merge, or Supabase decommission.

## 7. Next authorization gate

The bounded source implementation is committed at Platform `9bdb1c6` on
`feat/aws-rds-migration-runner-contract`, is open as stacked PR #25, and has completed human source
review with no concerns. PR #25 has zero displayed automatic checks. It must remain unmerged absent
a separate authorization and resolution of its parent-PR/P3 gates. No RDS/AWS/S3/Cognito action,
migration execution, deployment, CI bypass, or merge is authorized by the source-only/review result.
