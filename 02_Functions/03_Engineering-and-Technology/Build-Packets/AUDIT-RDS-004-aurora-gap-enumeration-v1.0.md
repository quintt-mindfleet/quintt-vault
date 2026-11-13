---
title: "AUDIT-RDS-004 — Aurora gap enumeration before the repair write (read-only)"
type: audit
status: living
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
  - engineer
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[AUDIT-RDS-003-Results-2026-11-13-R2-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-RDS-004-aurora-gap-enumeration-v1.0.md"
tags: [build-packet, audit, read-only, aurora, phase-2]
---

# AUDIT-RDS-004 — Aurora Gap Enumeration

> **Purpose.** R2 measured the *what*: schema present (45 public tables), transactions/curriculum
> at parity, four missing loads (ledger, programmes rows, chunks, auth.users) [[AUDIT-RDS-003-Results-2026-11-13-R2-v1.0]].
> This packet measures the *exact shape* of that gap — so the repair write (N-622) is surgical:
> apply only what's provably absent, never re-apply what's present.
>
> **Read-only**; the six rules of [[Audit-Packet-Standard-v1.0]] §2 apply verbatim. The
> credential hand-off is the standing pattern (operator-side 600 file, consumed into a variable,
> removed after; SSH tunnel; never printed). Declared exceptions: the tunnel; the file's removal.

---

## Step 0 — preflight + credential presence

```bash
date -u
AWS_PROFILE=AdministratorAccess-486208158119 aws sts get-caller-identity --query '{Account:Account,Arn:Arn}' --output table
[ -n "$PGURL" ] && echo CREDENTIAL_PRESENT || echo CREDENTIAL_ABSENT   # operator file → variable before this run; halt on ABSENT
```

## Step 1 — tunnel + engine sanity

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -N -L 15432:academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com:5432 ec2-user@15.252.127.16 & TUN=$!; sleep 3; echo "tunnel pid $TUN"
# PGURL host:port rewritten to 127.0.0.1:15432 in memory only
psql "$PGURL" -X -A -t -c "SELECT version();"
```

## Step 2 — the object census (Aurora side)

```bash
psql "$PGURL" -X -A -t -c "SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY 1;"
psql "$PGURL" -X -A -t -c "SELECT schema_name FROM information_schema.schemata ORDER BY 1;" | head -40
psql "$PGURL" -X -A -t -c "SELECT extname || '@' || extversion FROM pg_extension ORDER BY 1;"
psql "$PGURL" -X -A -t -c "SELECT count(*) || ' public functions' FROM pg_proc p JOIN pg_namespace n ON n.oid=p.pronamespace WHERE n.nspname='public';"
psql "$PGURL" -X -A -t -c "SELECT tablename || ':' || rowsecurity FROM pg_tables WHERE schemaname='public' ORDER BY 1;" | head -60
```

(The last line's second column is the RLS-enabled flag per table — the cutover event's RLS
posture has never been measured. A `f` everywhere is not automatically wrong — the API serves
through its own auth — but it must be an informed choice, and N-622's definition of "done"
includes whatever this packet measures.)

## Step 3 — the chain census (repo side) and the diff

```bash
cd academy-platform
grep -hoiE 'CREATE TABLE( IF NOT EXISTS)? (ONLY )?"?(public\.)?[a-z_][a-z0-9_"]+' supabase/migrations/*.sql | sed -E 's/.*(public\.)?"?([a-z0-9_]+)"?$/\2/I' | sort -u > /tmp/chain-tables.txt
wc -l /tmp/chain-tables.txt
```

Then diff the two name sets (DB list from Step 2 piped to `/tmp/aurora-tables.txt`):

```bash
psql "$PGURL" -X -A -t -c "SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY 1;" > /tmp/aurora-tables.txt
comm -23 /tmp/chain-tables.txt /tmp/aurora-tables.txt | head -40   # expected-by-chain, missing-on-Aurora
comm -13 /tmp/chain-tables.txt /tmp/aurora-tables.txt | head -40   # on-Aurora, not-from-chain (audit/manual objects)
```

(Paste both diffs even if empty — empties are negative evidence. Note in Part 9 that chain-grep
only sees `CREATE TABLE` statements — tables made by `CREATE TABLE … AS` or via extensions are
methodology limits, not findings.)

## Step 4 — the four missing loads, structurally

```bash
psql "$PGURL" -X -A -t -c "SELECT column_name || ':' || data_type FROM information_schema.columns WHERE table_schema='public' AND table_name='programmes' ORDER BY ordinal_position;" | head -30
psql "$PGURL" -X -A -t -c "SELECT conname || ' :: ' || pg_get_constraintdef(oid) FROM pg_constraint WHERE conrelid='public.enrollments'::regclass AND contype='f';"
psql "$PGURL" -X -A -t -c "SELECT conname || ' :: ' || pg_get_constraintdef(oid) FROM pg_constraint WHERE contype='f' AND confrelid='auth.users'::regclass LIMIT 20;"
psql "$PGURL" -X -A -t -c "SELECT count(*) || ' schemas present' FROM information_schema.schemata WHERE schema_name IN ('auth','storage','realtime','supabase_migrations');"
psql "$PGURL" -X -A -t -c "SELECT count(*) || ' fk referencing auth.users' FROM pg_constraint WHERE contype='f' AND confrelid='auth.users'::regclass;"
```

**Readings:** the enrollments/→auth.users constraint lines answer R2's open question (how 17
enrollments coexist with 0 users); the `programmes` column list tells N-622 which migration's
seed shape to re-apply; the schema census line says whether `supabase_migrations` (the schema)
exists while its table does not.

## Step 5 — corpus + identity exportability inputs (for N-620/N-622 planning)

```bash
psql "$PGURL" -X -A -t -c "SELECT CASE WHEN to_regclass('public.chunks') IS NULL THEN 'chunks table ABSENT' ELSE 'chunks table present' END;"
psql "$PGURL" -X -A -t -c "SELECT CASE WHEN to_regclass('auth.users') IS NULL THEN 'auth.users ABSENT' ELSE 'auth.users present' END;"
```

And on the Supabase live side (same credential-handling pattern, using the api container's URL
through the box, exactly as AUDIT-RDS-002's 3-FB did — same rules):

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'U="$(docker exec docker-api-1 printenv DATABASE_URL 2>/dev/null)"; [ -n "$U" ] || U="$(docker exec docker-api-1 printenv SUPABASE_DB_URL 2>/dev/null)"; docker run --rm postgres:16-alpine psql "$U" -X -A -t -c "SELECT pg_size_pretty(pg_total_relation_size('"'"'public.chunks'"'"'));"' 2>&1 | tail -3
```

(Rationale: knowing chunks' byte size on the live DB decides whether N-622 seeds Aurora by
`pg_dump|COPY` transfer or by re-embed — the decision goes into N-622 as fact, not preference.
Both options keep the model unchanged per N-575.)

## Step 6 — tie off

```bash
kill $TUN 2>/dev/null; echo "tunnel closed"
# operator file removed; echo "credential file removed"
```

## Evidence bundle (BEGIN/END AUDIT-RDS-004)

Ten parts as per the standard; the deliverable verdict table:

| Question | Answer |
|---|---|
| Tables expected-by-chain but missing on Aurora | the comm -23 list (or EMPTY) |
| Tables on Aurora not from the chain | the comm -13 list (or EMPTY) |
| Extensions present | the list (pgvector version matters) |
| RLS enabled where | per-table marks |
| `supabase_migrations` schema present? table? | yes/yes · yes/no · no/no |
| `programmes` columns | the list |
| enrollments FK → auth.users? | constraint def / none |
| # FKs referencing auth.users | the number |
| Supabase chunks size | the pg_size_pretty value |
| **N-622 scope list, evidence-derived** | exact DDL/seed/copy items |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial packet, authored on the R2 PARTIAL warrant ([[AUDIT-RDS-003-Results-2026-11-13-R2-v1.0]]). Enumerates the gap mechanically: object census vs the 104-migration chain grep (with the methodology limit declared), RLS posture, extensions, the enrollments↔auth.users FK question, and the chunks byte-size on Supabase that picks N-622's seeding method. Read-only; tunnel + operator-file credential pattern as established. Gates the only write in the remediation lane (N-622). | AG via session |
