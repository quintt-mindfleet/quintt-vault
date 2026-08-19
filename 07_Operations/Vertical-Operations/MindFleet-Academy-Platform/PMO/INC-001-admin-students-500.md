---
title: "INC-001 — Admin Student Provisioning HTTP 500"
type: production-incident
status: open
version: v1.0
incident_id: INC-001
opened: 2026-08-20
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
classification: Internal — Authoritative
agent_scope: internal-exclude
severity: S2 — operator workflow impaired; learner path unaffected
related:
  - "[[MindFleet-Academy-Session-AP-S12-2026-08-20]]"
  - "[[PMO-academy-api-v1.0]]"
  - "[[PMO-academy-platform-v1.0]]"
  - "[[Production-Release-and-Observability-Baseline-v1.0]]"
tags: [academy-platform, incident, admin, students, http-500, rls]
---

# INC-001 — Admin Student Provisioning HTTP 500

## Summary

The administrator can authenticate and use the learner-facing platform, but the Admin → Students page fails to list students. The browser receives repeated HTTP 500 responses from `GET /v1/admin/students`, and the frontend displays `Failed to list students`.

The incident is isolated to the administrator student-provisioning workflow. Dashboard, module, lesson navigation, and lesson S03 completion were verified separately and are not currently classified as affected by this incident.

## Impact

| Surface | Impact | Current status |
|---|---|---|
| Learner authentication | None observed | Working |
| Dashboard | None observed | Working |
| Module/lesson access | None observed | Working; S03 completed |
| Admin student list | Cannot list students or search | Failing with HTTP 500 |
| Grant-free-access action | Not safely testable until list path is restored | Unverified |
| Payments/progress | No regression observed | Monitor during remediation |

## Technical path

The API route is protected by authentication, RLS transaction setup, and DB-authoritative admin role checking. It then performs a tenant-wide query against `public.users`, joins enrollment state, and separately fetches optional emails from Supabase Auth.

The strongest route-specific candidate is the Auth Admin email lookup. The implementation assumed that the Supabase Auth Admin list-users response was a bare array, while the production endpoint can return a wrapped object containing `users`. Iterating the wrapped object as an array throws before the route assembles the response, and the route converts that exception into HTTP 500. This path is isolated to `/v1/admin/students` and does not affect learner routes.

The approved fix is implemented on the non-main API branch `fix/admin-students-auth-response-shape` at commit `0de37b731bbd4abf9503b6075302e5f53c929de`. It normalizes wrapped and bare-array responses, filters malformed entries, and treats email lookup failure as non-fatal so the student list can return `(unknown)` email values. The fix has passed the targeted unit test, TypeScript build, lint with pre-existing warnings only, and diff validation. It is not deployed; production validation remains pending.

## Root-cause hypothesis — migration 0024 ruled out

The initial migration-0024 hypothesis is **rejected by read-only production verification**. Production contains migration `0024_identity_functions_security_definer`; production and repository both contain migrations `0001` through `0037`; no migrations are pending; and both `public.is_admin()` and `public.is_trainer()` are `SECURITY DEFINER` SQL functions owned by `postgres` with `STABLE` volatility and `SET search_path = public`.

Migration 0024 remains relevant evidence because it confirms that the known RLS-recursion mitigation is already active, but it is not the cause of the current HTTP 500.

The remaining verification path is to deploy the approved API-only fix through the controlled release process and test `/v1/admin/students`. If the 500 persists, resume investigation of API database-role behavior, auth identity/current-user resolution, other RLS policies, and route-specific SQLSTATE/query behavior.

Migration 0024 exists in the platform repository to prevent this recursion pattern:

```text
public.users RLS policy
  → public.is_admin()/public.is_trainer()
  → public.users scan
  → public.users RLS policy
  → recursive evaluation / stack-depth failure
```

On a multi-user tenant, this can produce a PostgreSQL stack-depth error while ordinary learner routes continue to work.

## Verification completed

The following read-only checks were completed against production project `dqveqtiypwbgvwromfhd` on 2026-08-20:

| Check | Result |
|---|---|
| Migration 0024 in production history | Confirmed |
| Production migration range | `0001` through `0037` applied |
| Repository migration range | `0001` through `0037` present |
| Pending migrations | Zero |
| `public.is_admin()` | Exists, `SECURITY DEFINER`, owner `postgres`, `STABLE`, `SET search_path = public` |
| `public.is_trainer()` | Exists, `SECURITY DEFINER`, owner `postgres`, `STABLE`, `SET search_path = public` |
| Database modified during verification | No; read-only queries only |
| Secrets or learner rows exported | No |

The original metadata queries were:

```sql
SELECT
  n.nspname AS schema_name,
  p.proname AS function_name,
  pg_get_function_identity_arguments(p.oid) AS arguments,
  p.prosecdef AS security_definer,
  pg_get_userbyid(p.proowner) AS owner
FROM pg_proc p
JOIN pg_namespace n ON n.oid = p.pronamespace
WHERE n.nspname = 'public'
  AND p.proname IN ('is_admin', 'is_trainer')
ORDER BY p.proname;

SELECT version, name
FROM supabase_migrations.schema_migrations
WHERE version = '0024';
```

No learner rows, credentials, service-role keys, or raw email addresses should be exported as incident evidence.

## Revised remediation plan

No database migration deployment is required. Do not run `supabase db push`, hand-edit production functions, weaken RLS, or patch the frontend to hide the failure.

The next engineering step is controlled deployment and canary validation of the API-only response-shape fix from branch `fix/admin-students-auth-response-shape`, commit `0de37b731bbd4abf9503b6075302e5f53c929de`. Do not change the database, RLS policies, frontend, or learner routes. If the 500 persists after deployment, capture the exact SQLSTATE/error signature and resume API role, auth identity, RLS, tenant-context, and route-specific query investigation.

After the API fix, validate the admin list, safe search, and grant-access idempotency. Then re-run student sign-in, Dashboard, Module, Lesson S03, progress, payment-entitlement, and API health smoke checks.

## Closure criteria

This incident can move to resolved only when:

1. Migration 0024 is recorded as applied in production.
2. Both identity helpers are verified as `SECURITY DEFINER` with the intended `search_path`.
3. `GET /v1/admin/students` returns a successful response for the approved admin account.
4. Search works without a 500.
5. Grant-access is tested safely and remains idempotent/audited.
6. Learner auth, lesson access, payment entitlement, and progress integrity show no regression.
7. The API log no longer records the incident signature.

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.2 | 2026-08-20 | **API candidate fix prepared.** Route-specific Auth Admin response-shape failure identified; branch `fix/admin-students-auth-response-shape` commit `0de37b731bbd4abf9503b6075302e5f53c929de` normalizes wrapped/bare responses and makes email lookup non-fatal. Targeted tests, build, lint, and diff validation passed; production deployment and admin-path acceptance remain pending. | Manus AI / Founder-approved work record |
| v1.1 | 2026-08-20 | **Migration-0024 hypothesis rejected.** Read-only production verification confirmed migration 0024 applied, migrations 0001–0037 in sync with repository, zero pending migrations, and both identity helpers already `SECURITY DEFINER` with `SET search_path = public`. Incident remains open; investigation moves to API role, auth identity, other RLS policies, and route-specific query behavior. | Manus AI / Founder-approved work record |
| v1.0 | 2026-08-20 | Opened incident for isolated `/v1/admin/students` HTTP 500; recorded migration-0024 hypothesis and approval-gated remediation. | Manus AI / Founder-approved work record |
