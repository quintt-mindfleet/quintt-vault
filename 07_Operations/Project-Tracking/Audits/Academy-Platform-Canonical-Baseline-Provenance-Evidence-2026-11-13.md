---
title: "Academy Platform Canonical Baseline Provenance Evidence"
type: platform-provenance-evidence-audit
status: path-b-negative-no-qualifying-artifact
captured_date: 2026-11-13
repository: academy-platform
branch: arena/337fbe28-academy-platform
source_revision: 51115f8a6bdd8b0e99bcdf2e2e670843d0c42211
scope: [ddl-provenance, disposable-baseline, rls-proof, migration-sequence]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Disposable-Baseline-Provenance-Path-B-Approval-2026-11-13]]"
  - "[[Academy-Infra-Disposable-Baseline-Design-2026-11-13]]"
  - "[[Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, provenance, ddl, test-baseline, read-only]
---

# Academy Platform Canonical Baseline Provenance Evidence

## Inspection boundary

The Platform Lane completed the Founder-approved Path B read-only source/Git provenance audit at clean
candidate commit `51115f8a6bdd8b0e99bcdf2e2e670843d0c42211`. It inspected the pinned tree, candidate
parent diff, migration/rollback/test/Auth-shim paths, selected schema/role/policy/ACL definitions,
type declarations and scoped documentation/tool references. It made no source/Git mutation, test,
database, network, AWS, local Mac or deployment action, and did not inspect environment files, secrets,
connection values, endpoint addresses or data payloads.

## Path B result

**PATH B NEGATIVE — NO QUALIFYING CANONICAL ARTIFACT EXISTS.**

The candidate tree contains 145 SQL files—116 forward migrations, 26 rollbacks, one Auth shim, one seed
file and one SQL test—but no standalone, frozen, data-free, load-once pre-candidate schema artifact.

| Candidate class | Result | Reason |
|---|---|---|
| Standalone canonical DDL/schema export | No artifact found | No source-tracked snapshot/export exists at candidate HEAD. |
| Migration/rollback tree | Not qualifying | Ordered change history/rollbacks are not a frozen catalog image and would require prohibited replay. |
| Auth shim | Insufficient fidelity | Test-only `auth.jwt()` support assumes an existing image; it does not supply roles, `auth.uid()`, entitlement RLS or ACL state. |
| SQL tests/test harnesses | Not qualifying | They assume a migrated database; one harness recreates `public` and replays sorted migrations. |
| Seed/type declarations/restore tools | Not qualifying | They are not a data-free load-once DDL baseline and/or imply data/reset/replay flows. |

Consequently no tracked artifact covers the required complete, pre-migration PostgreSQL schema,
`authenticated` role, transaction claims, `auth.uid()`/`auth.jwt()` compatibility,
`current_user_id()`, `current_tenant_id()`, `is_admin()`, entitlements, RLS, constraints, ACLs and
dependent users/enrollments state together.

## Migration-sequence result

- No files named `20261118000001` through `20261118000005` exist in the inspected candidate tree.
- Commit `51115f8a` has parent `d59ba9019a1a30fa6467e2390f3dc7b3493db9d7` and adds only
  `supabase/migrations/20261118170637_admin_entitlements_read_columns.sql`.
- It is the next tracked forward migration after
  `20261116000000_harden_fde_activity_evidence.sql`; no intervening tracked forward version or source
  dependency on an experimental migration was found.
- A qualifying frozen pre-candidate artifact could apply the candidate only without replaying
  experimental/history migrations, but no such artifact exists in current tracked Platform source.

This resolves the candidate tree sequence concern but does not prove execution or release safety.

## Required next governance action

Path B is exhausted without creating/changing anything. The only potential provenance route is now
**Path A**: a separately Founder-approved, controlled, read-only, schema-only DDL capture protocol that
would produce a scrubbed, data-free, frozen artifact for Vault review. Path A is not approved by this
record; no local Terminal or database action may occur unless Founder first approves a no-execution
capture-protocol design and then separately approves its execution.

**PLATFORM PROVENANCE EVIDENCE COMPLETE — PATH B NEGATIVE; NO SOURCE, DATABASE, AWS, OR DEPLOYMENT
CHANGE WAS MADE.**
