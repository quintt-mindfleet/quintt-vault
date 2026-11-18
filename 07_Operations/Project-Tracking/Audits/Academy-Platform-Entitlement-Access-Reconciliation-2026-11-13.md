---
title: "Academy Platform Entitlement Access Reconciliation"
type: platform-source-to-live-reconciliation
status: completed-no-code-authorised
captured_date: 2026-11-13
repository: academy-platform
branch: arena/337fbe28-academy-platform
source_revision: d59ba9019a1a30fa6467e2390f3dc7b3493db9d7
scope: [entitlements, rls, authenticated, admin-students, admin-ledger-health]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Aurora-Admin-Metadata-Confirmation-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, aurora, postgresql, rls, entitlements, read-only]
---

# Academy Platform Entitlement Access Reconciliation

## Inspection boundary

The Arena 2 Platform Lane performed static source inspection plus comparison with the Vault's
read-only Aurora metadata evidence. It made no source change and did not use a terminal, run tests,
access a database or AWS, deploy, commit or push. The lane reported branch
`arena/337fbe28-academy-platform` at
`d59ba9019a1a30fa6467e2390f3dc7b3493db9d7`. Its current clean/dirty state was not rechecked because
terminal execution was prohibited; pre-existing work, if any, was not touched.

## Reconciled Platform lineage

| Concern | Tracked source lineage | Reconciliation result |
|---|---|---|
| Entitlement relation and latest-read index | `supabase/migrations/0043_entitlement_ledger.sql` lines 5–51 creates `public.entitlements`, including `(tenant_id, user_id, updated_at DESC)`. `0047_entitlement_suspension_evidence.sql` adds suspension fields. `0056_org_schema.sql` widens the source check only. | The live relation/required evidence fields exist; no missing relation or column explains the Admin failures. |
| RLS policies | `0043_entitlement_ledger.sql` lines 53–74 enables RLS and defines the authenticated Admin/tenant SELECT, INSERT, UPDATE and no-delete policies. | Live RLS and all four policies match source. The SELECT policy governs visible rows but does not confer relation or column SELECT privilege. |
| Role grants | `0013_fix_chunks_rls_and_grants.sql` grants reads on older named relations, including `users` and `enrollments`, but not `entitlements`. `0015_grants_for_service_role.sql` grants to `service_role`, not `authenticated`. `0043` adds policy without the entitlement read grant. `0053` contains a coupons-only grant convention; `0055` only revokes unrelated privileges. | The source lineage explains the observed state: `authenticated` can select `users`/`enrollments` but lacks effective entitlement SELECT. |
| Claim/Admin helpers | `0001_postgres_identities.sql` defines `current_user_id()` and `current_tenant_id()` from request claims; `0024_identity_functions_security_definer.sql` makes `is_admin()` a definer helper checking `public.users.role`. | Helper identity/ownership/security metadata matches the live evidence. `is_admin()` establishes authority only; it does not lend outer-query relation privilege. |
| Evidence constraints | `0043` validates revocation evidence. `0047` adds the suspension evidence condition `NOT VALID`. | Live constraint validation matches source. A legacy gap is possible but not asserted; Ledger Health must preserve its incomplete-visible-evidence behaviour. |

## Determination

**PRECISE PRIVILEGE/POLICY GAP CONFIRMED.**

The two existing Admin routes reach `public.entitlements` under the transaction-local
`authenticated` invoker. Live metadata confirms schema usage and preceding-relation SELECT access, but
no table-level or checked-column SELECT on `public.entitlements`. The Admin/tenant RLS SELECT policy is
already present. PostgreSQL denies the query before that policy can filter rows, explaining the observed
`42501`.

This is not a defective RLS predicate, a missing route, an empty-data state, or evidence for privilege
escalation. It does not establish why the historical ACL was absent.

## Future implementation boundary — not yet authorised

Before a future Platform change can be authorised, API source must provide the exact entitlement
projection, filter/join/order inputs and aggregate inputs of both existing Admin statements. The
possible future objective is limited to the entitlement read capability those two statements require
under `authenticated`, while preserving:

- transaction-local request claims and the existing `authenticated` role;
- API `public.is_admin()` enforcement;
- current tenant/Admin RLS predicate and cross-tenant exclusion;
- no write capability;
- no `service_role`, owner, RLS-bypass, role-escalation or definer-read path;
- a new forward-only change after live ledger head `20261116000000 harden_fde_activity_evidence`, with
  no historical migration edits, reset or replay;
- a recovery plan that removes only the newly approved capability and records that removal would restore
  the existing `42501` if API code still depends on it.

The Platform Lane explicitly did **not** choose a grant mechanism or column list. Its probe list is not
a grant list.

## Required disposable-baseline proof

Any later implementation must use synthetic data and a disposable baseline compatible with the
reconciled role/ACL/RLS/helper/constraint metadata. It must exercise actual request claims,
`authenticated`, RLS and the same API transaction path. Owner-level fixture setup is not proof.

Required tests include: latest entitlement by `updated_at` rather than latest active; no entitlement
maps to `null`; legitimate empty roster/tenant responses; complete and incomplete visible evidence;
non-Admin denial; tenant isolation; observed missing-ACL `42501` mapping to HTTP 500; and only the
reviewed read capability changing after the forward migration. No production clone, reset, historical
replay, service-role fixture shortcut or constraint weakening is permitted.

## Routing outcome

| Next required packet | Relay to Arena 2 lane | Purpose |
|---|---|---|
| `API-ADMIN-PROJECTION-01` | API Lane | Produce the exact existing Admin SQL entitlement projection/filter/order/aggregate inventory, with no source change. |
| Actual browser request capture | API Lane after collection | Map six learner Analytics 404s only after a fresh privacy-safe browser manifest contains actual method/path/component/UI evidence. |

**PLATFORM RECONCILIATION COMPLETE — NO SOURCE, DATABASE, AWS, OR DEPLOYMENT CHANGE WAS MADE.**
