---
title: "Academy Platform Admin Read Compatibility Design"
type: platform-implementation-design
status: ready-for-founder-contract-approval
captured_date: 2026-11-13
repository: academy-platform
branch: arena/337fbe28-academy-platform
source_revision: d59ba9019a1a30fa6467e2390f3dc7b3493db9d7
scope: [entitlements, authenticated, rls, admin-students, admin-ledger-health]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-API-Admin-Entitlement-Projection-Inventory-2026-11-13]]"
  - "[[Academy-Platform-Entitlement-Access-Reconciliation-2026-11-13]]"
  - "[[Academy-Aurora-Admin-Metadata-Confirmation-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, postgresql, privileges, rls, entitlements, admin, approval-required]
---

# Academy Platform Admin Read Compatibility Design

## Status and inspection boundary

The Arena 2 Platform Lane completed a static, no-code final design at branch
`arena/337fbe28-academy-platform`, revision `d59ba9019a1a30fa6467e2390f3dc7b3493db9d7`. Its current
worktree was not rechecked because execution was intentionally prohibited; no existing work was
touched. It inspected the entitlement/RLS/helper/grant migrations only and made no source, Git, test,
database, AWS or deployment change.

**The design is ready for Founder contract approval only. It is not authorization to implement, apply,
or deploy any migration.**

## Fixed root cause

The request path has separate controls that must remain separate:

1. API authentication and `requireRole(['admin'])` establish the caller's application authority.
2. The API transaction sets the database invoker to `authenticated` and supplies transaction-local
   claims.
3. `public.is_admin()` is `SECURITY DEFINER` only for its own authorization calculation; it does not
   lend relation privilege to the outer query.
4. Entitlement RLS confines an otherwise permitted read to the caller's tenant and Admin role.
5. PostgreSQL relation/column privileges decide whether `authenticated` may issue the read at all.

Aurora metadata and Platform source reconcile to the same defect: `authenticated` has schema usage and
reads on `users`/`enrollments`, but lacks the entitlement read privilege. The RLS SELECT policy exists
and is correct; it cannot be evaluated until PostgreSQL allows the query. This is the direct cause of
`SQLSTATE 42501`.

## Locked API read surface

The exact source inventory is retained in
`[[Academy-API-Admin-Entitlement-Projection-Inventory-2026-11-13]]`.

| Existing route | Required entitlement columns |
|---|---|
| `GET /v1/admin/students` | `user_id`, `tenant_id`, `source`, `status`, `reason`, `transaction_reference`, `verified_at`, `updated_at`, `created_at` |
| `GET /v1/admin/audit/ledger-health` | `tenant_id`, `status`, `suspended_by`, `suspended_at`, `suspension_reason`, `revoked_by`, `revoked_at`, `revocation_reason` |

The combined capability envelope contains exactly 15 columns:

```text
tenant_id
status
user_id
source
reason
transaction_reference
verified_at
updated_at
created_at
suspended_by
suspended_at
suspension_reason
revoked_by
revoked_at
revocation_reason
```

Students must preserve the current latest-row order (`updated_at DESC NULLS LAST`, then `created_at
DESC`) without an active-status filter. Ledger Health must preserve its current `COUNT(*) FILTER`
aggregates and missing-evidence `IS NULL` predicates. Neither statement references `id`; no API rewrite
to `COUNT(id)` is justified.

## PostgreSQL capability design

The Platform Lane concluded from PostgreSQL privilege semantics:

- column-specific SELECT on every column referenced by the current Students statement can execute that
  statement without table-wide SELECT;
- column-specific SELECT on the named Ledger Health filter/predicate columns can execute the existing
  `COUNT(*)` statement; `COUNT(*)` counts rows and is not `SELECT *` or a requirement for `id` access;
  and
- end-to-end execution still requires disposable-baseline proof under the actual API transaction role,
  claim helpers and RLS path.

### Proposed future migration effect — approval required

A single forward-only Platform migration would grant `authenticated` **SELECT only on the 15 named
columns above** of `public.entitlements`. It would provide no table-wide SELECT, no unlisted column
access, no write access, no grant option and no change to roles, policies, helpers, ownership, RLS or
constraints.

The migration must be newly created after authoritative ledger head
`20261116000000 harden_fde_activity_evidence`, use the established UTC migration naming convention,
and never modify/replay historical migrations. Its exact filename/version is chosen only at implementation
against the then-current approved migration head.

## Required preserved controls

The future change must preserve all of the following:

- `authenticated` remains the database invoker;
- API Admin gate and `public.is_admin()` remain in place;
- current entitlement Admin/tenant RLS SELECT predicate remains unchanged;
- `authenticated` retains `rolbypassrls = false`;
- no `service_role`, owner, definer-read wrapper, role escalation, direct production grant or policy
  weakening;
- no API route/query rewrite, including no `COUNT(id)` substitution;
- Students `null` entitlement and empty roster semantics;
- Ledger Health empty/healthy, incomplete/unhealthy and privilege-error/500 semantics; and
- all unrelated application, identity, learner Analytics, Frontend, Tutor, AWS, EC2, Caddy and
  deployment boundaries.

## Required disposable-baseline proof

Before release, prove in an isolated non-production baseline using synthetic data only:

1. baseline missing capability: both real unchanged statements produce `42501` and their current HTTP
   500 response;
2. candidate capability: table-wide entitlement SELECT remains false, the 15 named column reads are
   true, a representative unlisted field such as `id` remains unreadable, and both real unchanged
   statements succeed for an authorised Admin;
3. Students latest `updated_at`, then `created_at`, including a non-active latest row and a no-visible-
   entitlement `null` result;
4. Admin/non-Admin boundary, tenant isolation through actual RLS, empty roster and empty-tenant
   semantics;
5. complete versus incomplete visible suspension/revocation evidence, preserving HTTP 200
   `healthy: false` for incomplete evidence; and
6. metadata/source comparison proving no other ACL, policy, helper, role, RLS, write capability or
   historical migration changed.

The baseline must exercise real transaction claims, `authenticated`, `is_admin()` and current RLS. It
must not use production data, production clone, historical replay, reset, service-role fixture, owner
execution or weakened constraints.

## Release and rollback boundary

Any later rollback is an independently reviewed forward-only action: removing this capability while
API remains unchanged deliberately restores `42501` and HTTP 500. Before an approved deployment,
record the migration identifier/digest, exact unchanged API revision/statements, target baseline,
metadata diff, disposable-proof results, release order and reversal implication. No deployment operation
is authorized by this design.

## Founder decision required

Approve or hold the following exact scope:

> Authorize the Platform Lane to implement one new forward-only migration granting `authenticated`
> column-specific entitlement SELECT on exactly the 15 locked columns, and to add/run only the focused
> disposable-baseline proof. No API query change, no learner Analytics work, no Frontend change, no
> direct production database action and no deployment are included.

**PLATFORM FINAL DESIGN COMPLETE — NO SOURCE, DATABASE, AWS, OR DEPLOYMENT CHANGE WAS MADE.**
