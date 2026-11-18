---
title: "Academy Aurora Admin Metadata Confirmation"
type: production-read-only-metadata-audit
status: completed-awaiting-platform-source-reconciliation
captured_date: 2026-11-13
scope: [academy-platform, academy-api, aurora-postgresql, admin-students, admin-ledger-health, entitlements]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[Academy-Platform-As-Is-Audit-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, aurora, postgresql, rls, entitlements, admin, read-only]
---

# Academy Aurora Admin Metadata Confirmation

## Scope and collection boundary

This is the local-terminal evidence packet for the API/Platform contract lock. It covers only the
metadata required to diagnose the failing entitlement reads used by:

- `GET /v1/admin/students`; and
- `GET /v1/admin/audit/ledger-health`.

The operator used `psql 18.4` against PostgreSQL `17.9` over TLS. The collection returned
system-catalog, `information_schema`, policy, constraint and routine metadata only. It did not select
rows, counts or samples from `public.entitlements`, `public.users`, `public.enrollments`, or another
application table. It did not execute either API query, change role, grant/revoke privileges, modify
RLS, change a database object, run a migration, or deploy a service. No credentials, connection
strings, claims, tokens, secret values, learner data or business data are recorded here.

## Transaction exception and safe outcome

The initial combined `BEGIN TRANSACTION READ ONLY` / `SET LOCAL` submission was interrupted when the
server closed the connection. `psql` reset and re-established the TLS connection. The attempted
transaction was therefore already terminated by the connection loss. The following `SET LOCAL`
statements produced the expected warning that there was no transaction block; no transaction-local
setting was retained.

The subsequent metadata `SELECT` statements were executed individually after reconnection. They are
read-only catalog/metadata reads. No `ROLLBACK` was required after the reset because no transaction
remained open. This record does **not** attribute the connection interruption to Aurora, PostgreSQL,
networking, application traffic, or a deployment; it is an uninvestigated collection interruption,
not evidence of a production mutation.

## Observed metadata

### 1. Session and intended request role

| Item | Observed value |
|---|---|
| Database | `academy_production` |
| Reconnected session role | `academy_admin` |
| Reconnected current role | `academy_admin` |
| Configured role setting | `none` |
| `authenticated` exists | Yes |
| `authenticated` inheritance | `true` |
| `authenticated` login capability | `false` |
| `authenticated` `BYPASSRLS` | `false` |
| `authenticated` replication capability | `false` |
| Membership rows involving `authenticated` | None returned |

This capture did not successfully perform `SET LOCAL ROLE authenticated`, and does not independently
prove the executor's ability to assume that role. The pre-existing API runtime diagnosis remains the
separate evidence that the failing request operated under `authenticated` and received `42501`.

### 2. Effective `authenticated` access result

| Metadata check | Observed value |
|---|---:|
| `USAGE` on schema `public` | `true` |
| `SELECT` on `public.entitlements` | `false` |
| `SELECT` on `public.users` | `true` |
| `SELECT` on `public.enrollments` | `true` |
| `SELECT` on each of the 20 checked API/Platform-relevant `public.entitlements` columns | `false` |

The checked entitlement fields were `id`, `tenant_id`, `user_id`, `source`, `status`, `reason`,
`transaction_reference`, `verified_at`, `updated_at`, `created_at`, `program`, `scope`,
`effective_from`, `effective_until`, `suspended_by`, `suspended_at`, `suspension_reason`,
`revoked_by`, `revoked_at`, and `revocation_reason`. Each exists with the expected reported type and
nullability, and each reports `authenticated_select = false`.

The required `users` and `enrollments` Students-query fields exist with the expected reported types
and nullability: identifiers/tenant identifiers are `uuid` and non-null; roles/status are non-null
text; programme is nullable text; timestamps are non-null `timestamptz`.

### 3. Entitlements ownership, ACL and row security

| Item | Observed value |
|---|---|
| Relation | `public.entitlements` |
| Owner | `academy_admin` |
| RLS enabled | `true` |
| FORCE RLS | `false` |
| Relation ACL | `academy_admin=arwdDxtm/academy_admin`, `service_role=arwdDxtm/academy_admin` |

There is no observed relation ACL entry for `authenticated`. The owner may have owner-level RLS
behaviour because FORCE RLS is false; that fact does not give `authenticated` an RLS bypass, and the
role itself has `rolbypassrls = false`.

### 4. Entitlements policy metadata

| Policy | Role | Command | Predicate / check |
|---|---|---|---|
| `entitlements_admin_select_policy` | `authenticated` | `SELECT` | `(tenant_id = current_tenant_id()) AND is_admin()` |
| `entitlements_admin_insert_policy` | `authenticated` | `INSERT` | Same tenant/Admin condition as `WITH CHECK` |
| `entitlements_admin_update_policy` | `authenticated` | `UPDATE` | Same tenant/Admin condition for `USING` and `WITH CHECK` |
| `entitlements_no_delete_policy` | `authenticated` | `DELETE` | `false` |

The Admin `SELECT` RLS policy is present. PostgreSQL table/column privileges are still a separate
precondition; an RLS policy does not independently confer `SELECT` capability.

### 5. Constraint state relevant to Ledger Health

All observed entitlement constraints were validated except:

```text
entitlements_suspension_evidence_check
CHECK (status <> 'suspended' OR suspended_by IS NOT NULL
       AND suspended_at IS NOT NULL
       AND suspension_reason IS NOT NULL) NOT VALID
```

The revocation-evidence check is validated. The unvalidated suspension-evidence constraint makes the
existing Ledger Health behaviour material: it must continue to report incomplete *visible* suspension
or revocation evidence as HTTP 200 with `healthy: false`; it must not convert a query/permission
failure into a healthy/empty result.

### 6. Helper-function metadata

| Function | Owner | Security mode | Execution ACL | Result |
|---|---|---|---|---|
| `public.current_user_id()` | `academy_admin` | invoker | `PUBLIC`, `academy_admin`, `service_role` execute | `uuid` |
| `public.current_tenant_id()` | `academy_admin` | invoker | `PUBLIC`, `academy_admin`, `service_role` execute | `uuid` |
| `public.is_admin()` | `academy_admin` | `SECURITY DEFINER` | `PUBLIC`, `academy_admin`, `service_role` execute | `boolean` |

The exact ACL output records public execute as `=X/academy_admin`. `is_admin()` being
`SECURITY DEFINER` is relevant to its authorization calculation only; it does not lend relation
`SELECT` privilege to the outer Admin Students or Ledger Health query.

## Evidence-led determination

| Route | Determination | Basis |
|---|---|---|
| `GET /v1/admin/students` | **PRECISE PRIVILEGE/POLICY GAP CONFIRMED** | The request role has schema `USAGE` and `users`/`enrollments` `SELECT`, but lacks `SELECT` on `public.entitlements` and on every checked required entitlement field. An appropriate Admin RLS `SELECT` policy already exists. |
| `GET /v1/admin/audit/ledger-health` | **PRECISE PRIVILEGE/POLICY GAP CONFIRMED** | The aggregate requires entitlement visibility, yet `authenticated` lacks relation/column `SELECT`. Its Admin/tenant RLS policy already exists; empty/healthy synthesis remains prohibited. |

This is confirmation of the live privilege gap behind `SQLSTATE 42501`. It does **not** approve a
specific implementation. Before any Platform source change, the Platform Lane must reconcile this
metadata with the tracked migration lineage and exact API read projections, decide whether a new
forward-only migration is the minimal compatible remedy, and define a disposable-baseline regression
proof. A direct production grant, a blanket grant, role escalation, `service_role` substitution,
`SECURITY DEFINER` read wrapper, RLS bypass, policy weakening or database command remains prohibited.

## Required Platform Lane conclusion

The Platform Lane must return a source-only decision packet that identifies:

1. whether the tracked source lineage is missing the precise entitlement read compatibility change;
2. the smallest allowable forward-only migration objective, if and only if one is justified;
3. the exact API projection and tenant/Admin controls the migration must preserve;
4. tests requiring the actual `authenticated` role, request claims and RLS path on a disposable
   Platform-compatible baseline; and
5. what remains blocked pending the learner browser manifest.

No code is authorised by this record.

**READ-ONLY METADATA COLLECTION COMPLETE — NO APPLICATION TABLE ROWS OR PRODUCTION STATE WERE READ OR MODIFIED.**
