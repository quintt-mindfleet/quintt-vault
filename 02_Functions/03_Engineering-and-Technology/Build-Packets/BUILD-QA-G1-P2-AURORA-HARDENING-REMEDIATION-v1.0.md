---
title: "BUILD-QA-G1-P2 — Aurora FDE hardening remediation"
type: build-packet
status: pass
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
  - "[[RESULTS-QA-G1-P2-AURORA-HARDENING-REMEDIATION-2026-11-13-v1.0]]"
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
credential, learner/application data, or any source/runtime secret.

### R1.3 outcome

The Founder measured five current ledger metadata rows. They use a populated `version` and `name`,
with `created_by`, `statements`, `idempotency_key`, and `rollback` unset/null. The bounded executor
therefore inserts only:

```text
version = 20261116000000
name    = harden_fde_activity_evidence
```

inside the exact migration transaction before its final commit. No mutation occurred during R1.3.

## 3. Stage R2 — bounded atomic Aurora executor

The executor runs only from the same clean `academy-platform` checkout at the locked SHA. It does
not alter repository files. A temporary SQL file is generated from the exact SHA-256-verified
migration source. The generator refuses to continue unless the source has exactly the expected
opening transaction and final `COMMIT;`.

Immediately after `BEGIN;`, the generated SQL asserts that it is in `academy_production` and that
migration-ledger version `20261116000000` has count zero. Immediately before the exact migration's
final commit, it inserts the two-column ledger record above. Therefore source changes, ledger
recording, strict source postconditions, and commit share one transaction: any error makes `psql`
exit nonzero and PostgreSQL rolls back the uncommitted transaction.

**Machine / terminal:** Founder Mac, a new terminal or the existing clean `academy-platform`
terminal. Existing SSH-forward and `psql` terminals remain open.

**Directory:**

```text
/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform
```

**Private credential handling:** `psql` may prompt once. The Founder enters the already-held
current password privately; no password is passed as an argument, written to a file, or shown in
output.

**Mutation command:** The command is presented in §4. Pasting it is the Founder's single live
mutation confirmation under Amendment A6; no additional chat approval is required.

### R2 expected postconditions

A zero exit/`PASS` means the source migration's own strict preconditions and postconditions passed,
and one ledger row was inserted atomically. It does not itself complete P2: the next automatic step
is the existing post-apply read-only P2 catalog/aggregate audit. The production test SQL remains
prohibited because it inserts fixture users/submissions, even though it rolls back.

### R2 failure / rollback boundary

- Before commit: a `psql` error results in a nonzero exit and the open transaction rolls back;
  do not rerun or intervene manually.
- After a committed pass: use only the reviewed guarded rollback companion, and only through a
  separate Founder terminal decision if its documented no-hardened-evidence preconditions hold.
  No old-secret configuration restore, raw `CREATE`/`ALTER`, or ad hoc data repair is permitted.

## 4. Stage R3 — exact live mutation command

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

migration_path='supabase/migrations/20261116000000_harden_fde_activity_evidence.sql'
expected_sha='e9a0605256513c5e3649c6ba195eae017545350159f267321b4009e6b3ab66b2'
executor_py="$(mktemp "${TMPDIR:-/tmp}/qa-p2-atomic-executor.XXXXXX.py")"
executor_sql="$(mktemp "${TMPDIR:-/tmp}/qa-p2-atomic-migration.XXXXXX.sql")"

cleanup_p2_executor() {
  rm -f "$executor_py" "$executor_sql"
}
trap cleanup_p2_executor EXIT

cat > "$executor_py" <<'PY'
import hashlib
import os
import pathlib
import re
import sys

source_path = pathlib.Path(sys.argv[1])
out_path = pathlib.Path(sys.argv[2])
expected_sha = sys.argv[3]
source_bytes = source_path.read_bytes()
actual_sha = hashlib.sha256(source_bytes).hexdigest()
if actual_sha != expected_sha:
    raise SystemExit('P2_REMEDIATION_SOURCE_HASH_STOP')

source = source_bytes.decode('utf-8')
begin_matches = list(re.finditer(r'(?m)^BEGIN;[ \t]*(?:\n|$)', source))
commit_matches = list(re.finditer(r'(?m)^COMMIT;[ \t]*(?:\n|$)', source))
if len(begin_matches) != 1 or len(commit_matches) != 1:
    raise SystemExit('P2_REMEDIATION_TRANSACTION_SHAPE_STOP')

begin = begin_matches[0]
commit = commit_matches[0]
if commit.start() <= begin.end() or source[commit.end():].strip():
    raise SystemExit('P2_REMEDIATION_TRANSACTION_SHAPE_STOP')

preflight = """
DO $p2_executor$
BEGIN
  IF current_database() <> 'academy_production' THEN
    RAISE EXCEPTION 'p2 executor: wrong database %', current_database();
  END IF;
  IF (SELECT count(*) FROM supabase_migrations.schema_migrations
      WHERE version = '20261116000000') <> 0 THEN
    RAISE EXCEPTION 'p2 executor: migration ledger version 20261116000000 is not zero';
  END IF;
END
$p2_executor$;
"""
ledger = """
INSERT INTO supabase_migrations.schema_migrations (version, name)
VALUES ('20261116000000', 'harden_fde_activity_evidence');
COMMIT;
"""
rendered = source[:begin.end()] + preflight + source[begin.end():commit.start()] + ledger
fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
with os.fdopen(fd, 'w', encoding='utf-8') as target:
    target.write(rendered)
print('P2_REMEDIATION_ATOMIC_SQL_READY')
PY

if [ "$(git rev-parse HEAD 2>/dev/null)" = 'd94db1163126ba3264be053defe405b1e4b72519' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ] \
  && [ -f "$migration_path" ]; then
  python3 "$executor_py" "$migration_path" "$executor_sql" "$expected_sha"
  generator_rc=$?
else
  generator_rc=1
fi

if [ "$generator_rc" -eq 0 ]; then
  psql "service=quintt-academy-prod-writer dbname=academy_production" -X -v ON_ERROR_STOP=1 -f "$executor_sql"
  apply_rc=$?
else
  apply_rc=1
fi

if [ "$apply_rc" -eq 0 ]; then
  print -r -- 'P2_REMEDIATION_APPLY_PASS'
else
  print -r -- 'P2_REMEDIATION_APPLY_STOP'
fi

unset migration_path expected_sha executor_py executor_sql generator_rc apply_rc
```

**Expected:** `psql` prompts privately if needed, executes one transaction, and ends with:

```text
P2_REMEDIATION_APPLY_PASS
```

**Stop:** on `P2_REMEDIATION_SOURCE_HASH_STOP`, `P2_REMEDIATION_TRANSACTION_SHAPE_STOP`, any
`psql` error, or `P2_REMEDIATION_APPLY_STOP`, do not retry, run raw SQL, use the rollback, deploy,
or change a credential. Return only the safe marker/error class. If `PASS`, proceed immediately to
the read-only post-apply P2 catalog/aggregate audit.

### R3 outcome — transaction aborted; source-compatibility stop

The Founder ran the exact R3 command once. The generator passed and emitted
`P2_REMEDIATION_ATOMIC_SQL_READY`. `psql` then began the transaction and reached only the early
source preconditions (`BEGIN`, three `DO` blocks, and `CREATE TABLE`) before PostgreSQL rejected
source line 150 with:

```text
ERROR: invalid input syntax for type integer: "id"
```

No `COMMIT` or `P2_REMEDIATION_APPLY_PASS` marker occurred; the client returned
`P2_REMEDIATION_APPLY_STOP`. The R3 command must not be rerun. Because the error occurred inside
the explicit transaction and `psql` terminated with `ON_ERROR_STOP`, the uncommitted work is
expected to have been rolled back on session close. That expected rollback must be proven with the
specific read-only artifact check below before any source correction is considered.

### R1.4 — post-stop artifact check and exact-source diagnosis (authorized, read-only/source-only)

**A. Existing authenticated `academy_production` `psql` terminal — purpose:** prove only that this
failed transaction left no target ledger record or P2-owned schema artifact. It reads no learner or
application rows and changes nothing.

```sql
BEGIN TRANSACTION READ ONLY; SELECT current_database() AS current_database, current_setting('transaction_read_only') AS transaction_read_only; SELECT (SELECT count(*) FROM supabase_migrations.schema_migrations WHERE version = '20261116000000') AS target_ledger_rows, EXISTS (SELECT 1 FROM information_schema.columns WHERE table_schema = 'public' AND table_name = 'activity_submissions' AND column_name = 'activity_id') AS activity_id_column_present, EXISTS (SELECT 1 FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace WHERE n.nspname = 'public' AND p.proname = 'activity_submissions_fde_enforce' AND p.pronargs = 0) AS fde_function_present, EXISTS (SELECT 1 FROM pg_trigger WHERE tgname = 'activity_submissions_fde_enforce_trg' AND tgrelid = 'public.activity_submissions'::regclass AND NOT tgisinternal) AS fde_trigger_present; ROLLBACK;
```

**Expected:** `academy_production`, `on`, target ledger rows `0`, and all three artifact flags
`f`. **Stop:** any other result is evidence of an unexpected partial state; do not correct source,
retry, roll back, or run any mutation.

**B. Same clean `academy-platform` checkout — purpose:** capture only the exact failing tracked
source context and its parse-sensitive expression. This reads the immutable checked-in file; it does
not access a database or alter source.

```zsh
git show --no-ext-diff HEAD:supabase/migrations/20261116000000_harden_fde_activity_evidence.sql | sed -n '136,164p'
printf '%s\n' 'P2_REMEDIATION_R3_FAILURE_SOURCE_CONTEXT_CAPTURED'
```

**Expected:** lines containing the expression reported by PostgreSQL. **Stop:** if the displayed
content does not correspond to the reported line/context, do not infer a patch or use a temporary
source rewrite. A source correction must be separately reviewed, committed in `academy-platform`,
re-hashed, and receive a new live-mutation decision.

### R1.4 outcome and R1.5 exact-expression discovery (authorized, source-only)

The Founder-provided output proves the failed transaction left the expected pre-migration state:
`academy_production` and `transaction_read_only = on`, target ledger rows `0`, and each of
`activity_id` column, zero-argument enforcement function, and enforcement trigger remains absent.
No partial R3 artifact exists; rollback is proven.

The supplied `sed` context begins at the early FDE pre-state capture and does not include the
parse-sensitive expression reported by PostgreSQL. This is consistent with the combined temporary
executor acquiring extra lines before the source, but it is insufficient to prescribe a correction.
Read only the exact candidate expressions from the immutable target source:

**Machine / terminal:** Founder Mac, existing clean `academy-platform` terminal.

```zsh
git grep -n -E "md5\\(|self_paced_activities| - 'id'" -- supabase/migrations/20261116000000_harden_fde_activity_evidence.sql
printf '%s\n' 'P2_REMEDIATION_R3_EXACT_EXPRESSION_DISCOVERY_CAPTURED'
```

**Purpose:** locate only the checked-in expression that PostgreSQL rejected. **Expected:**
line-numbered source references; no database connection or write occurs. **Stop:** if no line
combines the activity JSON with `- 'id'`, do not design a patch from the error excerpt; return the
source-only output for a narrower inspection. No source edit, temporary rewrite, executor rerun,
or production mutation is authorized in R1.5.

### R1.5 outcome and R1.6 complete-artifact source sweep (authorized, source-only)

R1.5 identifies the source defect exactly at forward-migration lines 131 and 400:

```sql
md5((l.frontmatter->'self_paced_activities'->0 - 'id')::text)
```

PostgreSQL interpreted the unparenthesized operator chain as an integer subtraction attempt on the
`0` array index, producing the observed `invalid input syntax for type integer: "id"`. The required
source correction is to make both operand types and grouping explicit:

```sql
md5(((l.frontmatter->'self_paced_activities'->0) - 'id'::text)::text)
```

This is a source bug, not an Aurora data/state mismatch. It must be fixed in the tracked Platform
source before a new executor is considered. The reviewed rollback companion previously displayed
one analogous JSON-object key-removal expression; all three packet artifacts must now be swept so
the correction is complete and mechanically bounded.

**Machine / terminal:** Founder Mac, existing clean `academy-platform` terminal.

```zsh
git grep -n -C 2 -F -- "- 'id'" -- \
  supabase/migrations/20261116000000_harden_fde_activity_evidence.sql \
  supabase/rollbacks/20261116000000_harden_fde_activity_evidence.sql \
  supabase/tests/20261116000000_harden_fde_activity_evidence.sql
printf '%s\n' 'P2_REMEDIATION_R16_ALL_ARTIFACT_KEY_REMOVAL_SWEEP_CAPTURED'
```

**Purpose:** enumerate only tracked key-removal expressions in the forward migration, rollback,
and test artifacts. **Expected:** source-only contexts. **Stop:** do not edit anything yet. If any
additional unparenthesized activity-object key-removal expression appears, it must join the same
reviewed correction; if none appears outside the two forward lines and known rollback expression,
return the capture so the exact one-file/companion patch and validation can be prepared. No
database connection, source mutation, executor rerun, or production action is authorized in R1.6.

### R1.6 outcome and R1.7 bounded Platform source correction (authorized, no database access)

The three-artifact sweep confirmed exactly three affected expressions and no test-artifact instance:

1. forward migration line 131 — pre-state activity hash;
2. forward migration line 400 — postcondition activity hash; and
3. rollback line 117 — deterministic-id key removal.

The bounded correction changes only precedence/type disambiguation. It makes no logical, corpus,
frontmatter, schema, function, trigger, migration-version, or runtime configuration change:

```diff
- md5((l.frontmatter->'self_paced_activities'->0 - 'id')::text)
+ md5(((l.frontmatter->'self_paced_activities'->0) - 'id'::text)::text)

- l.frontmatter->'self_paced_activities'->0 - 'id'
+ (l.frontmatter->'self_paced_activities'->0) - 'id'::text
```

**Machine / terminal:** Founder Mac, existing clean `academy-platform` terminal.

**Purpose:** apply only the three tracked source replacements to the clean locked checkout and
render the exact diff for review. It does not open `psql`, access any database or secret, run a
migration, call Supabase, deploy, or commit.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

forward='supabase/migrations/20261116000000_harden_fde_activity_evidence.sql'
rollback='supabase/rollbacks/20261116000000_harden_fde_activity_evidence.sql'

if [ "$(git rev-parse HEAD 2>/dev/null)" = 'd94db1163126ba3264be053defe405b1e4b72519' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ] \
  && [ -f "$forward" ] \
  && [ -f "$rollback" ]; then
  source_edit_marker="$(python3 - "$forward" "$rollback" <<'PY'
from pathlib import Path
import sys

forward = Path(sys.argv[1])
rollback = Path(sys.argv[2])
forward_old = "md5((l.frontmatter->'self_paced_activities'->0 - 'id')::text)"
forward_new = "md5(((l.frontmatter->'self_paced_activities'->0) - 'id'::text)::text)"
rollback_old = "l.frontmatter->'self_paced_activities'->0 - 'id'"
rollback_new = "(l.frontmatter->'self_paced_activities'->0) - 'id'::text"

forward_text = forward.read_text(encoding='utf-8')
rollback_text = rollback.read_text(encoding='utf-8')
if forward_text.count(forward_old) != 2 or rollback_text.count(rollback_old) != 1:
    print('P2_REMEDIATION_SOURCE_CORRECTION_STOP')
elif forward_new in forward_text or rollback_new in rollback_text:
    print('P2_REMEDIATION_SOURCE_CORRECTION_STOP')
else:
    forward.write_text(forward_text.replace(forward_old, forward_new), encoding='utf-8')
    rollback.write_text(rollback_text.replace(rollback_old, rollback_new), encoding='utf-8')
    print('P2_REMEDIATION_SOURCE_CORRECTION_LOCAL_PASS')
PY
)"
else
  source_edit_marker='P2_REMEDIATION_SOURCE_CORRECTION_STOP'
fi

printf '%s\n' "$source_edit_marker"

if [ "$source_edit_marker" = 'P2_REMEDIATION_SOURCE_CORRECTION_LOCAL_PASS' ]; then
  git diff --check
  diff_check_rc=$?
  git diff --quiet -- "$forward" "$rollback"
  diff_rc=$?
  changed_lines="$(git diff -- "$forward" "$rollback" | grep -Ec '^[+-][^-+]')"
else
  diff_check_rc=1
  diff_rc=0
  changed_lines=0
fi

if [ "$diff_check_rc" -eq 0 ] \
  && [ "$diff_rc" -eq 1 ] \
  && [ "$changed_lines" = '6' ]; then
  git diff -- "$forward" "$rollback"
  shasum -a 256 "$forward" "$rollback"
  printf '%s\n' 'P2_REMEDIATION_SOURCE_CORRECTION_REVIEW_READY'
else
  printf '%s\n' 'P2_REMEDIATION_SOURCE_CORRECTION_STOP'
fi

unset forward rollback source_edit_marker diff_check_rc diff_rc changed_lines
```

**Expected:** exactly the three intended source-line replacements, two changed files, clean
whitespace check, two new SHA-256 values, and:

```text
P2_REMEDIATION_SOURCE_CORRECTION_REVIEW_READY
```

**Stop:** on either `P2_REMEDIATION_SOURCE_CORRECTION_STOP` marker, do not modify files further,
commit, run a migration, or access Aurora. Return the marker plus the safe `git diff` summary only.
On `REVIEW_READY`, return the displayed diff and hashes. Arena reviews those exact bytes before the
Founder commits the source correction; no live mutation follows automatically from this local edit.

### R1.7 outcome and R1.8 Platform source commit (authorized, source only)

The Founder returned `P2_REMEDIATION_SOURCE_CORRECTION_REVIEW_READY`. Review passes exactly:

- only the two intended forward-migration expressions changed, from an ambiguous JSON operator
  chain to explicit JSONB-minus-text grouping;
- only the one intended guarded-rollback expression changed identically;
- no test file changed; and
- fresh SHA-256 values are forward migration
  `b6105173f1f12f691b0d81aea4cafd399b962722067cb739f2a4792d3e10b8ae` and rollback
  `5bf9976c03e5c5712b099645bee4054c0e6956738d2ad815bd036fd3770e75a7`.

The local source correction is approved for a bounded Platform commit. This commits only the already
reviewed local diff; it does not push, run a test environment, access a database/secret, or perform
a deployment.

**Machine / terminal:** Founder Mac, same `academy-platform` terminal containing the reviewed local
diff.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

forward='supabase/migrations/20261116000000_harden_fde_activity_evidence.sql'
rollback='supabase/rollbacks/20261116000000_harden_fde_activity_evidence.sql'
expected_forward_sha='b6105173f1f12f691b0d81aea4cafd399b962722067cb739f2a4792d3e10b8ae'
expected_rollback_sha='5bf9976c03e5c5712b099645bee4054c0e6956738d2ad815bd036fd3770e75a7'

commit_preflight="$(python3 - "$forward" "$rollback" "$expected_forward_sha" "$expected_rollback_sha" <<'PY'
from pathlib import Path
import hashlib
import subprocess
import sys

forward = Path(sys.argv[1])
rollback = Path(sys.argv[2])
expected_forward_sha = sys.argv[3]
expected_rollback_sha = sys.argv[4]
base = 'd94db1163126ba3264be053defe405b1e4b72519'
forward_old = "md5((l.frontmatter->'self_paced_activities'->0 - 'id')::text)"
forward_new = "md5(((l.frontmatter->'self_paced_activities'->0) - 'id'::text)::text)"
rollback_old = "l.frontmatter->'self_paced_activities'->0 - 'id'"
rollback_new = "(l.frontmatter->'self_paced_activities'->0) - 'id'::text"

head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
status = subprocess.check_output(['git', 'status', '--porcelain=v1'], text=True).splitlines()
numstat = subprocess.check_output(['git', 'diff', '--numstat', '--', str(forward), str(rollback)], text=True).splitlines()
check = subprocess.run(['git', 'diff', '--check'], text=True, capture_output=True)
expected_status = {f' M {forward}', f' M {rollback}'}
expected_numstat = {f'2\t2\t{forward}', f'1\t1\t{rollback}'}

ok = (
    head == base
    and set(status) == expected_status and len(status) == 2
    and set(numstat) == expected_numstat and len(numstat) == 2
    and check.returncode == 0
    and hashlib.sha256(forward.read_bytes()).hexdigest() == expected_forward_sha
    and hashlib.sha256(rollback.read_bytes()).hexdigest() == expected_rollback_sha
    and forward.read_text(encoding='utf-8').count(forward_old) == 0
    and forward.read_text(encoding='utf-8').count(forward_new) == 2
    and rollback.read_text(encoding='utf-8').count(rollback_old) == 0
    and rollback.read_text(encoding='utf-8').count(rollback_new) == 1
)
print('P2_REMEDIATION_SOURCE_COMMIT_PREFLIGHT_PASS' if ok else 'P2_REMEDIATION_SOURCE_COMMIT_STOP')
PY
)"
printf '%s\n' "$commit_preflight"

if [ "$commit_preflight" = 'P2_REMEDIATION_SOURCE_COMMIT_PREFLIGHT_PASS' ]; then
  git add -- "$forward" "$rollback"
  git commit -m 'fix(db): disambiguate FDE activity JSON removal'
  commit_rc=$?
else
  commit_rc=1
fi

if [ "$commit_rc" -eq 0 ] && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git rev-parse HEAD
  git show --stat --oneline --summary HEAD
  shasum -a 256 "$forward" "$rollback"
  printf '%s\n' 'P2_REMEDIATION_PLATFORM_SOURCE_COMMIT_PASS'
else
  printf '%s\n' 'P2_REMEDIATION_PLATFORM_SOURCE_COMMIT_STOP'
fi

unset forward rollback expected_forward_sha expected_rollback_sha commit_preflight commit_rc
```

**Expected:** a source-only commit changing exactly the reviewed two files, a clean local checkout,
the retained two reviewed file hashes, and:

```text
P2_REMEDIATION_PLATFORM_SOURCE_COMMIT_PASS
```

**Stop:** if either commit marker is `STOP`, do not amend/retry the commit, push, run any test
against Aurora, or run a migration. Return only the marker and safe Git summary. On `PASS`, return
the new commit ID and summary. A later source-only push and a disposable-environment syntax test
remain separately gated; this commit does not authorize another live migration attempt.

### R1.8 outcome and R1.9 source-only remote publication (authorized, no production access)

The Founder reported `P2_REMEDIATION_PLATFORM_SOURCE_COMMIT_PASS`. The reviewed correction is now
committed locally as Platform `main` commit `33794c9f3984236b8e6b2ce75f5634ac81bfd44f`, with the
expected two files, `3 insertions(+), 3 deletions(-)`, a clean post-commit checkout, and the reviewed
forward/rollback hashes retained. No database connection, test, deployment, or live migration was
performed.

Publish that one local source commit to the existing Platform `main` remote, then read the remote
head back. This is a Git source-control operation only; it does not dispatch a workflow or deploy.

**Machine / terminal:** Founder Mac, same clean `academy-platform` terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

expected_commit='33794c9f3984236b8e6b2ce75f5634ac81bfd44f'
expected_parent='d94db1163126ba3264be053defe405b1e4b72519'
forward='supabase/migrations/20261116000000_harden_fde_activity_evidence.sql'
rollback='supabase/rollbacks/20261116000000_harden_fde_activity_evidence.sql'
expected_forward_sha='b6105173f1f12f691b0d81aea4cafd399b962722067cb739f2a4792d3e10b8ae'
expected_rollback_sha='5bf9976c03e5c5712b099645bee4054c0e6956738d2ad815bd036fd3770e75a7'

if [ "$(git rev-parse HEAD 2>/dev/null)" = "$expected_commit" ] \
  && [ "$(git rev-parse HEAD^ 2>/dev/null)" = "$expected_parent" ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ] \
  && [ "$(shasum -a 256 "$forward" | awk '{print $1}')" = "$expected_forward_sha" ] \
  && [ "$(shasum -a 256 "$rollback" | awk '{print $1}')" = "$expected_rollback_sha" ]; then
  git push origin main
  push_rc=$?
else
  push_rc=1
fi

if [ "$push_rc" -eq 0 ]; then
  remote_main="$(git ls-remote origin refs/heads/main | awk '{print $1}')"
else
  remote_main=''
fi

if [ "$remote_main" = "$expected_commit" ]; then
  printf '%s\n' 'P2_REMEDIATION_PLATFORM_SOURCE_PUSH_PASS'
else
  printf '%s\n' 'P2_REMEDIATION_PLATFORM_SOURCE_PUSH_STOP'
fi

unset expected_commit expected_parent forward rollback expected_forward_sha expected_rollback_sha push_rc remote_main
```

**Expected:** a normal Git push followed by:

```text
P2_REMEDIATION_PLATFORM_SOURCE_PUSH_PASS
```

**Stop:** on `P2_REMEDIATION_PLATFORM_SOURCE_PUSH_STOP`, do not force-push, rebase, amend, run a
workflow, access Aurora, or run a migration. Return the safe Git push result and marker. On `PASS`,
the next work is a disposable, non-Aurora source validation plan; publication does not authorize a
new live migration attempt.

### R1.9 outcome and R1.9a direct remote-head diagnostic (authorized, read-only)

The Founder push output reports a successful ordinary source push:

```text
d94db11..33794c9  main -> main
```

but the wrapper returned `P2_REMEDIATION_PLATFORM_SOURCE_PUSH_STOP` because its remote-head
comparison did not resolve to the expected full ID. The push output is strong publication evidence,
but the marker means publication is not recorded as verified until the exact remote ref is displayed.
No force-push, rebase, amend, workflow, database action, deployment, or migration occurred.

**Machine / terminal:** Founder Mac, same clean `academy-platform` terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'
printf 'P2_REMEDIATION_LOCAL_HEAD='
git rev-parse HEAD
printf 'P2_REMEDIATION_REMOTE_MAIN='
git ls-remote origin refs/heads/main
printf '%s\n' 'P2_REMEDIATION_PLATFORM_SOURCE_REMOTE_HEAD_CAPTURED'
```

**Purpose:** display only the local commit and remote `main` ref. It makes no Git or database
mutation. **Expected:** both report `33794c9f3984236b8e6b2ce75f5634ac81bfd44f`. **Stop:** if
there is any difference or missing ref, do not retry the push, force-push, modify source, or begin
any database/test action; return the capture only.

### R1.9a outcome and R1.10 disposable PostgreSQL parser validation (authorized, local only)

R1.9a proves that local `HEAD` and remote `refs/heads/main` both equal
`33794c9f3984236b8e6b2ce75f5634ac81bfd44f`. A separate remote
`refs/original/refs/heads/main` was also displayed. That extra historical ref explains the wrapper's
non-unique `ls-remote` comparison; it is not a remote-main mismatch. Source publication is verified.

The complete corrected migration cannot be applied to Aurora, staging, Supabase cloud, or an
unspecified local database for validation. Instead, R1.10 starts a temporary, unnetworked local
PostgreSQL 17 container only if the public `postgres:17` image is already present. It uses no
credential, host-port publication, persistent volume, application data, source mutation, or
migration file. The one SQL probe parses and evaluates the exact corrected JSONB-minus-text/`md5`
shape and guarded-rollback key-removal shape against a synthetic JSON object. The container is
removed in all outcomes.

**Machine / terminal:** Founder Mac, same clean `academy-platform` terminal. The command performs
no action if Docker or the pre-existing `postgres:17` image is unavailable.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

expected_commit='33794c9f3984236b8e6b2ce75f5634ac81bfd44f'
forward='supabase/migrations/20261116000000_harden_fde_activity_evidence.sql'
rollback='supabase/rollbacks/20261116000000_harden_fde_activity_evidence.sql'
expected_forward_sha='b6105173f1f12f691b0d81aea4cafd399b962722067cb739f2a4792d3e10b8ae'
expected_rollback_sha='5bf9976c03e5c5712b099645bee4054c0e6956738d2ad815bd036fd3770e75a7'
container_name="qa-p2-parser-$$"

validation_preflight="$(python3 - "$forward" "$rollback" "$expected_commit" "$expected_forward_sha" "$expected_rollback_sha" <<'PY'
from pathlib import Path
import hashlib
import subprocess
import sys

forward = Path(sys.argv[1])
rollback = Path(sys.argv[2])
expected_commit, expected_forward_sha, expected_rollback_sha = sys.argv[3:]
forward_new = "md5(((l.frontmatter->'self_paced_activities'->0) - 'id'::text)::text)"
rollback_new = "(l.frontmatter->'self_paced_activities'->0) - 'id'::text"

head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
status = subprocess.check_output(['git', 'status', '--porcelain=v1'], text=True).strip()
remote_lines = subprocess.check_output(['git', 'ls-remote', 'origin'], text=True).splitlines()
remote_main = [line.split()[0] for line in remote_lines if len(line.split()) == 2 and line.split()[1] == 'refs/heads/main']
ok = (
    head == expected_commit and not status and remote_main == [expected_commit]
    and hashlib.sha256(forward.read_bytes()).hexdigest() == expected_forward_sha
    and hashlib.sha256(rollback.read_bytes()).hexdigest() == expected_rollback_sha
    and forward.read_text(encoding='utf-8').count(forward_new) == 2
    and rollback.read_text(encoding='utf-8').count(rollback_new) == 1
)
print('P2_REMEDIATION_DISPOSABLE_PARSER_PREFLIGHT_PASS' if ok else 'P2_REMEDIATION_DISPOSABLE_PARSER_STOP')
PY
)"
printf '%s\n' "$validation_preflight"

if [ "$validation_preflight" = 'P2_REMEDIATION_DISPOSABLE_PARSER_PREFLIGHT_PASS' ] \
  && command -v docker >/dev/null 2>&1 \
  && docker info >/dev/null 2>&1 \
  && docker image inspect postgres:17 >/dev/null 2>&1; then
  docker run --rm -d --network none --name "$container_name" -e POSTGRES_HOST_AUTH_METHOD=trust postgres:17 >/dev/null
  docker_start_rc=$?
else
  docker_start_rc=1
fi

ready=0
if [ "$docker_start_rc" -eq 0 ]; then
  for attempt in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do
    if docker exec "$container_name" pg_isready -q -U postgres -d postgres >/dev/null 2>&1; then
      ready=1
      break
    fi
    sleep 1
  done
fi

if [ "$ready" -eq 1 ]; then
  parser_result="$(docker exec -i "$container_name" psql -X -v ON_ERROR_STOP=1 -U postgres -d postgres -At <<'SQL'
WITH probe(frontmatter) AS (
  VALUES ('{"self_paced_activities":[{"id":"fde:F1.1.1:activity:1","type":"reflection","fields":[{"id":"note"}]}]}'::jsonb)
), activity AS (
  SELECT frontmatter->'self_paced_activities'->0 AS value FROM probe
)
SELECT (
  jsonb_typeof((value - 'id'::text)) = 'object'
  AND NOT ((value - 'id'::text) ? 'id')
  AND (value - 'id'::text)->>'type' = 'reflection'
  AND md5((value - 'id'::text)::text) IS NOT NULL
  AND jsonb_array_length(jsonb_build_array(value - 'id'::text)) = 1
) FROM activity;
SQL
)"
  parser_rc=$?
else
  parser_result=''
  parser_rc=1
fi

docker rm -f "$container_name" >/dev/null 2>&1

if [ "$parser_rc" -eq 0 ] && [ "$parser_result" = 't' ]; then
  printf '%s\n' 'P2_REMEDIATION_DISPOSABLE_PARSER_VALIDATION_PASS'
elif [ "$validation_preflight" = 'P2_REMEDIATION_DISPOSABLE_PARSER_PREFLIGHT_PASS' ] \
  && { ! command -v docker >/dev/null 2>&1 || ! docker info >/dev/null 2>&1 || ! docker image inspect postgres:17 >/dev/null 2>&1; }; then
  printf '%s\n' 'P2_REMEDIATION_DISPOSABLE_PARSER_ENVIRONMENT_STOP'
else
  printf '%s\n' 'P2_REMEDIATION_DISPOSABLE_PARSER_STOP'
fi

unset expected_commit forward rollback expected_forward_sha expected_rollback_sha container_name validation_preflight docker_start_rc ready attempt parser_result parser_rc
```

**Expected:** only `P2_REMEDIATION_DISPOSABLE_PARSER_VALIDATION_PASS`. **Environment stop:**
`P2_REMEDIATION_DISPOSABLE_PARSER_ENVIRONMENT_STOP` means no Docker engine or pre-existing image;
it is not a source failure and no image pull or alternative database is allowed. **Stop:** any other
marker means do not rerun, change source, test against Aurora/Supabase/staging, or perform a live
migration. Return only the marker and non-sensitive local tool status.

### R1.10 outcome and R3b corrected atomic Aurora migration (Founder mutation decision)

The Founder reported both disposable parser preflight and validation `PASS`. The corrected JSONB
key-removal/`md5` and rollback key-removal expressions parse and preserve the synthetic activity
object while removing only `id`, under isolated PostgreSQL 17. Along with the source publication,
exact hashes, prior R3 rollback proof, and existing live ledger/function/trigger evidence, all
source/executor preparation is complete.

The following is the new exact live-mutation command. It is a distinct Founder decision because it
runs the corrected source revision. It is the **only** action in this stage that can alter Aurora.
Pasting it is the Founder confirmation under Amendment A6. It regenerates a private temporary SQL
file from the committed corrected source, refuses a wrong/dirty source checkout or source hash,
asserts the database and zero target-ledger count within the same transaction, applies the source,
records the version/name ledger row before the source's final commit, and deletes temporary files.

**Machine / terminal:** Founder Mac, same clean `academy-platform` terminal. Existing SSH-forward
and authenticated `psql` terminals remain open.

**Private credential handling:** `psql` may prompt once. The Founder enters the current password
privately; no password is written, printed, passed as an argument, or recorded.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

migration_path='supabase/migrations/20261116000000_harden_fde_activity_evidence.sql'
expected_head='33794c9f3984236b8e6b2ce75f5634ac81bfd44f'
expected_sha='b6105173f1f12f691b0d81aea4cafd399b962722067cb739f2a4792d3e10b8ae'
executor_py="$(mktemp "${TMPDIR:-/tmp}/qa-p2-corrected-executor.XXXXXX.py")"
executor_sql="$(mktemp "${TMPDIR:-/tmp}/qa-p2-corrected-migration.XXXXXX.sql")"

cleanup_p2_corrected_executor() {
  rm -f "$executor_py" "$executor_sql"
}
trap cleanup_p2_corrected_executor EXIT

cat > "$executor_py" <<'PY'
import hashlib
import os
import pathlib
import re
import sys

source_path = pathlib.Path(sys.argv[1])
out_path = pathlib.Path(sys.argv[2])
expected_sha = sys.argv[3]
source_bytes = source_path.read_bytes()
actual_sha = hashlib.sha256(source_bytes).hexdigest()
marker = ''
if actual_sha != expected_sha:
    marker = 'P2_REMEDIATION_CORRECTED_SOURCE_HASH_STOP'

source = source_bytes.decode('utf-8')
begin_matches = list(re.finditer(r'(?m)^BEGIN;[ \t]*(?:\n|$)', source))
commit_matches = list(re.finditer(r'(?m)^COMMIT;[ \t]*(?:\n|$)', source))
if not marker and (len(begin_matches) != 1 or len(commit_matches) != 1):
    marker = 'P2_REMEDIATION_CORRECTED_TRANSACTION_SHAPE_STOP'

if not marker:
    begin = begin_matches[0]
    commit = commit_matches[0]
    if commit.start() <= begin.end() or source[commit.end():].strip():
        marker = 'P2_REMEDIATION_CORRECTED_TRANSACTION_SHAPE_STOP'

if marker:
    print(marker)
else:
    preflight = """
DO $p2_executor$
BEGIN
  IF current_database() <> 'academy_production' THEN
    RAISE EXCEPTION 'p2 executor: wrong database %', current_database();
  END IF;
  IF (SELECT count(*) FROM supabase_migrations.schema_migrations
      WHERE version = '20261116000000') <> 0 THEN
    RAISE EXCEPTION 'p2 executor: migration ledger version 20261116000000 is not zero';
  END IF;
END
$p2_executor$;
"""
    ledger = """
INSERT INTO supabase_migrations.schema_migrations (version, name)
VALUES ('20261116000000', 'harden_fde_activity_evidence');
COMMIT;
"""
    rendered = source[:begin.end()] + preflight + source[begin.end():commit.start()] + ledger
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8') as target:
        target.write(rendered)
    print('P2_REMEDIATION_CORRECTED_ATOMIC_SQL_READY')
PY

if [ "$(git rev-parse HEAD 2>/dev/null)" = "$expected_head" ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ] \
  && [ -f "$migration_path" ]; then
  generator_marker="$(python3 "$executor_py" "$migration_path" "$executor_sql" "$expected_sha")"
else
  generator_marker='P2_REMEDIATION_CORRECTED_SOURCE_CHECKOUT_STOP'
fi

printf '%s\n' "$generator_marker"

if [ "$generator_marker" = 'P2_REMEDIATION_CORRECTED_ATOMIC_SQL_READY' ]; then
  psql "service=quintt-academy-prod-writer dbname=academy_production" -X -v ON_ERROR_STOP=1 -f "$executor_sql"
  apply_rc=$?
else
  apply_rc=1
fi

if [ "$apply_rc" -eq 0 ]; then
  printf '%s\n' 'P2_REMEDIATION_CORRECTED_APPLY_PASS'
else
  printf '%s\n' 'P2_REMEDIATION_CORRECTED_APPLY_STOP'
fi

unset migration_path expected_head expected_sha executor_py executor_sql generator_marker apply_rc
```

**Expected:** `P2_REMEDIATION_CORRECTED_ATOMIC_SQL_READY`, one private password prompt if needed,
source progress ending in `COMMIT`, then:

```text
P2_REMEDIATION_CORRECTED_APPLY_PASS
```

**Stop:** on a corrected source-hash/transaction-shape `STOP`, any `psql` error, or
`P2_REMEDIATION_CORRECTED_APPLY_STOP`, do not retry, run raw SQL, use rollback, deploy, change a
credential, or inspect data. Return only the marker/error class. On `PASS`, the next automatic step
is the defined transaction-read-only post-apply catalog/ledger audit; no new approval is required.

### R3b outcome and R4 post-apply catalog/ledger audit (automatic, transaction-read-only)

The Founder reported `P2_REMEDIATION_CORRECTED_APPLY_PASS`. PostgreSQL output proves one successful
transaction: the exact source preconditions passed; 36 FDE activities were updated; the new column,
constraint, partial unique index, enforcement function, revoked direct function execute privilege,
and trigger were created; one ledger row was inserted; and the transaction committed. No error,
rollback, deployment, secret exposure, learner-data display, or post-commit rollback action occurred.

R4 now records independent catalog/ledger evidence without reading learner/application rows or
function body text. It runs entirely inside a transaction explicitly declared read-only and rolls
back.

**Machine / terminal:** Founder Mac, existing authenticated `academy_production=>` `psql` terminal.

```sql
BEGIN TRANSACTION READ ONLY; SELECT current_database() AS current_database, current_setting('transaction_read_only') AS transaction_read_only; SELECT version, name, (created_by IS NULL) AS created_by_is_null, (statements IS NULL) AS statements_is_null, (idempotency_key IS NULL) AS idempotency_key_is_null, (rollback IS NULL) AS rollback_is_null FROM supabase_migrations.schema_migrations WHERE version = '20261116000000'; SELECT p.oid::regprocedure AS function_identity, p.pronargs AS argument_count, p.prosecdef AS security_definer, l.lanname AS language, p.provolatile AS volatility, p.proconfig AS function_config, NOT EXISTS (SELECT 1 FROM aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) AS a WHERE a.grantee = 0 AND a.privilege_type = 'EXECUTE') AS public_execute_revoked FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace JOIN pg_language l ON l.oid = p.prolang WHERE n.nspname = 'public' AND p.proname = 'activity_submissions_fde_enforce' AND p.pronargs = 0; SELECT column_name, data_type, is_nullable FROM information_schema.columns WHERE table_schema = 'public' AND table_name = 'activity_submissions' AND column_name = 'activity_id'; SELECT conname AS constraint_name, contype AS constraint_type FROM pg_constraint WHERE conrelid = 'public.activity_submissions'::regclass AND conname = 'activity_submissions_activity_id_key_check'; SELECT indexname AS index_name, indexdef FROM pg_indexes WHERE schemaname = 'public' AND tablename = 'activity_submissions' AND indexname = 'activity_submissions_activity_id_uq'; SELECT tgname AS trigger_name, tgenabled AS trigger_enabled, pg_get_triggerdef(oid) AS trigger_definition FROM pg_trigger WHERE tgrelid = 'public.activity_submissions'::regclass AND tgname = 'activity_submissions_fde_enforce_trg' AND NOT tgisinternal; ROLLBACK;
```

**Expected:** `academy_production`/`on`; one `20261116000000` ledger record named
`harden_fde_activity_evidence` with nullable ancillary fields; zero-argument `plpgsql`
`SECURITY DEFINER` FDE function with public execute revoked; `activity_id` column; named check
constraint; named partial unique index; enabled FDE enforcement trigger; then `ROLLBACK`.

**Stop:** if any expected row/attribute is absent, extra, or inconsistent, do not use guarded
rollback, retry, run raw SQL, deploy, or change a credential. Return the catalog-only result. On
complete expected evidence, P2 production evidence and G1 can be evaluated from the recorded result.

## 5. Current disposition

```text
P2_SOURCE_CONTRACT: PASS
P2_LIVE_HARDENING: PASS — R3B ATOMIC APPLY AND R4 CATALOG/LEDGER EVIDENCE CONFIRMED
P2_REMEDIATION: PASS
P2_PRODUCTION_EVIDENCE: PASS
P2: PASS
G1: BLOCKED — P3, P4, AND P5 REMAIN INCOMPLETE
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Initial staged remediation packet after live read-only evidence proved the target hardening migration/function/trigger absent. R1 is source-only; R3 requires one Founder confirmation at the real migration mutation point. |
| v1.0 | 2026-11-13 | R1 passed exact-source/hash validation. Candidate discovery found `db:migrate` → `pipeline/migrate.ts`; R1.1 reads its tracked source and the workflow only before executor selection. |
| v1.0 | 2026-11-13 | R1.1 source evidence rejected both candidates: `db:migrate` resets the full `public` schema and workflow uses prohibited Supabase deployment. R1.2 target-migration source discovery is active. |
| v1.0 | 2026-11-13 | Partial R1.2 source confirms the exact migration is transactional and direct-psql-oriented. Full migration tail, guarded rollback/test source, and read-only live ledger column metadata remain required before executor design. |
| v1.0 | 2026-11-13 | Full forward/rollback source and ledger columns confirmed. Production test script is excluded because it creates disposable fixtures. R1.3 reads only five ledger metadata rows to encode an atomic ledger record consistently. |
| v1.0 | 2026-11-13 | R1.3 ledger metadata confirms version/name-only records. The atomic single-target executor was unit-validated against a fixture migration; it is ready for the one Founder terminal mutation command. |
| v1.0 | 2026-11-13 | The single R3 attempt stopped inside its explicit transaction at source line 150 (`invalid input syntax for type integer: "id"`), before `COMMIT`/pass. No retry is permitted. R1.4 performs only the targeted read-only artifact check and source-context capture before a separately reviewed source correction. |
| v1.0 | 2026-11-13 | R1.4 proved rollback: target ledger remains `0`; `activity_id`, the zero-argument enforcement function, and enforcement trigger remain absent. The supplied source window did not contain the parse-sensitive expression, so R1.5 is limited to exact tracked-expression discovery; no patch is inferred. |
| v1.0 | 2026-11-13 | R1.5 identified both failing forward `md5` expressions (lines 131/400): unparenthesized JSON key removal causes PostgreSQL's integer-cast error. The explicit JSONB-minus-text correction is defined; R1.6 sweeps forward/rollback/test artifacts before any source change. |
| v1.0 | 2026-11-13 | R1.6 confirmed exactly three affected expressions: forward lines 131/400 and rollback line 117; no test instance. R1.7's three-line local source correction was fixture-validated and renders an exact diff plus new hashes for review, without database access or commit. |
| v1.0 | 2026-11-13 | R1.7 review passes: only the exact three lines changed and new forward/rollback SHA-256 values are recorded. R1.8's source-only Platform commit command was fixture-validated; it preflights the exact two-path diff, hashes, base, and clean post-commit state. |
| v1.0 | 2026-11-13 | R1.8 passed: Platform `main` local commit `33794c9f3984236b8e6b2ce75f5634ac81bfd44f` contains only the reviewed correction and is clean. R1.9's source-only remote-push/readback command was fixture-validated; no database, workflow, deployment, or migration action is included. |
| v1.0 | 2026-11-13 | R1.9 Git output reports `d94db11..33794c9 main -> main`, but its remote-head comparison returned `STOP`. R1.9a reads and displays local/remote full refs only; no retry or source/database mutation is permitted. |
| v1.0 | 2026-11-13 | R1.9a verified local and remote `main` at `33794c9`; an additional historical remote ref caused the earlier non-unique selector result. R1.10 is a statically validated, local-only disposable PostgreSQL parser/semantics probe, conditional on a pre-existing Docker `postgres:17` image; it never pulls an image or accesses any production-like target. |
| v1.0 | 2026-11-13 | R1.10 passed its disposable PostgreSQL parser/semantics probe. The source publication, hashes, parser validation, live rollback proof, and ledger preflight support the new corrected atomic executor. Its generator was unit-validated for both ready and hash-stop paths; R3b is the next Founder production mutation decision. |
| v1.0 | 2026-11-13 | R3b passed and committed the corrected source migration atomically: 36 FDE activities updated; target schema/function/trigger artifacts and one migration ledger row created. R4 is the automatic transaction-read-only catalog/ledger audit; P2/G1 remain pending its independent evidence. |
| v1.0 | 2026-11-13 | R4 passed: read-only `academy_production` catalog/ledger evidence confirms the target ledger record, FDE enforcement function/privilege posture, column, constraint, partial unique index, and trigger. P2 production evidence is `PASS`; G1 remains blocked only by P3–P5. |
