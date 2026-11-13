---
title: "BUILD-RDS-APPLY — Aurora top-up and ledger repair (the lane's only write packet)"
type: build
status: living
version: v1.3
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
  - "[[AUDIT-RDS-004-Results-2026-11-13-v1.0]]"
  - "[[AUDIT-RDS-003-Results-2026-11-13-R2-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-RDS-APPLY-aurora-topup-and-ledger-repair-v1.0.md"
tags: [build-packet, apply, aurora, phase-2, write-packet]
---

# BUILD-RDS-APPLY — Aurora Top-up and Ledger Repair (N-622)

> **Purpose.** Make Aurora whole, surgically, from evidence
> ([[AUDIT-RDS-004-Results-2026-11-13-v1.0]]): copy the ledger, seed `programmes`, transfer the
> 18 MB chunk corpus with IDs and embeddings intact, set the one missing RLS flag, and prove it
> with the parity re-run. **Nothing production-facing changes** — no service points at Aurora yet
> (the flip is N-590+, which this packet gates).
>
> **This is a write packet.** The authorized write set is **closed**: W0 cluster snapshot, then
> COPY-restores into exactly `supabase_migrations.schema_migrations` (**✓ landed in run 1**),
> `public.programmes`, `public.chunks`, **`public.profiles` (W2b, 0→20), `public.payments`
> (W2c, 0→7) and `public.coupons` (W2a, 0→2)** — coupons is the **FK parent of payments** and
> was measured empty on Aurora when W2c's COPY tripped `payments_coupon_id_fkey` (halt rule 4,
> correct stop). **Ordering discipline within the bounded set: parents before children —
> coupons → payments; users → profiles. Children with unmet parents halt, never get
> `coupon_id`-stripped.** — the latter two added when run 1's drift probe measured them empty on Aurora
> (rule-3 halt worked; evidence-backed extension) — plus (drift-authorization) any of the nine
> baseline tables the drift probe shows moved, plus one `ALTER TABLE … ENABLE ROW LEVEL
> SECURITY` on `public.bookmark_ordering`, plus the **bounded DDL repair** from Step 2b (drop
> NOT NULL on Aurora's copy-target tables only where the source column allows NULL, after the
> diff is on record). **Nothing else may be created, altered, or deleted.** Any other need is a
> stop-and-report. The standing OPS-ACCESS-001 port-22 egress rotation (authorize current `/32`,
> revoke stale `/32`s, BEFORE/AFTER snapshots) is authorized whenever the trap fires mid-run.
>
> Credential discipline unchanged: operator file → memory → removed; SSH tunnel; never printed.

## Halt rules

1. Account ≠ 486208158119 → stop. 2. Snapshot does not reach `available` → stop before any data
   write. 3. Drift probe shows movement **outside** the nine baseline tables (identity plane:
   `users`, `profiles`, `tenants`, `payments`, `coupons`, `organisations`, `org_members`,
   `sessions`, `audit_log`, `viva_records`, `viva_requests`, `capstone_submissions`) → **halt,
   paste both count sets, stop** — that becomes its own row. 4. Any COPY error (constraint,
   encoding, type) → paste verbatim, stop, do not retry-with-edits. 4b. **Row counts after each
   restore must equal the source exactly**; mismatch → paste and stop. 5. `bookmark_ordering`
   has zero rows → skip W4's copy, still enable RLS (the flag is the point).

## Steps

### Step 0 — identity + W0 protective snapshot (the door-closing rule of a write packet)

```bash
AWS_PROFILE=AdministratorAccess-486208158119 aws sts get-caller-identity --query '{Account:Account,Arn:Arn}' --output table
aws rds create-db-cluster-snapshot --db-cluster-identifier academy-prod --db-cluster-snapshot-identifier academy-prod-pre-apply-2026-11-13
aws rds wait db-cluster-snapshot-available --db-cluster-snapshot-identifier academy-prod-pre-apply-2026-11-13 && echo SNAPSHOT_READY
```

(`create-db-cluster-snapshot` is the packet's W0 — protective; if the identifier collides with an
existing snapshot, add `-b` to the id and say so.)

### Step 1 — credential + tunnel (standing pattern)

Operator file → `PGURL` in memory (recreate `~/.academy-rds-url`, 600; removed at the end).
Open the 15432 tunnel via the box; rewrite host:port in memory; verify with
`psql "$PGURL" -X -A -t -c "SELECT count(*) FROM public.programmes;"` → expect `0` on Aurora.

### Step 2 — drift probe (the flip window's live-traffic rule)

Supabase side (box, ephemeral client, as established):

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'U="$(docker exec docker-api-1 printenv DATABASE_URL 2>/dev/null)"; [ -n "$U" ] || U="$(docker exec docker-api-1 printenv SUPABASE_DB_URL 2>/dev/null)"; docker run --rm postgres:16-alpine psql "$U" -X -A -t -c "SELECT '"'"'progress'"'"',count(*) FROM progress UNION ALL SELECT '"'"'certificates'"'"',count(*) FROM certificates UNION ALL SELECT '"'"'enrollments'"'"',count(*) FROM enrollments UNION ALL SELECT '"'"'assessment_attempts'"'"',count(*) FROM assessment_attempts UNION ALL SELECT '"'"'lessons'"'"',count(*) FROM lessons UNION ALL SELECT '"'"'modules'"'"',count(*) FROM modules UNION ALL SELECT '"'"'assessment_items'"'"',count(*) FROM assessment_items UNION ALL SELECT '"'"'activity_submissions'"'"',count(*) FROM activity_submissions UNION ALL SELECT '"'"'users'"'"',count(*) FROM public.users UNION ALL SELECT '"'"'profiles'"'"',count(*) FROM public.profiles UNION ALL SELECT '"'"'tenants'"'"',count(*) FROM public.tenants UNION ALL SELECT '"'"'payments'"'"',count(*) FROM public.payments ORDER BY 1;"' 2>&1 | tail -15
```

Aurora side: the identical UNION query through the tunnel. Paste both sets side by side.
**Expected:** the eight baseline data tables equal the 13-Nov values on Supabase (or drift noted
per table); Aurora equals them on the eight (`programmes`/`chunks`/`auth.users`/ledger excepted by
design), and identity-plane tables equal on both. Halt rule 3 decides.

### Step 2b — DDL parity probe on the copy targets (✓ done on run 1 — pass result on record)

Result: three-of-four targets byte-identical; the single structural divergence was
`programmes.tenant_id`. The bounded repair below is authorized and runs now:

```bash
psql "$PGURL" -X -c "ALTER TABLE public.programmes DROP COLUMN tenant_id;"
psql "$PGURL" -X -A -t -c "SELECT count(*) FROM information_schema.columns WHERE table_schema='public' AND table_name='programmes';"
```

Pass: the count reads **16** (parity with the live source). Then W2's own pass query decides.

```bash
psql "$PGURL" -X -A -t -c "SELECT table_name || '.' || column_name || ' ' || data_type || ' ' || is_nullable FROM information_schema.columns WHERE table_schema='public' AND table_name IN ('programmes','profiles','payments','chunks') ORDER BY 1,2;"
```

and the **same projection against Supabase** via the box pattern (ephemeral client, URL in
place). Paste both lists plus their `diff`. **Authorized repair (bounded, upgraded on run 1's
probe result):** where the probe shows a *nullability* difference within an otherwise identical
column set → `ALTER TABLE <table> ALTER COLUMN <col> DROP NOT NULL` on Aurora only; where the
probe shows Aurora carrying a column the live source **does not have at all** →
`ALTER TABLE <table> DROP COLUMN <col>` on Aurora only. (Run 1's Step-2b probe measured
`profiles`, `payments`, `chunks` **byte-identical**, and exactly one structural divergence:
Aurora's `programmes.tenant_id uuid NOT NULL`, which Supabase lacks entirely — attnum gap,
sixteen live columns. The live source dropped the column after the 12-Nov tail apply
`20261113000001`; Aurora's `programmes` has 0 rows, so the drop loses nothing.) Align Aurora to
the live source; never fabricate values. **Any other divergence class (type, default, missing
column) → paste the diff and stop** — that becomes its own row.

### Step 3 — W1: the ledger (schema + data, from source of truth)

**(✓ landed in run 1: 66 rows, head `20261106120000`.)** Verify with the pass query below; do
not redo the copy.

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'U="$(docker exec docker-api-1 printenv DATABASE_URL 2>/dev/null)"; [ -n "$U" ] || U="$(docker exec docker-api-1 printenv SUPABASE_DB_URL 2>/dev/null)"; docker run --rm postgres:16-alpine pg_dump "$U" --table=supabase_migrations.schema_migrations --no-owner --no-privileges' | psql "$PGURL" -X -v ON_ERROR_STOP=1 2>&1 | tail -5
psql "$PGURL" -X -A -t -c "SELECT count(*) || ' rows, head ' || max(version) FROM supabase_migrations.schema_migrations;"
```

Pass: `66 rows, head 20261106120000`. (Streams through the Mac's memory; no dump file is
persisted — same for W2/W3.)

### Step 4 — W2: programmes

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'U="$(docker exec docker-api-1 printenv DATABASE_URL 2>/dev/null)"; [ -n "$U" ] || U="$(docker exec docker-api-1 printenv SUPABASE_DB_URL 2>/dev/null)"; docker run --rm postgres:16-alpine pg_dump "$U" --table=public.programmes --data-only --no-owner --no-privileges' | psql "$PGURL" -X -v ON_ERROR_STOP=1 2>&1 | tail -3
psql "$PGURL" -X -A -t -c "SELECT slug || ' | ' || status || ' | ' || list_price_minor::text FROM public.programmes ORDER BY sort_order;"
```

Pass: 2 rows, the FDE ₹-price cell reads `1500000` minor units (per N-481; D27 wording), AG row
present. Paste the row listing (it is catalogue data, not secrets).

### Step 4a — W2a: coupons (FK parent of payments — must land first)

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'U="$(docker exec docker-api-1 printenv DATABASE_URL 2>/dev/null)"; [ -n "$U" ] || U="$(docker exec docker-api-1 printenv SUPABASE_DB_URL 2>/dev/null)"; docker run --rm postgres:16-alpine pg_dump "$U" --table=public.coupons --data-only --no-owner --no-privileges' | psql "$PGURL" -X -v ON_ERROR_STOP=1 2>&1 | tail -3
psql "$PGURL" -X -A -t -c "SELECT code || ' | ' || discount_pct || ' | ' || is_active FROM public.coupons ORDER BY code;"
```

Pass: **2 rows**, codes and activity flags matching the source. (The same probe that settled
the other copy-targets runs here first: `coupons` DDL is identical on both sides — it's empty
on Aurora only because 12-Nov never loaded it.) THEN run W2c (payments) — its FK now resolves.

### Step 4b — W2b/W2c: profiles and payments (same streaming pattern, data-only)

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'U="$(docker exec docker-api-1 printenv DATABASE_URL 2>/dev/null)"; [ -n "$U" ] || U="$(docker exec docker-api-1 printenv SUPABASE_DB_URL 2>/dev/null)"; docker run --rm postgres:16-alpine pg_dump "$U" --table=public.profiles --table=public.payments --data-only --no-owner --no-privileges' | psql "$PGURL" -X -v ON_ERROR_STOP=1 2>&1 | tail -3
psql "$PGURL" -X -A -t -c "SELECT (SELECT count(*) FROM public.profiles) || ' profiles, ' || (SELECT count(*) FROM public.payments) || ' payments';"
```

Pass: `20 profiles, 7 payments`.

### Step 5 — W3: the corpus (18 MB, IDs and embeddings preserved)

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'U="$(docker exec docker-api-1 printenv DATABASE_URL 2>/dev/null)"; [ -n "$U" ] || U="$(docker exec docker-api-1 printenv SUPABASE_DB_URL 2>/dev/null)"; docker run --rm postgres:16-alpine pg_dump "$U" --table=public.chunks --data-only --no-owner --no-privileges' | psql "$PGURL" -X -v ON_ERROR_STOP=1 2>&1 | tail -3
psql "$PGURL" -X -A -t -c "SELECT count(*) AS chunks, (SELECT vector_dims(embedding) FROM chunks LIMIT 1) AS dims FROM chunks;"
```

Pass: `1153 | 768`. (pg_dump 16-alpine reads Supabase's Postgres 15 fine; the Mac's psql 18.4
writes Aurora 17 fine.)

### Step 6 — W4: bookmark_ordering posture

```bash
grep -rn "bookmark_ordering" academy-platform/supabase academy-platform/scripts 2>/dev/null | head
psql "$PGURL" -X -A -t -c "SELECT count(*) FROM public.bookmark_ordering;"
psql "$PGURL" -X -c "ALTER TABLE public.bookmark_ordering ENABLE ROW LEVEL SECURITY;"
psql "$PGURL" -X -A -t -c "SELECT tablename || ':' || rowsecurity FROM pg_tables WHERE schemaname='public' AND rowsecurity=false;"
```

Pass: provenance line recorded (or `no chain hit — created out-of-band` recorded); final query
returns **zero rows** (RLS enabled everywhere in public).

### Step 7 — the parity close (the gate for N-590)

Run the R2 query set against Aurora: ledger head, nine-count UNION, `active_without_grant`,
modules-by-programme, chunks, dims, `auth.users`, `public_tables`, **plus** `users`, `profiles`,
`tenants`, `payments`. **PASS =** ledger 66/`20261106120000`; the nine at Supabase-equal values;
`programmes` 2; chunks 1153 @ 768; identity plane equal; `active_without_grant` 0.
`auth.users` 0 **is the expected value by decision** (R4-F4) — not a failure.
Then: `kill $TUN`; remove the credential file; echo both.

## Evidence bundle (BEGIN/END BUILD-RDS-APPLY)

Ten parts + the pass table per step + the final parity table + drift-probe sets + rule ids of W0
(snapshot id/arn) verbatim. If any step halted, the run ends with the halt reason pasted.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.3 | 2026-11-13 | W2c FK halt resolved: Aurora `coupons` is empty (0) while Supabase has 2, and payments' FK into coupons is unresolvable without the parent rows — the missed-load list is **six**, not five (coupons is the sixth). Authorized **W2a = coupon COPY (0→2), parent-first**, coupon DDL verified identical before the load. The drift-monitor row N-583's earlier posture confirmed one ACTIVE coupon (VTQFUCLR / ₹5-off coupon from 2026-11-11) — the 2-row target now includes that known row. | AG via session |
| v1.2 | 2026-11-13 | Step-2b probe result measured and doctrine upgraded: `profiles`, `payments`, `chunks` are byte-identical on both sides; the lone structural divergence is **Aurora's extra `programmes.tenant_id`, which the live source does not have at all** (dropped-column attnum gap; Supabase dropped it after the 12-Nov tail apply `20261113000001`). Bounded authorization extended from nullability-only to **extra-column drop on Aurora** (empty table, 0 rows lost). Option chosen for the Step-2b halt: mirror the source structurally (`DROP COLUMN tenant_id`), probe first. That run's credential file stays in place and the W2 tables' diff is now on record. | AG via session |
| v1.1 | 2026-11-13 | Amended on run 1's three correct halts: (1) standing port-22 egress-rotation clause (the trap fired mid-run, fifth time — egress moved `223.236.152.110` → `106.192.166.226`); (2) write set extended W2b/W2c (`profiles` 0→20, `payments` 0→7) on the drift probe's measurement — the missing-load list is actually five, not four; (3) new Step 2b DDL-parity probe + bounded align-to-source authorization (`DROP NOT NULL` on Aurora copy-targets only, diff pasted first) — the guard clause the `programmes.tenant_id` rule-4 halt demanded; parity close extended to profiles/payments/users/tenants. Run 1 state on record: W0 snapshot `academy-prod-pre-apply-2026-11-13` available; W1 ledger landed (66/`20261106120000`); W2 halted pre-load; W3/W4 not run. | AG via session |
| v1.0 | 2026-11-13 | Initial write packet, scoped entirely from [[AUDIT-RDS-004-Results-2026-11-13-v1.0]]: closed write set (W0 snapshot; three COPY-restores; drift-authorized re-copy within the nine baseline tables only; one RLS flag). Streams-only transfers (no persisted dumps). `auth.users` copy dropped by decision (no referents — R4-F4). Drift-halt on identity plane. Ledger = wholesale copy of the source-of-truth table. Parity close gates N-590. | AG via session |
