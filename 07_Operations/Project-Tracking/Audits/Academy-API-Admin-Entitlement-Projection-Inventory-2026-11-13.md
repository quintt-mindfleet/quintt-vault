---
title: "Academy API Admin Entitlement Projection Inventory"
type: api-source-projection-inventory
status: completed-no-code-authorised
captured_date: 2026-11-13
repository: academy-api
branch: arena/d25201e9-academy-api
source_revision: 6c84d444211e07495154bc76d26aa6f3c3f73d41
scope: [admin-students, admin-ledger-health, entitlements, rls]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Entitlement-Access-Reconciliation-2026-11-13]]"
  - "[[Academy-Aurora-Admin-Metadata-Confirmation-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, api, admin, entitlements, rls, read-only]
---

# Academy API Admin Entitlement Projection Inventory

## Inspection boundary

The Arena 2 API Lane completed static, read-only source inspection at branch
`arena/d25201e9-academy-api`, revision `6c84d444211e07495154bc76d26aa6f3c3f73d41`; it reported a
clean worktree. It inspected `src/routes/admin/students.ts` lines 32–175 and
`src/routes/admin/audit.ts` lines 9–17 and 51–83, including their middleware registrations, local
helpers and response mapping. No source, test, dependency, database, AWS, browser, external-service or
deployment action occurred.

This inventory is a source contract, not a grant recommendation or an authorisation for source code or
Platform change.

## Exact existing Admin reads

### `GET /v1/admin/students`

The handler uses an explicit `LEFT JOIN LATERAL` entitlement query at
`students.ts` lines 102–109. It contains no `SELECT *`, shared entitlement projection or dynamic
entitlement fragment.

| Entitlement input | Existing source purpose | Response exposure |
|---|---|---|
| `user_id` | Correlates `ent1.user_id = u.id`. | Internal only. |
| `tenant_id` | Correlates `ent1.tenant_id = u.tenant_id`; outer roster scopes `u.tenant_id = $1`. | Internal only. |
| `source` | Selected as `entitlement_source`; its truthiness controls whether the entitlement object is emitted. | `students[].entitlement.source` |
| `status` | Selected; not used as a selection predicate. | `students[].entitlement.status` |
| `reason` | Selected. | `students[].entitlement.reason` |
| `transaction_reference` | Selected. | `students[].entitlement.transaction_reference` |
| `verified_at` | Selected. | `students[].entitlement.verified_at` |
| `updated_at` | Primary `ORDER BY ... DESC NULLS LAST` input; selected. | `students[].entitlement.updated_at` |
| `created_at` | Secondary `ORDER BY ... DESC` input. | Internal only. |

The exact latest-row rule is `ORDER BY ent1.updated_at DESC NULLS LAST, ent1.created_at DESC LIMIT 1`.
There is no entitlement status condition, active-only rewrite, entitlement-enrollment join, offset or
further tie-breaker. An absent visible lateral row remains `entitlement: null`; no source result becomes
an empty entitlement object.

### `GET /v1/admin/audit/ledger-health`

The handler uses one inline, unaliased `FROM public.entitlements` aggregate at `audit.ts` lines 53–64.
It has no join, grouping, order, limit, offset, dynamic SQL, `SELECT *`, `COUNT(id)`, distinct-user
count or latest-row calculation. `COUNT(*)` is the row-count input.

| Entitlement input | Existing source purpose | Response exposure |
|---|---|---|
| `tenant_id` | `WHERE tenant_id = $1`, with caller tenant as `$1`. | Internal only. |
| `status` | Filtered counts for `suspended`, `revoked` and `active`. | Counts only; no raw status. |
| `suspended_by` | `IS NULL` within suspended missing-evidence count. | Internal only. |
| `suspended_at` | `IS NULL` within suspended missing-evidence count. | Internal only. |
| `suspension_reason` | `IS NULL` within suspended missing-evidence count. | Internal only. |
| `revoked_by` | `IS NULL` within revoked missing-evidence count. | Internal only. |
| `revoked_at` | `IS NULL` within revoked missing-evidence count. | Internal only. |
| `revocation_reason` | `IS NULL` within revoked missing-evidence count. | Internal only. |

Both incomplete-evidence predicates use `IS NULL`, not empty-string checks. A row missing evidence is
also included in its status total. The zero defaults are reached only after a successful query.

## Combined source projection

The two statements reference exactly 15 distinct entitlement columns:

```text
user_id
tenant_id
source
status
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

Shared by both routes: `tenant_id`, `status`.

## Protected API behaviour confirmed in source

- Students uses latest `updated_at`, then `created_at`; it does not filter to latest active.
- No visible entitlement remains `entitlement: null`; an empty roster remains `{ students: [] }`.
- Ledger Health successful empty tenant response is HTTP 200, zero counts, `healthy: true`.
- Incomplete visible suspension/revocation evidence is HTTP 200, `healthy: false`.
- Either entitlement query failure returns its existing HTTP 500 `INTERNAL_SERVER_ERROR` envelope;
  neither handler synthesizes empty/healthy data after failure.
- Both route chains run authentication, RLS middleware and `requireRole(['admin'])` before their
  handlers. Both scope tenant reads at the API query boundary; database RLS isolation is separately
  confirmed by Platform/Aurora evidence.

## Joint implementation gate

The Platform Lane must now produce a **no-code final implementation design** that reconciles these exact
inputs with PostgreSQL privilege semantics, including the existing Ledger Health `COUNT(*)` aggregate.
It must choose no mechanism until it states whether the actual query can work with any narrower
projection and how the disposable-baseline proof will establish that conclusion. A direct production
grant, historical migration edit, API rewrite, service-role substitution, owner/definer read path, role
escalation and RLS bypass remain prohibited.

**API ADMIN PROJECTION INVENTORY COMPLETE — NO SOURCE, DATABASE, AWS, BROWSER STATE, OR DEPLOYMENT CHANGE WAS MADE.**
