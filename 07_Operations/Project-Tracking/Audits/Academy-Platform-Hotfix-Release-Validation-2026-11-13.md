---
title: "Academy Platform Hotfix — Source Release Validation"
type: platform-release-validation
status: source-gate-passed-operations-gate-blocked
validation_date: 2026-11-13
repository: academy-platform
main_sha: d59ba9019a1a30fa6467e2390f3dc7b3493db9d7
candidate_sha: 51115f8a6bdd8b0e99bcdf2e2e670843d0c42211
candidate_branch: origin/arena/337fbe28-academy-platform
merge_base_sha: d59ba9019a1a30fa6467e2390f3dc7b3493db9d7
migration: 20261118170637_admin_entitlements_read_columns
migration_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Hotfix-Release-Delegated-Authority-2026-11-13]]"
  - "[[Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, hotfix, release-validation, entitlements]
---

# Academy Platform Hotfix — Source Release Validation

## Validated source boundary

Platform Lane completed `PLATFORM-HOTFIX-RELEASE-VALIDATION-01` without contacting production or
modifying source. Current `origin/main` and the candidate merge base are both
`d59ba9019a1a30fa6467e2390f3dc7b3493db9d7`. Candidate
`51115f8a6bdd8b0e99bcdf2e2e670843d0c42211` is one commit ahead, zero behind, and can fast-forward
cleanly. No PR existed at validation time.

The exact candidate delta is one added file only:
`supabase/migrations/20261118170637_admin_entitlements_read_columns.sql` (17 additions, no deletions).
Its SHA-256 is recorded in this document front matter. It grants `authenticated` column-scoped `SELECT`
on exactly the locked 15 `public.entitlements` fields and nothing else.

Static checks passed: Git diff whitespace validation, isolated Python validation and the tracked
`contracts/check-conformance.sh` conformance check. The source inspection found no table-wide SELECT,
`id` or other unlisted-column access, writes, `COPY`, role change, grant option, RLS/policy/helper/API
change, membership or bypass-RLS change. Prohibited experimental versions
`20261118000001` through `20261118000005` are absent and the candidate has no dependency on them.

## Decision: source merge may proceed

The **source gate passes**. Vault directs the Platform Lane to create a normal PR for this exact existing
candidate and merge only that validated one-file change to `main`. This is a source-control action only;
it does not apply a migration or access production.

## Operations gate: blocked pending canonical Aurora release runbook

The **production operations gate fails** because the tracked Platform source does not establish a safe
Aurora migration path or a tracked rollback procedure for this hotfix. Its Supabase workflow documents
`supabase db push` but does not establish an Aurora route, while the separate `npm run db:migrate` path
rebuilds `public` and is explicitly not a hotfix release command. No tracked rollback/revocation
procedure exists.

No Local Mac deployment command may be improvised from those incomplete paths. The only permitted next
operational task is `INFRA-HOTFIX-AURORA-RELEASE-RUNBOOK-01`: a read-only Infra Lane inspection of the
canonical `academy-infra` repository to establish the normal Aurora migration/release and rollback
procedure, or identify the bounded source work required to create one. It may not access production,
AWS, credentials, application data or deployment controls.

**SOURCE GATE PASSED; PRODUCTION OPERATIONS GATE BLOCKED ONLY BY THE MISSING CANONICAL AURORA RELEASE
RUNBOOK. SOURCE MERGE PROCEEDS; LOCAL MAC RELEASE WAITS FOR THE INFRA RUNBOOK RESULT.**
