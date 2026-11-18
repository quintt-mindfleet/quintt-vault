---
title: "Academy Platform Admin Compatibility Implementation Result"
type: platform-implementation-result
status: source-implemented-proof-blocked-not-release-ready
reported_date: 2026-11-13
repository: academy-platform
branch: arena/337fbe28-academy-platform
baseline_revision: d59ba9019a1a30fa6467e2390f3dc7b3493db9d7
candidate_revision: 51115f8a6bdd8b0e99bcdf2e2e670843d0c42211
scope: [entitlements, authenticated, rls, admin-students, admin-ledger-health]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Admin-Entitlement-Compatibility-Approval-2026-11-13]]"
  - "[[Academy-Platform-Admin-Read-Compatibility-Design-2026-11-13]]"
  - "[[Academy-API-Admin-Entitlement-Projection-Inventory-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, entitlements, migration, rls, proof-blocked, no-release]
---

# Academy Platform Admin Compatibility Implementation Result

## Reported source delivery

The Platform Lane reports a clean starting worktree on its assigned branch at
`d59ba9019a1a30fa6467e2390f3dc7b3493db9d7`. It added only:

```text
supabase/migrations/20261118170637_admin_entitlements_read_columns.sql
```

It committed and pushed the assigned Platform Lane branch with:

```text
51115f8a6bdd8b0e99bcdf2e2e670843d0c42211
Grant column-scoped Admin entitlement reads
```

No pull request was opened, no branch was merged to `main`, and no database, AWS, EC2, browser or
deployment action occurred. The lane reports a clean worktree after commit.

## Candidate migration capability

The candidate migration contains one approved column-specific `SELECT` capability for
`authenticated` on exactly these `public.entitlements` fields:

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

The report states that it adds no table-wide SELECT, `id` access, unlisted-column access, write
privilege, grant option, RLS-policy/helper/role/ownership/`BYPASSRLS` change, service-role path,
owner-role path or `SECURITY DEFINER` wrapper. API source and existing query semantics remain unchanged.

The reported version is later than authoritative live ledger head
`20261116000000 harden_fde_activity_evidence` and does not reuse or reference the prohibited
experimental versions `20261118000001`–`20261118000005`.

## Validation completed

The Platform Lane reports successful static validations:

- `git diff --check`;
- `git diff --cached --check`; and
- `git diff --check HEAD`.

Its static review found one added migration with one statement, exact target role/relation and the exact
15-column list. This is source validation only; it does not establish live or disposable runtime
behaviour.

## Proof status — release gate remains blocked

```text
DISPOSABLE PROOF: BLOCKED
PLATFORM SQL/RLS PROOF: NOT RUN
API HTTP REGRESSION: REQUIRED
PRODUCTION ACTION: NOT AUTHORIZED
```

The Platform Lane found no existing safe Platform-compatible disposable baseline. The organisation
harness resets/replays migrations; the default RLS suite uses a Supabase client; the standalone SQL test
assumes a pre-provisioned database; local PostgreSQL tooling and project test dependencies were absent.
The lane correctly did not provision/contact a database, install dependencies, replay/reset migrations,
or access production.

As a result, none of the following has been executed yet: actual `authenticated` privilege evaluation,
RLS/claim-helper behaviour, the unchanged Ledger Health `COUNT(*) FILTER` statement, API HTTP response
semantics, tenant isolation or the missing-capability `42501` regression. The branch is **not merge- or
release-ready**.

## Required pre-merge review

Before a proof/merge decision, retain these explicit gates:

1. A bounded Infra Lane source audit must identify an already-safe non-production, disposable baseline
   or document its absence; it may not create infrastructure or access production.
2. The chosen baseline must prove the exact migration and unchanged API query surface under the real
   transaction-role/claims/RLS boundary.
3. An API Lane regression task remains required for actual HTTP route behaviour after a compatible
   baseline is available.
4. A migration-sequence review must confirm the candidate version has no unapproved predecessor
   dependency before any merge/release; the candidate must not cause experimental migrations to be
   applied, replayed or revived.
5. Vault review of the Platform diff/commit, proof evidence, API regression and rollback implication is
   required before a PR/merge-to-`main` decision. Local Mac deployment activity remains out of scope.

## Independent verification note

Vault attempted a read-only GitHub API verification of the reported Platform commit/branch but received
GitHub integration HTTP `403 Resource not accessible by integration`. This does not invalidate the
Platform Lane report or change the source boundary; it means Vault cannot independently retrieve that
private-repository commit through its current GitHub integration scope. No authentication workaround was
attempted.

**PLATFORM SOURCE IMPLEMENTATION RECORDED — DISPOSABLE PROOF IS BLOCKED; NO MERGE, PRODUCTION DATABASE,
AWS, OR DEPLOYMENT ACTION IS AUTHORISED.**
