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

The optional service-role email lookup is not the leading cause because the route intentionally continues with an empty email map if the service-role key is unavailable. The failure is more likely in the admin role helper, RLS transaction, or tenant-wide `public.users` query.

## Leading root-cause hypothesis

**High confidence, pending production verification:** production is missing migration 0024 or is running an older definition of `public.is_admin()` / `public.is_trainer()` without `SECURITY DEFINER`.

Migration 0024 exists in the platform repository to prevent this recursion pattern:

```text
public.users RLS policy
  → public.is_admin()/public.is_trainer()
  → public.users scan
  → public.users RLS policy
  → recursive evaluation / stack-depth failure
```

On a multi-user tenant, this can produce a PostgreSQL stack-depth error while ordinary learner routes continue to work.

## Verification required

Run read-only metadata checks in the production Supabase project:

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

## Remediation plan

If migration 0024 is absent or either helper is not security definer, deploy the existing migration through the controlled `academy-platform` migration workflow. Do not hand-edit production functions, weaken RLS, or patch the frontend to hide the failure. Before `supabase db push`, verify that no unrelated migration is pending.

After deployment, validate the admin list, safe search, and grant-access idempotency. Then re-run student sign-in, Dashboard, Module, Lesson S03, progress, payment-entitlement, and API health smoke checks.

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
| v1.0 | 2026-08-20 | Opened incident for isolated `/v1/admin/students` HTTP 500; recorded migration-0024 hypothesis and approval-gated remediation. | Manus AI / Founder-approved work record |
