---
title: "BUILD-QA-G1-P2 — Aurora FDE hardening remediation"
type: build-packet
status: migration-and-rollback-confirmed-ledger-record-shape-discovery
version: v1.0
date: 2026-11-13
gate: G1
work_item: P2
repository: academy-platform
source_baseline: d94db1163126ba3264be053defe405b1e4b72519
execution_owner: Founder local terminal
review_owner: Arena 1
classification: internal
related:
  - "[[RESULTS-QA-G1-P2-LIVE-AURORA-FUNCTION-CATALOG-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P2-SOURCE-CONTRACT-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P2-LIVE-AURORA-CATALOG-AUDIT-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P2, aurora, remediation, migration]
---

# BUILD-QA-G1-P2 — Aurora FDE hardening remediation

> **Packet class: staged production remediation.** The live Aurora catalog confirms the FDE
> hardening migration is not applied. This packet advances automatically through source/executor
> preparation and validation under Amendment A6. It does **not** authorize the actual production
> migration until the exact official executor, preconditions, postconditions, and rollback/stop
> boundary are established and the Founder is at the final mutation command.

## 1. Live finding and source target

Live `academy_production` has only the pre-hardening activity-submission touch function/trigger and
zero migration-ledger entries at version `20261116000000`. The FDE function/trigger required by the
P2 source contract is not applied.

The locked source target is:

```text
Repository: academy-platform
Commit: d94db1163126ba3264be053defe405b1e4b72519
Migration: supabase/migrations/20261116000000_harden_fde_activity_evidence.sql
SHA-256: e9a0605256513c5e3649c6ba195eae017545350159f267321b4009e6b3ab66b2
```

The migration source is historical layout in the Platform repository; the active runtime target is
Aurora/RDS. This packet must not use the Supabase CLI, access Supabase, or infer that a source path
is an active production executor.

## 2. Stage R1 — source/executor preflight (authorized, no mutation)

**Machine / terminal:** Founder Mac, a new Terminal window. Existing SSH-forward and authenticated
`psql` terminals may remain active; no close/reopen is required.

**Repository / directory:** expected local checkout:

```text
/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform
```

**Purpose:** confirm exact committed migration bytes and identify only the checked-in candidate RDS/
PostgreSQL migration executor. This stage does not run an executor, open a database connection,
read a secret, change source, or change production.

```zsh
platform_root='/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

if [ -d "$platform_root/.git" ]; then
  cd "$platform_root"
  source_head="$(git rev-parse HEAD 2>/dev/null)"
  source_status="$(git status --porcelain 2>/dev/null)"
  migration_path='supabase/migrations/20261116000000_harden_fde_activity_evidence.sql'

  if [ "$source_head" = 'd94db1163126ba3264be053defe405b1e4b72519' ] \
    && [ -z "$source_status" ] \
    && [ -f "$migration_path" ] \
    && [ "$(shasum -a 256 "$migration_path" | awk '{print $1}')" = 'e9a0605256513c5e3649c6ba195eae017545350159f267321b4009e6b3ab66b2' ]; then
    print -r -- 'P2_REMEDIATION_SOURCE_PRECHECK_PASS'
    print -r -- 'P2_REMEDIATION_EXECUTOR_CANDIDATES_BEGIN'
    git grep -n -E 'schema_migrations|migrat(e|ion)|postgres|pg[_-]migrate|node-pg|DATABASE_URL' -- package.json scripts .github 2>/dev/null | head -n 80
    print -r -- 'P2_REMEDIATION_EXECUTOR_CANDIDATES_END'
  else
    print -r -- 'P2_REMEDIATION_SOURCE_PRECHECK_STOP'
  fi
else
  print -r -- 'P2_REMEDIATION_SOURCE_PRECHECK_STOP'
fi

unset platform_root source_head source_status migration_path
```

### R1 expected result and stop boundary

Expected first marker:

```text
P2_REMEDIATION_SOURCE_PRECHECK_PASS
```

The listed candidate lines are source metadata only. They do not authorize execution. The Founder
reported `P2_REMEDIATION_SOURCE_PRECHECK_PASS`. The only production-executor candidates returned
were checked-in `package.json` command `db:migrate` → `tsx pipeline/migrate.ts` and a manual
GitHub deployment workflow. GitHub Actions is not an execution candidate under the existing A3 CI
exception; `pipeline/migrate.ts` is the only candidate that may be assessed as a Founder-local
executor. Its tracked source must be read before any invocation.

### R1.1 — `pipeline/migrate.ts` tracked-source discovery (authorized, no mutation)

Run only in the same clean, confirmed `academy-platform` checkout from R1:

```zsh
git show --no-ext-diff HEAD:pipeline/migrate.ts | sed -n '1,360p'
printf '%s\n' 'P2_REMEDIATION_PIPELINE_SOURCE_CAPTURED'
git show --no-ext-diff HEAD:.github/workflows/platform-deploy.yml | sed -n '1,260p'
printf '%s\n' 'P2_REMEDIATION_WORKFLOW_SOURCE_CAPTURED'
```

This reads tracked source only. It does not invoke `npm`, `tsx`, a migration runner, a database
connection, a secret, or GitHub Actions.

### R1.1 outcome — candidate executors rejected

The Founder supplied the tracked source. It establishes both candidates are prohibited:

- `pipeline/migrate.ts` unconditionally drops and recreates the entire `public` schema, runs every
  SQL migration alphabetically, and applies broad grants. **Never run `npm run db:migrate` against
  Aurora or any production-like target.**
- `.github/workflows/platform-deploy.yml` uses Supabase Secrets, the Supabase CLI, `supabase link`,
  and `supabase db push`. Supabase is not the active production runtime, and A3 does not permit
  GitHub Actions deployment/secrets/database access. **Never dispatch this workflow.**

No approved Aurora/RDS migration executor exists in the confirmed source. The executor discovery
stage stopped safely; no command was run beyond tracked-source display.

### R1.2 — exact target-migration source discovery (authorized, no mutation)

Read only the locked target migration and source references to its version. Run in the same clean,
confirmed `academy-platform` checkout:

```zsh
git show --no-ext-diff HEAD:supabase/migrations/20261116000000_harden_fde_activity_evidence.sql | sed -n '1,420p'
printf '%s\n' 'P2_REMEDIATION_TARGET_MIGRATION_SOURCE_CAPTURED'
git grep -n '20261116000000\|harden_fde_activity_evidence' -- . ':!node_modules' 2>/dev/null | head -n 120
printf '%s\n' 'P2_REMEDIATION_TARGET_MIGRATION_REFERENCES_CAPTURED'
```

This reads tracked source only. It does not run SQL, invoke a migration tool, access a database,
read a secret, or change a file.

### R1.2 partial outcome and follow-on discovery (authorized, no mutation)

The Founder supplied the first target-migration source segment. It confirms the migration itself is
transactional, append-only/fail-closed, and declares direct `psql -v ON_ERROR_STOP=1 -f` as its
application method. It also confirms it changes FDE lesson metadata and the activity-submission
schema/function/trigger; it is therefore a live mutation, not a read-only repair.

The captured segment did not include the target migration's complete tail, guarded rollback, or
verification script. The direct `psql` command may also require explicit migration-ledger handling;
that cannot be inferred. Before designing an executor, complete these two bounded discoveries:

**A. Same clean `academy-platform` checkout — tracked source only:**

```zsh
git show --no-ext-diff HEAD:supabase/migrations/20261116000000_harden_fde_activity_evidence.sql | sed -n '421,900p'
printf '%s\n' 'P2_REMEDIATION_TARGET_MIGRATION_TAIL_CAPTURED'
git show --no-ext-diff HEAD:supabase/rollbacks/20261116000000_harden_fde_activity_evidence.sql | sed -n '1,420p'
printf '%s\n' 'P2_REMEDIATION_TARGET_ROLLBACK_SOURCE_CAPTURED'
git show --no-ext-diff HEAD:supabase/tests/20261116000000_harden_fde_activity_evidence.sql | sed -n '1,420p'
printf '%s\n' 'P2_REMEDIATION_TARGET_TEST_SOURCE_CAPTURED'
```

**B. Existing authenticated `academy_production` `psql` terminal — read-only ledger metadata only:**

```sql
BEGIN TRANSACTION READ ONLY; SELECT current_database() AS current_database, current_setting('transaction_read_only') AS transaction_read_only; SELECT column_name, data_type, is_nullable, column_default FROM information_schema.columns WHERE table_schema = 'supabase_migrations' AND table_name = 'schema_migrations' ORDER BY ordinal_position; ROLLBACK;
```

The psql query neither reads ledger rows nor application data. It determines only which column
shape an eventual executor must use to record a successfully applied migration.

### R1.2 outcome and R1.3 ledger-record-shape discovery (authorized, read-only)

The Founder supplied the remaining source and ledger column output. It establishes:

- the exact forward migration ends in `COMMIT;` after strict postconditions;
- the rollback companion is transaction-scoped and guarded: it aborts instead of destroying
  hardened evidence once any durable `activity_id` exists;
- the provided test script is explicitly disposable/local-only and creates fixture users and
  activity submissions, so it is prohibited on Aurora production; and
- the live ledger columns are `version` (required), `statements`, `name`, `created_by`,
  `idempotency_key`, and `rollback` (the latter five nullable).

An atomic executor must append the migration ledger record **before the source migration's final
commit**, rather than apply the source file then separately attempt ledger recording. To encode the
row consistently with the live ledger, read only a small non-application sample of existing ledger
metadata. In the existing authenticated `academy_production` `psql` terminal, run:

```sql
BEGIN TRANSACTION READ ONLY; SELECT current_database() AS current_database, current_setting('transaction_read_only') AS transaction_read_only; SELECT version, name, created_by, cardinality(statements) AS statement_count, (idempotency_key IS NULL) AS idempotency_key_is_null, cardinality(rollback) AS rollback_count FROM supabase_migrations.schema_migrations ORDER BY version DESC LIMIT 5; ROLLBACK;
```

This reads five migration-ledger metadata rows only. It does not return statement text, a
credential, learner/application data, or any source/runtime secret. No mutation is permitted in
R1.3.

## 3. Stage R2 — executor-specific migration plan (prepared after R1.3)

Arena identifies one official, committed Aurora/RDS-compatible executor from the R1 output and
adds its exact command to this packet. The plan must state:

1. the invocation directory and immutable source head;
2. zero-secret credential handling (private Founder entry only if the executor prompts);
3. the target migration/version and expected prior ledger count `0`;
4. preconditions that halt without changing the target on mismatch;
5. expected migration ledger/function/trigger/constraint/RLS/aggregate postconditions;
6. a bounded rollback or explicit irreversible-stop boundary; and
7. the exact post-apply read-only P2 catalog audit command.

No raw `psql` schema editing, ad hoc `CREATE FUNCTION`, direct `supabase` access, deployment, or
alternative target is permitted.

## 4. Stage R3 — actual live mutation (Founder decision point)

The exact Stage R2 command applies a live schema migration and is therefore an irreversible
production mutation. Under Amendment A6, this is the single next point at which the Founder is
asked to confirm execution. There is no per-line, per-packet, or terminal-close approval burden in
R1/R2 or the post-apply validation sequence.

## 5. Current disposition

```text
P2_SOURCE_CONTRACT: PASS
P2_LIVE_HARDENING: NOT APPLIED
P2_REMEDIATION: FORWARD/ROLLBACK SOURCE CONFIRMED / READ-ONLY LEDGER RECORD-SHAPE DISCOVERY ACTIVE
P2_PRODUCTION_EVIDENCE: BLOCKED
G1: BLOCKED
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Initial staged remediation packet after live read-only evidence proved the target hardening migration/function/trigger absent. R1 is source-only; R3 requires one Founder confirmation at the real migration mutation point. |
| v1.0 | 2026-11-13 | R1 passed exact-source/hash validation. Candidate discovery found `db:migrate` → `pipeline/migrate.ts`; R1.1 reads its tracked source and the workflow only before executor selection. |
| v1.0 | 2026-11-13 | R1.1 source evidence rejected both candidates: `db:migrate` resets the full `public` schema and workflow uses prohibited Supabase deployment. R1.2 target-migration source discovery is active. |
| v1.0 | 2026-11-13 | Partial R1.2 source confirms the exact migration is transactional and direct-psql-oriented. Full migration tail, guarded rollback/test source, and read-only live ledger column metadata remain required before executor design. |
| v1.0 | 2026-11-13 | Full forward/rollback source and ledger columns confirmed. Production test script is excluded because it creates disposable fixtures. R1.3 reads only five ledger metadata rows to encode an atomic ledger record consistently. |
