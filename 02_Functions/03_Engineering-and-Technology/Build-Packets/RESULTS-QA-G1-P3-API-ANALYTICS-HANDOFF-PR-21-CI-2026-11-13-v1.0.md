---
title: "QA G1/P3 API Analytics Handoff PR #21 CI Result"
type: result
status: aws-rds-migration-ledger-source-only-human-reviewed-stacked-pr-open
date: 2026-11-13
version: v1.0
gate: G1
work_item: P3
implementation_owner: Academy API / Founder-local worktree
review_owner: Arena 1
classification: internal
scope: Fresh Academy API P3 analytics-handoff source contract, isolated proof, and reported PR CI outcome
related:
  - "[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P3-GAP-SOURCE-OWNER-DISPOSITION-v1.0]]"
  - "[[BUILD-QA-G1-P3-API-PROFILE-NAMES-CI-ROOT-CAUSE-v1.0]]"
  - "[[BUILD-QA-G1-P3-AWS-ONLY-MIGRATION-LEDGER-REPLACEMENT-PLAN-v1.0]]"
  - "[[DESIGN-QA-G1-P3-AWS-RDS-MIGRATION-RUNNER-LEDGER-CONTRACT-v1.0]]"
tags: [result, quintuple-academy, G1, P3, academy-api, analytics, audit, source-only, ci]
---

# QA G1/P3 API Analytics Handoff PR #21 CI Result

## Scope and commits

A fresh Academy API implementation began from clean local `main` baseline
`6c84d444211e07495154bc76d26aa6f3c3f73d41`. It did not revive, copy, or merge the closed API PR
#20 material.

The source-only contract was committed as:

```text
7a43b0da7d387e2f02b41238a3a8acedbbdf4312 feat(academy): add P3 analytics handoff contract
```

The subsequent minimal TypeScript correction was committed as:

```text
a2b412776dcf9e6cccf43bf54ebbb3d1778c6b08 fix(academy): expose P3 handoff error code
```

The normal review branch is `feat/p3-analytics-handoff-contract`, and Academy API PR
[#21](https://github.com/quintt-ai/academy-api/pull/21) is open against `main`.

| Changed file | Purpose |
|---|---|
| `src/contracts/p3-analytics-handoff.ts` | Tenant/action/actor-validated, learner-safe P3 analytics/audit handoff contract. |
| `tests/p3-analytics-handoff.test.ts` | Isolated contract proof. |

## Isolated proof

Before and after the TypeScript correction, the permitted isolated command passed:

```text
npx vitest run tests/p3-analytics-handoff.test.ts
Test Files 1 passed (1)
Tests 5 passed (5)
```

The five assertions cover required tenant/action/actor context, separated Tutor usage and failure
actions, represented commerce-transition validation, exclusion of prohibited raw/key-bearing fields
from analytics input, and source independence from database/configuration/environment/services.
`git diff --check` returned no output.

## Reported automatic CI outcome

The initial PR #21 automatic `build-and-test` failed at TypeScript compilation because
`P3AnalyticsHandoffError` did not expose `code`. The two-line, source-only correction at `a2b4127`
addressed that exact compiler error. The automatically triggered recheck then reached and completed
the full `npm test` stage, establishing that the TypeScript build step did not stop the workflow.

The recheck's full suite is red:

```text
Test Files 7 failed | 36 passed | 1 skipped (44)
Tests 28 failed | 356 passed | 6 skipped (390)
```

The new isolated P3 test passed inside that same recheck:

```text
✓ tests/p3-analytics-handoff.test.ts (5 tests)
```

The displayed failures are database-schema/fixture-dependent broad-suite failures outside the two-file
P3 contract scope. They include missing `profiles.phone`, missing `enrollments.granted_by`, absent
`profiles.onboarding_version`, an `enrollments_program_check` rejection for `fde`, and absent
`student_signals`. They affect profile, coupon, payment activation, organization, and FDE-onboarding
tests. The previously recorded API baseline `6c84d444` is already CI-red for the displayed
profile/coupon missing-column subset; the reported output does not establish full failure equivalence
for every current broad-suite failure.

No CI exception is claimed. No migration, database/cloud/configuration access, deployment, runtime
validation, certificate action, learner-data action, or production claim occurred in this P3 lane.

## Authorized source-only root-cause discovery

The Founder authorized a read-only source discovery at API branch head `a2b4127`. It verified the
expected branch/head and a clean worktree. The fresh P3 range changes exactly the two contract/test
files listed above, so none of the following implicated paths is in that diff.

| CI symptom | Direct source/test expectation | Discovered source state | Classification |
|---|---|---|---|
| `profiles.phone` absent | Profile repository and profile/integration/FDE-onboarding tests expect the column. | API CI pins a Platform migration tree lacking `20261104225141_platform_programme_identity_and_onboarding.sql`, which adds it. | Stale/incomplete CI migration fixture. |
| `enrollments.granted_by` absent | Payment and organization paths expect the column. | The pinned migration tree has only `entitlements.granted_by`; the same omitted Platform migration adds `enrollments.granted_by`. | Stale/incomplete CI migration fixture. |
| `profiles.onboarding_version` absent | Profile repository and FDE-onboarding/lazy-provisioning tests expect the column. | The pinned migration tree omits the column; the same omitted Platform migration adds it. | Stale/incomplete CI migration fixture. |
| `fde` rejected by `enrollments_program_check` | FDE-onboarding and enrollment source expect an FDE programme state. | The pinned tree ends at `0054_ai_governance_program.sql`, whose check omits `fde`; `20261104141849_two_programmes_and_payments_sku.sql` adds it. | Stale/incomplete CI migration fixture. |
| `student_signals` absent | Signal route/repository expects an append target. | No tracked migration in the current or pinned Platform tree creates `student_signals`; the current integration test tolerates HTTP 500 here. | Missing migration source. |

The source discovery identifies `.github/workflows/ci.yml` as pinning Platform commit
`492cd7395b75f1f8286852ea48a895f59de69294` on `fix/0083-s10-precondition`, which lacks both
needed migration files. The discovered containing Platform source reference is
`683c0961d0c6f23f2fc9b6b8c3c987748c9aeaea` on
`feat/p3-audited-analytics-contract`; it is an unmerged source reference, not a production/database
instruction.

The Founder authorized only the CI-fixture repair. Academy API commit
`268534543a7c442571154378e8fc9ee56934ba66` (`fix(ci): align API test schema reference`) changes
only `.github/workflows/ci.yml`, replacing the obsolete immutable Platform reference
`492cd7395b75f1f8286852ea48a895f59de69294` with the discovered immutable source reference
`683c0961d0c6f23f2fc9b6b8c3c987748c9aeaea`. Its working-tree and staged `git diff --check` both
returned no output. The commit is pushed to PR #21.

## Reported automatic CI outcome after the reference repair

The automatic recheck failed during test-database initialization, before the API test suite ran.
It applied migrations through `20261104150000_learner_content_strip_vault_paths.sql`, after which the
next migration referenced `storage.buckets`. The PostgreSQL test database lacks that Supabase Storage
relation and stopped with `42P01` (`relation "storage.buckets" does not exist`). The initializer exited
with code 1. The log also reported `role "postgres" does not exist` during startup, but the reported
migration-stopping database error is the missing `storage.buckets` relation.

This replaces neither the earlier stale-pin finding nor the separate `student_signals` gap. It reveals
a further CI-fixture prerequisite introduced by the now-referenced Platform migration chain. No manual
CI, migration creation/application, database access, deployment, or production action occurred.

## AWS-only Storage dependency discovery

The Founder authorized a read-only discovery and reaffirmed the target architecture: Supabase is to
be decommissioned, while database, compute, identity, and supporting infrastructure must be
AWS-only, with Cognito as the intended identity direction. This reiterates the AWS migration
position in `[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]`; it is not authorization to touch
Supabase, AWS, a database, or production infrastructure.

At immutable Platform source `683c0961d0c6f23f2fc9b6b8c3c987748c9aeaea`, exactly one migration
references `storage.buckets`:

```text
supabase/migrations/20261104225141_platform_programme_identity_and_onboarding.sql
```

It creates the `avatars` bucket using `storage.buckets` and recreates four `storage.objects` policies
for public read and owner-prefix insert/update/delete. The migration assumes pre-existing `storage`
and `auth` primitives: `storage.buckets`, `storage.objects`, `storage.foldername(name)`, and
`auth.uid()`. Neither the current Platform source nor the CI bootstrap defines those primitives.

No API route or repository directly queries `storage.buckets`, but `profiles.avatar_path` is
runtime-reachable through the profile repository/routes, preserving avatar object-key semantics.
Separately, `CertificateService` makes runtime Supabase Storage REST calls for a certificate bucket.
The discovery therefore classifies the finding as **source replacement required** for the AWS-only
target, not an obsolete or CI-only dependency.

The Founder authorized a short-lived, test-only SQL compatibility fixture to let ordinary CI reach
the API tests. Academy API commit `8bf2031b785627c027b79d9a37533e233c9cd5d2`
(`test(ci): add temporary storage migration fixture`) is pushed to PR #21. Its scope is exactly:

| Changed file | Role |
|---|---|
| `scripts/ci-storage-compat.sql` | Explicitly temporary/non-production SQL compatibility surface for CI bootstrap only. |
| `scripts/init-test-db.ts` | Applies that fixture before the otherwise unchanged sorted Platform migration sequence. |
| `tests/ci-storage-compat-fixture.test.ts` | Database-independent fixture source-contract proof. |

The permitted isolated proof passed:

```text
./node_modules/.bin/vitest run tests/ci-storage-compat-fixture.test.ts
Test Files 1 passed (1)
Tests 4 passed (4)
```

The four assertions prove the fixture is CI/test-only/non-production and temporary, runs before the
sorted migration chain, defines only the needed storage/auth primitives, and contains no URL,
credential, Supabase client/REST, network, or AWS call. `git diff --check` returned no output. This
fixture does not contact Supabase, create cloud infrastructure, constitute a production migration, or
satisfy the AWS-only replacement requirement.

## Reported automatic CI outcome after the storage fixture

The automatic recheck progressed beyond `storage.buckets` and applied migrations through
`20261106120000_me_analytics_foundations.sql`, then stopped during the next migration statement
because the bare test database lacks `supabase_migrations.schema_migrations` (`42P01`). The
initializer exited with code 1 before the API test suite ran. This establishes that the temporary
fixture is partial—not that it is a production or AWS-only solution.

## Migration-ledger source discovery

The Founder-authorized, read-only discovery verified a clean API worktree at `8bf2031` and maps the
failure to sorted Platform migration 105/115:

```text
supabase/migrations/20261113160000_fde_learner_content_pack.sql
```

That migration inserts version/name bookkeeping into `supabase_migrations.schema_migrations`; eight
subsequent migrations at immutable Platform source `683c0961d0c6f23f2fc9b6b8c3c987748c9aeaea` use
the same `INSERT ... (version, name) ... ON CONFLICT DO NOTHING` pattern. The exact demonstrated
minimum surface is the `supabase_migrations` schema and `schema_migrations` table with `version` and
`name` columns. No migration in the pinned Platform tree creates it, no tracked API runtime source
references it, and no index/constraint/type requirement is established by the source inspected.

This is a valid **temporary CI-fixture precondition** only: it permits the immutable migration chain
to apply in an ephemeral test database. Its origin is migration-source-only, not runtime-reachable.
It does not alter the AWS-only requirement to replace Supabase-specific migration bookkeeping later.
No repair is authorized by this discovery. A later bounded repair, if separately approved, is limited
to a test-only `scripts/ci-migration-ledger-compat.sql`, its database-independent static contract
test, and a pre-migration call in `scripts/init-test-db.ts`; Platform migrations remain untouched.

The Founder also reported creation of two empty target S3 buckets in `ap-south-1`:

```text
quintt-academy-avatars-prod-486208158119-ap-south-1-an
quintt-academy-certificates-prod-486208158119-ap-south-1-an
```

Their bucket-detail settings (public-access block, ownership, versioning, and default encryption) are
not yet verified in this receipt. Their creation alone does not establish application integration,
object upload, IAM policy, data migration, runtime evidence, or production readiness.

The target replacement still requires a separately authorized AWS-only source lane: S3 object
storage, Cognito-derived identity-scoped access/prefixes, and replacement of the certificate Storage
REST path. The independent `student_signals` gap also remains unresolved and requires a separately
authorized Platform migration and strict signal proof; it must not be silently masked by any
CI-fixture repair.

## Current disposition

```text
P3_API_ANALYTICS_HANDOFF_STATIC_PROOF: PASS (5/5)
P3_API_CI_SCHEMA_ROOT_CAUSE_DISCOVERY: PASS
P3_API_CI_MIGRATION_REFERENCE_REPAIR: PUSHED at 2685345 / AUTOMATIC CI RED
P3_AWS_ONLY_STORAGE_DEPENDENCY_DISCOVERY: PASS
P3_CI_STORAGE_COMPAT_FIXTURE: PUSHED at 8bf2031 / AUTOMATIC CI PARTIAL
P3_CI_MIGRATION_LEDGER_DISCOVERY: PASS / AWS-ONLY REPLACEMENT PLAN READY
P3_AWS_ONLY_MIGRATION_RUNNER_W1_DISCOVERY: PASS
P3_AWS_RDS_MIGRATION_LEDGER_CONTRACT: FOUNDER ACCEPTED / SOURCE IMPLEMENTED at 9bdb1c6 / STACKED PLATFORM PR #25 OPEN / ZERO CHECKS DISPLAYED / HUMAN SOURCE REVIEW COMPLETE — NO CONCERNS / NO MERGE
P3_API_PR_21: OPEN / NO MERGE
P3: NOT PASS
G1: BLOCKED
```

The W1 design contract is Founder-accepted and source-only implemented at
`[[DESIGN-QA-G1-P3-AWS-RDS-MIGRATION-RUNNER-LEDGER-CONTRACT-v1.0]]`. Stacked Platform PR #25 is
open, shows zero automatic checks, and has a Founder-reported human source review complete with no
concerns. It remains unmerged and does not advance API PR #21 or authorize a CI bypass. Verification
of the reported S3 bucket settings remains a separate later gate. Neither the fixture nor S3 bucket
creation is a CI bypass, production acceptance, migration application, deployment, or Supabase
decommission.
