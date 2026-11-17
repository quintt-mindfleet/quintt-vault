---
title: "BUILD-QA-G1-P2 — live Aurora activity/evidence catalog audit"
type: build-packet
status: ready-for-founder-read-only-execution
version: v1.0
date: 2026-11-13
gate: G1
work_item: P2
repository: academy-platform
source_baseline: d94db1163126ba3264be053defe405b1e4b72519
execution_owner: Founder local terminal (already-authorized live Aurora psql session)
review_owner: Arena 1
classification: internal
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[BUILD-QA-G1-P2-ACTIVITY-EVIDENCE-CONTRACT-AUDIT-v1.0]]"
  - "[[RESULTS-QA-G1-P2-SOURCE-CONTRACT-2026-11-13-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P2, aurora, read-only, activity-evidence]
---

# BUILD-QA-G1-P2 — live Aurora activity/evidence catalog audit

> **Packet class: Founder-terminal, read-only production acceptance.** This packet measures the
> active Aurora migration ledger and activity-evidence catalog. It creates no connection string,
> reads no secret/environment file, returns no learner/application rows, and authorizes no source
> edit, migration, deployment, or AWS/RDS mutation.

## 1. Objective

The P2 source contract is `PASS` at Platform `main`
`d94db1163126ba3264be053defe405b1e4b72519`. Production evidence remains `BLOCKED` until the
active Aurora catalog proves whether migration `20261116000000_harden_fde_activity_evidence.sql`
is applied and whether the live relation matches the bounded, durable, data-only FDE contract.

## 2. Operator location and entry conditions

Run only in a **Founder Mac terminal that already has an approved, authenticated `psql` session to
the official live Aurora database**. The packet intentionally supplies no connection command,
hostname, username, password, token, certificate, `.env` path, or DSN.

Inside that live `psql` prompt:

- do not paste this into zsh, the Vault checkout, an Academy repository shell, OpenCode, or a
  production-server shell;
- do not run `\i`, `\!`, `\copy`, `psql -f`, `supabase`, `aws`, migration, deploy, DDL, DML, or
  any command not printed in §4;
- stop if the session is not known by the Founder to target the official live Aurora database;
- do not return `\conninfo`, role names, host values, tokens, or any learner/application rows.

## 3. Expected safe evidence

The audit returns only:

- transaction-read-only status;
- ledger aggregate and target-version count;
- relation presence, column definitions, constraints, indexes, RLS flag/policies, grants,
  trigger/function catalog metadata;
- aggregate FDE module/lesson/deterministic activity-ID counts; and
- aggregate activity-submission counts.

It does not select answers, feedback, scores, submissions, learner IDs, lesson IDs, tenant IDs,
profile data, emails, connection properties, or application data.

## 4. Paste only after the live `psql` prompt is open

```sql
\pset pager off
\pset footer on

BEGIN TRANSACTION READ ONLY;

SELECT current_setting('transaction_read_only') AS transaction_read_only;

SELECT
  count(*) AS ledger_rows,
  max(version) AS ledger_head,
  count(*) FILTER (WHERE version = '20261116000000') AS fde_hardening_version_rows
FROM supabase_migrations.schema_migrations;

SELECT
  to_regclass('public.activity_submissions') IS NOT NULL AS activity_submissions_relation_present,
  to_regprocedure('public.activity_submissions_fde_enforce()') IS NOT NULL AS fde_enforcement_function_present;

SELECT
  column_name,
  data_type,
  is_nullable,
  column_default
FROM information_schema.columns
WHERE table_schema = 'public'
  AND table_name = 'activity_submissions'
ORDER BY ordinal_position;

SELECT
  conname,
  contype,
  pg_get_constraintdef(oid) AS definition
FROM pg_constraint
WHERE conrelid = 'public.activity_submissions'::regclass
ORDER BY conname;

SELECT
  indexname,
  indexdef
FROM pg_indexes
WHERE schemaname = 'public'
  AND tablename = 'activity_submissions'
ORDER BY indexname;

SELECT relrowsecurity AS rls_enabled
FROM pg_class
WHERE oid = 'public.activity_submissions'::regclass;

SELECT
  policyname,
  cmd,
  qual,
  with_check
FROM pg_policies
WHERE schemaname = 'public'
  AND tablename = 'activity_submissions'
ORDER BY policyname;

SELECT
  grantee,
  privilege_type
FROM information_schema.role_table_grants
WHERE table_schema = 'public'
  AND table_name = 'activity_submissions'
ORDER BY grantee, privilege_type;

SELECT
  tgname AS trigger_name,
  pg_get_triggerdef(oid) AS trigger_definition
FROM pg_trigger
WHERE tgrelid = 'public.activity_submissions'::regclass
  AND NOT tgisinternal
ORDER BY tgname;

SELECT
  p.proname AS function_name,
  p.prosecdef AS security_definer,
  p.proconfig AS function_settings
FROM pg_proc p
JOIN pg_namespace n ON n.oid = p.pronamespace
WHERE n.nspname = 'public'
  AND p.proname = 'activity_submissions_fde_enforce';

SELECT
  count(DISTINCT m.id) AS fde_modules,
  count(*) AS fde_lessons,
  count(*) FILTER (
    WHERE jsonb_array_length(l.frontmatter->'self_paced_activities') = 1
      AND l.frontmatter->'self_paced_activities'->0->>'id'
          = 'fde:' || (l.frontmatter->>'chapter_id') || ':activity:1'
  ) AS deterministic_activity_ids,
  count(*) FILTER (
    WHERE coalesce(l.frontmatter->>'programme', '') = 'fde'
  ) AS fde_frontmatter_programme_rows
FROM public.lessons l
JOIN public.modules m ON m.id = l.module_id
WHERE m.programme = 'fde';

SELECT
  count(*) AS submission_rows,
  count(*) FILTER (WHERE activity_id IS NOT NULL) AS durable_activity_id_rows,
  count(*) FILTER (WHERE status = 'submitted') AS submitted_rows
FROM public.activity_submissions;

ROLLBACK;

\echo QA_G1_P2_LIVE_AURORA_CATALOG_AUDIT_CAPTURED
```

## 5. Mandatory stop conditions

Stop, run no further command from this packet, and return only the safe output gathered so far if:

- the live `psql` session cannot be independently identified by the Founder as official Aurora;
- the ledger relation does not exist or cannot be read;
- `activity_submissions` is absent;
- the query produces individual learner, submission, answer, feedback, or other application data;
- the session is not read-only; or
- a catalog query errors.

A stop is evidence. Do not repair, create, apply, deploy, retry against another target, retrieve a
secret, or substitute a local database.

## 6. P2 production disposition

P2 may move from `BLOCKED for production evidence` to `PASS` only if the read-only result proves:

1. `supabase_migrations.schema_migrations` contains exactly one target migration ledger entry;
2. the live catalog exposes the required table, FDE `activity_id`, constraint/index, trigger,
   function, RLS/policies, and appropriate grants;
3. live aggregate FDE counts are 12 modules, 36 lessons, 36 deterministic activity IDs, and 36
   `frontmatter.programme = 'fde'` rows; and
4. no stop condition, no migration/deployment, and no broader application-data query occurred.

Any mismatch remains `BLOCKED` and requires a separate bounded decision or implementation packet.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Initial minimal read-only live-Aurora P2 catalog/ledger acceptance packet. Uses an existing Founder-authorized `psql` session only; no connection material or mutation is supplied. |
