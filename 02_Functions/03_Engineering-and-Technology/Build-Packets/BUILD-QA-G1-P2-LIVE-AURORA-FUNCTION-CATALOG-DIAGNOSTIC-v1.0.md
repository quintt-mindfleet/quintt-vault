---
title: "BUILD-QA-G1-P2 — live Aurora FDE function catalog diagnostic"
type: build-packet
status: approved-ready-for-founder-read-only-execution
version: v1.0
date: 2026-11-13
gate: G1
work_item: P2
execution_owner: Founder local terminal
review_owner: Arena 1
classification: internal
related:
  - "[[BUILD-QA-G1-P2-LIVE-AURORA-CATALOG-AUDIT-v1.0]]"
  - "[[RESULTS-QA-G1-P2-LIVE-AURORA-CATALOG-PREFLIGHT-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P2-SOURCE-CONTRACT-2026-11-13-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P2, aurora, read-only, function-catalog]
---

# BUILD-QA-G1-P2 — live Aurora FDE function catalog diagnostic

> **Packet class: Founder-approved, read-only diagnostic.** This packet follows the mandatory stop
> in `RESULTS-QA-G1-P2-LIVE-AURORA-CATALOG-PREFLIGHT-2026-11-13-v1.0`. It determines only whether
> the required FDE enforcement exists under another function signature/name or trigger binding. It
> does not authorize a schema/data change, migration, deployment, configuration action, secret
> access, or learner/application-row read.

## 1. Authorization and objective

On 2026-11-13, the Founder explicitly approved the P2 read-only function-catalog diagnostic.

The live P2 preflight measured `public.activity_submissions_fde_enforce()` as absent in
`academy_production`. The diagnostic will catalog only:

1. the active read-only state and database name;
2. `public` functions whose names begin with `activity_submissions`;
3. non-internal triggers attached to `public.activity_submissions`; and
4. the target hardening-version count in the migration ledger.

It must not select from `activity_submissions`, `lessons`, `modules`, profiles, users, answers, or
any application/learner relation.

## 2. Operator location and preconditions

**Machine / terminal:** Founder Mac, a terminal separate from the SSH-forward terminal.

**Repository / directory:** `~`; no repository checkout is involved.

**Connection:** use the existing private SSH forward and `psql` service configuration, explicitly
targeting `academy_production`. The Founder enters the already-held current password only into
`psql` if prompted. No password is printed or supplied to Arena.

Stop before SQL if an authenticated `academy_production=>` prompt cannot be obtained.

## 3. Founder commands

From `~`, open a new authenticated session:

```zsh
cd ~
psql "service=quintt-academy-prod-writer dbname=academy_production"
```

At the `academy_production=>` prompt, paste the one-line transaction below:

```sql
BEGIN TRANSACTION READ ONLY; SELECT current_database() AS current_database, current_setting('transaction_read_only') AS transaction_read_only; SELECT p.oid::regprocedure AS procedure_identity, p.proname AS function_name, pg_get_function_identity_arguments(p.oid) AS identity_arguments, pg_get_function_result(p.oid) AS result_type, p.prosecdef AS security_definer, p.provolatile AS volatility FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace WHERE n.nspname = 'public' AND p.proname LIKE 'activity_submissions%' ORDER BY p.proname, pg_get_function_identity_arguments(p.oid); SELECT tg.tgname AS trigger_name, tg.tgenabled AS trigger_enabled, pg_get_triggerdef(tg.oid) AS trigger_definition FROM pg_trigger tg WHERE tg.tgrelid = 'public.activity_submissions'::regclass AND NOT tg.tgisinternal ORDER BY tg.tgname; SELECT count(*) FILTER (WHERE version = '20261116000000') AS fde_hardening_version_rows FROM supabase_migrations.schema_migrations; ROLLBACK;
```

## 4. Expected safe evidence

The output may contain only:

- `academy_production` and `on`;
- function identities/names/signatures/return/security/volatility catalog metadata;
- trigger names/enabled state/definitions; and
- one migration-version count.

No output should contain a credential, connection property, learner/application row, activity
answer, submission, or profile data.

## 5. Mandatory stop conditions

Stop, run no further SQL from this packet, and report the safe output if:

- the session is not authenticated to `academy_production`;
- the transaction is not read-only;
- a query errors;
- the result contains application/learner data; or
- a function/trigger catalog row establishes a condition requiring remediation.

Do not create/alter/drop a function, trigger, policy, table, index, or migration; do not deploy,
restart services, retry another target, or run any broader catalog/data query.

## 6. Disposition rules

- An exact zero-argument `public.activity_submissions_fde_enforce()` plus an appropriate active
  trigger is function/trigger evidence only. The broader P2 catalog and aggregate audit remains a
  separate execution decision because the prior packet stopped before those measurements.
- Any different signature/name, missing trigger, absent hardening version, catalog error, or
  unexpected result remains `P2_PRODUCTION_EVIDENCE: BLOCKED` and needs a separately approved
  source/live reconciliation or remediation packet.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Initial Founder-approved, transaction-read-only function/trigger/ledger metadata diagnostic after P2 live preflight stopped at the absent required zero-argument function. |
