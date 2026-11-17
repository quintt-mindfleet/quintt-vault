---
title: "DESIGN-QA-G1/P3 — proposed AWS RDS migration runner and ledger contract"
type: design-contract
status: source-only-implemented-human-review-complete-stacked-pr-open
version: v1.0
date: 2026-11-13
gate: G1
work_item: P3
owner: Founder / Academy Platform Engineering
review_owner: Arena 1
classification: internal
scope: Accepted target contract and bounded source-only implementation; no infrastructure, database, or migration execution
related:
  - "[[BUILD-QA-G1-P3-AWS-ONLY-MIGRATION-LEDGER-REPLACEMENT-PLAN-v1.0]]"
  - "[[RESULTS-QA-G1-P3-API-ANALYTICS-HANDOFF-PR-21-CI-2026-11-13-v1.0]]"
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
tags: [design-contract, quintuple-academy, G1, P3, aws-only, rds, migration-runner, ledger]
---

# DESIGN-QA-G1/P3 — Proposed AWS RDS Migration Runner and Ledger Contract

## 1. Status and decision requested

This recommended W1 design contract was produced after source discovery and accepted by the Founder.
The Founder then authorized its bounded, source-only Platform implementation in a fresh clean worktree.
The resulting source is committed and pushed for normal review; it is not runtime, infrastructure, or
production implementation. RDS action, AWS/IAM configuration, data migration, CI update, PR merge,
and Supabase decommission remain separate gates.

It defines the accepted target contract for replacing the discovered Supabase-specific migration
runner/ledger assumptions with an Academy Platform-owned, AWS RDS-compatible mechanism.

**Founder acceptance:** accepted as written. **Implementation authority:** bounded source-only
implementation and isolated static proof only; no runtime/infrastructure mutation is authorized.

## 2. Design principles

1. **One owner:** Academy Platform owns migration assets, manifest, runner, and ledger contract.
   Academy API CI invokes the Platform runner; it does not reimplement migration ordering.
2. **No Supabase namespace/runtime dependency:** Target CI, local validation, and RDS use neither
   `supabase_migrations`, Supabase CLI, Supabase-created roles, nor Supabase Auth/Storage schemas.
3. **Immutable migration inputs:** Applied AWS migration files are never edited. Changes use a new
   forward migration or an explicitly governed bootstrap revision.
4. **Fail closed:** unknown applied versions, missing manifest entries, checksum mismatches, ordering
   gaps, a held migration lock, or incomplete prior run status stop before any next migration applies.
5. **Auditable and reversible operations:** runner plans are non-mutating; apply records an immutable
   run journal; normal correction is forward-only; infrastructure recovery uses an approved RDS
   snapshot/PITR procedure rather than arbitrary down-SQL execution.
6. **No secret-bearing source:** runner configuration names/values, AWS credentials, connection
   strings, and data must stay outside source and this Vault record.

## 3. Proposed source ownership and layout

The authoritative implementation belongs in **Academy Platform**, because that repository owns the
migration corpus. Proposed future source layout (names subject to accepted implementation review):

```text
academy-platform/
  aws-rds-migrations/
    manifest.json
    baseline/
    forward/
  scripts/
    aws-rds-migrate.mjs
    aws-rds-migrate.test.mjs
```

Academy API and the Platform deploy workflow may invoke the runner through an explicit documented
interface, but they must not sort/execute Platform SQL independently once this contract is adopted.

The historical `supabase/migrations/` and `supabase/rollbacks/` trees remain read-only forensic input
until the accepted AWS bootstrap/transition path has been independently validated. They must not be
silently rewritten to remove historical ledger inserts.

## 4. Proposed application-owned ledger

Create only through the future AWS bootstrap path an application-owned schema and two tables:

```text
platform_migrations.applied_migrations
platform_migrations.migration_runs
```

### `applied_migrations`

| Field | Proposed type / constraint | Purpose |
|---|---|---|
| `version` | `text primary key` | Text preserves existing mixed lexical versions such as `0100` and timestamp-form versions without numeric coercion. |
| `name` | `text not null` | Immutable human-readable manifest name. |
| `sha256` | `text not null` | SHA-256 of the exact UTF-8 migration file bytes; lowercase 64-character digest validated by the runner. |
| `applied_at` | `timestamptz not null` | Database-clock timestamp recorded atomically with successful apply. |
| `run_id` | `uuid not null` | Links the applied record to the immutable runner journal entry. |
| `runner_version` | `text not null` | Identifies runner release/contract version. |

`version` is the sole migration identity. The runner rejects duplicate manifest versions and rejects
an applied version whose name or checksum differs. It must never use bare `ON CONFLICT DO NOTHING` as
migration success semantics.

### `migration_runs`

| Field | Purpose |
|---|---|
| `run_id` | Unique execution identifier generated by the runner. |
| `mode` | `plan` or `apply`; plan rows are optional only if the accepted audit policy requires persistence. |
| `started_at`, `finished_at` | Database-clock execution window. |
| `runner_version` | Runner release/contract identity. |
| `manifest_sha256` | Digest of the exact manifest evaluated. |
| `outcome` | `succeeded`, `failed`, or `stopped`; never infer success from partial output. |
| `failure_version`, `failure_class` | Non-secret failure categorization, when applicable. |

The exact check constraints, retention, and caller attribution model require implementation review.

## 5. Proposed migration manifest and checksum rule

`manifest.json` is the ordered, source-controlled authority for target AWS migrations. Each entry
contains exactly `version`, `name`, relative `path`, and `sha256`.

- Ordering is manifest order—not JavaScript directory sort or implicit timestamp ordering.
- The runner hashes the exact raw UTF-8 bytes of every referenced file; it does not normalize
  line endings, trim whitespace, or derive content from database state.
- `plan` recomputes all manifest digests and compares them with the ledger before any apply request.
- Any absent, changed, duplicate, out-of-order, or unknown version stops the run.
- Content MD5 assertions in the legacy FDE learner-pack migration remain domain postconditions only;
  they are not migration-file integrity checksums.

## 6. Proposed locking, atomicity, and apply algorithm

### Locking

A runner connection acquires one named PostgreSQL session advisory lock before preflight and retains
it until plan/apply completes or fails. Failure to acquire the lock is a hard stop. GitHub Actions
concurrency may remain an outer delivery control, but is not a substitute for a database lock.

### Transaction-normalized target migrations

Every future AWS migration unit is transaction-normalized: it must contain no top-level `BEGIN`,
`COMMIT`, or independent ledger write. The runner owns one transaction per migration unit:

```text
validate manifest + lock
for each unapplied manifest entry:
  BEGIN
  execute the migration unit
  insert applied_migrations record with exact version/name/checksum/run_id
  COMMIT
record run outcome
release lock
```

A migration whose required PostgreSQL operation cannot run inside that transaction model must be
explicitly classified and separately approved before implementation. It must not fall back silently
to legacy behavior.

### Plan and apply modes

- `plan` is read-only: validates manifest, reads ledger, checks order/checksums/unknown versions, and
  reports the exact candidate versions without SQL mutation.
- `apply` requires an explicit invocation mode and the approved execution authority. It performs the
  preflight again after acquiring the lock; a prior plan is never authorization to apply.
- Neither mode promises general SQL semantic validation without execution.

## 7. Historical-transition and recovery posture

1. Do not copy or mutate `supabase_migrations.schema_migrations` into RDS as the target ledger.
2. Establish an explicit AWS bootstrap baseline manifest pinned to the approved Platform source and
   checksum, then record the baseline in `applied_migrations` only after the bootstrap succeeds.
3. Preserve the original Supabase version history as audit evidence outside the target ledger.
4. Treat legacy retro-record semantics, including version `0100`, as historical lineage that must be
   mapped in the bootstrap manifest; do not replay it as a guessed target ledger row.
5. Normal correction is a reviewed forward migration. The default operational rollback is an approved
   RDS snapshot/PITR recovery procedure, not execution of the uninvoked legacy rollback directory.
6. No existing RDS reconciliation or production cutover behavior is approved by this design. It needs
   a later, non-production proof and a distinct Founder production authorization.

## 8. Required future source tests

Before any runtime/database proof, source-only tests must demonstrate:

- Platform, not API, owns manifest ordering and runner invocation;
- manifest versions are unique and files/checksums match exactly;
- target runner source contains no `supabase_migrations`, Supabase CLI, or direct legacy ledger write;
- plan mode is non-mutating by source contract;
- apply records version/name/checksum atomically with the migration unit;
- lock-acquisition failure stops before execution;
- checksum or unknown-version mismatch stops before execution;
- future migration units reject top-level transaction control and direct ledger writes; and
- CI invokes only the target runner after the AWS bootstrap path is accepted.

## 9. Accepted design contract

The Founder accepted the following design decisions as written:

1. Platform repository/runner ownership and the proposed target layout;
2. `platform_migrations` schema/table identities and ledger fields;
3. text-version identity plus manifest-order rule;
4. raw-byte SHA-256 checksum rule;
5. session advisory lock and one-transaction-per-normalized-migration rule;
6. plan/apply separation and audit requirements;
7. forward-only correction plus RDS snapshot/PITR recovery posture; and
8. the AWS bootstrap baseline approach for legacy migration lineage.

This accepted contract constrains the later source implementation. It does not itself authorize any
database/infrastructure action.

## 10. Source-only implementation result

The bounded Platform implementation used a fresh clean detached worktree at immutable source
`683c0961d0c6f23f2fc9b6b8c3c987748c9aeaea`. It changed exactly three new files:

| File | Role |
|---|---|
| `aws-rds-migrations/manifest.json` | Versioned empty target manifest; legacy Supabase migrations are not silently adopted. |
| `scripts/aws-rds-migrate.mjs` | Platform-owned injected-adapter runner/ledger contract. |
| `scripts/aws-rds-migrate.test.mjs` | Isolated Node static/unit proof. |

The source implementation is committed at:

```text
9bdb1c6ea54f47742a77b40b5ab8e09747ed030b
feat(platform): add AWS RDS migration runner contract
```

It is pushed on normal-review branch:

```text
feat/aws-rds-migration-runner-contract
```

Read-only GitHub comparison established that this branch is one new runner commit on top of open
Platform PR [#22](https://github.com/quintt-ai/academy-platform/pull/22), whose base is `main` and
head is `feat/p3-audited-analytics-contract` at `683c096`. Relative to `main`, the runner branch is
two commits ahead and five behind, so it must **not** open directly to `main`. Its correct normal
review path is a stacked PR with base `feat/p3-audited-analytics-contract`; this isolates `9bdb1c6` and its three runner files. Stacked
Platform PR [#25](https://github.com/quintt-ai/academy-platform/pull/25) is open, conflict-free, and
shows one commit/three changed files with 686 additions and **zero displayed checks**. No automatic
CI result is claimed; human source review is complete with no concerns. It must not merge
independently of its parent PR #22.

### 10.1 Human source-review receipt

The Founder reported: **“P3 AWS RDS runner source review complete — no concerns.”** The review is
recorded against PR #25's isolated three-file diff and the accepted contract requirements: empty
versioned manifest, injected-adapter-only runner, prohibited source rejection, lock/preflight/bootstrap/
transaction/journal/release sequence, and deterministic non-service test coverage.

This is a human source-review result only. PR #25 still has zero displayed automatic checks and is
open/unmerged; the result does not establish CI passage, merge authorization, RDS connectivity,
migration execution, deployment, or P3/G1 acceptance.

The permitted source proof passed all nine assertions:

```text
node --test scripts/aws-rds-migrate.test.mjs
9 passed / 0 failed / 0 skipped
```

The assertions cover manifest integrity, raw-byte SHA-256 behavior, malformed-manifest stops,
Supabase/direct-ledger/transaction source rejection, non-mutating plans, injected-adapter lock/bootstrap/
transaction/journal ordering, failure release, preflight stopping, and absence of environment, network,
credential, command, cloud client/REST, or connection creation. `git diff --check` returned no output.

Normal PR review, automatic CI, merge, RDS connection, migration execution, deployment, and production
acceptance remain separate gates.

## 11. Explicit non-authorizations

The bounded review-branch source change above does not authorize any further source edits, new target
migration files, RDS/AWS access, connection setup, IAM changes, bucket integration, Cognito changes,
data export/import, test database execution, manual CI rerun, deployment, API PR merge, certificate
issuance, or Supabase decommission.
