---
title: "Academy Infra Aurora Single-Migration Release Mechanism — Delegated Implementation Authority"
type: delegated-infra-source-implementation-authority
status: candidate-pr-awaiting-revocation-binding-and-service-reference-contract
recorded_date: 2026-11-13
owner_lane: arena-2-infra-lane
repository: academy-infra
scope: [aurora-postgresql, one-migration-executor, rollback, sanitized-release-reporting]
protected_migration: 20261118170637_admin_entitlements_read_columns
protected_migration_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
expected_predecessor_migration: 20261116000000
platform_main_with_rollback: 8b71c918e03402e7327b49da00bf24224e1764a9
rollback_artifact: supabase/rollbacks/20261118170637_admin_entitlements_read_columns.sql
rollback_artifact_sha256: 5501510c3abfb026c777a93c5dabe61249b38cd7566bd62105a4d779f197452d
infra_candidate_pull_request: 2
infra_candidate_commit: 1483d25063bc36cde5efd1f75b4fd2238327e1ca
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Hotfix-Source-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Revocation-Artifact-Evidence-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Release-Delegated-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Release-Validation-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, infra, aurora, migration, release, rollback, founder-delegated]
---

# Academy Infra Aurora Single-Migration Release Mechanism — Delegated Implementation Authority

## Decision and scope

`INFRA-HOTFIX-AURORA-RELEASE-RUNBOOK-01` found no existing repository-owned Aurora release mechanism.
Under Founder-delegated delivery authority, Infra Lane is authorised to implement the minimum bounded
source-only mechanism needed to release and, if necessary, revoke **only** merged Platform migration
`20261118170637_admin_entitlements_read_columns`.

This authority is for source-controlled implementation and static validation only. It does not authorise
any database connection, Aurora/EC2/AWS access, secret inspection, credential value recording,
production execution, infrastructure creation or deployment.

## Required implementation contract

The implementation must be owned by `academy-infra` and include a tracked runbook plus a fail-closed
single-migration executor and paired compensating-revocation path. It must:

1. accept only named configuration/secret references through the authorised execution environment; never
   store, print, accept as a CLI literal, or log connection strings, hostnames, passwords, tokens or raw
   environment values;
2. bind to the immutable migration identifier and protected SHA-256 in this record, calculate the source
   artifact digest before database write access, and stop on mismatch;
3. preflight the intended non-secret database sentinel, PostgreSQL compatibility, execution-role scope,
   existing migration ledger, expected predecessor `20261116000000`, and absence of the target migration
   from the ledger; all preflight failures must stop without mutation;
4. apply exactly one pinned forward migration under a bounded lock and one explicit transaction with
   fail-fast error handling plus local lock/statement timeouts;
5. atomically record only that migration in the established existing migration ledger, never create a
   replacement ledger, replay history, reset/rebuild `public`, clone/export data, traverse directories,
   apply multiple files or run a generic arbitrary-SQL interface;
6. provide a checksum-pinned, equally bounded companion revocation operation that can remove only the
   candidate-added column privileges, has equivalent preflight/lock/timeout/ledger safeguards, and never
   drops schemas, deletes migration history or changes application rows;
7. emit only a sanitized structured status: migration identifier, digest match result, preflight pass/fail,
   lock/transaction outcome, post-apply privilege-check result and duration. It must never emit raw SQL,
   logs, connection details, hostnames, credentials, role metadata or business data.

## Platform companion complete

Platform Lane merged the paired, source-controlled compensating-revocation artifact in PR #31. Its path,
Platform `main` commit and SHA-256 are pinned in this record and evidenced in
`[[Academy-Platform-Hotfix-Revocation-Artifact-Evidence-2026-11-13]]`. It is limited to the inverse
privilege delta for this migration.

## Candidate implementation and required finalisation

Infra Lane created source-only PR #2 at `1483d25063bc36cde5efd1f75b4fd2238327e1ca`, containing the
manifest, executor, runbook and 12 passing offline tests. It correctly fails closed until the Platform
rollback input is bound. The lane must now update that same candidate to:

1. bind the pinned rollback artifact path and SHA-256 in the manifest, mark rollback readiness only after
   checksum validation, and retain the manifest's fail-closed behavior;
2. use a ledger-preserving compensating action (`none`) unless tracked repository evidence establishes a
   safer existing alternative. A rollback must never delete or rewrite applied migration history;
3. support an explicitly named local libpq service-profile reference as a non-secret execution option,
   without hardcoding a profile name, exposing a service value or weakening the existing named
   secret-reference mode. The service-profile mode must have the same target, role, ledger, checksum,
   timeout, lock, transaction and sanitized-output protections;
4. add or update offline tests for rollback binding, safe service-profile name validation/propagation and
   ledger-preserving revocation behavior; and
5. return the amended PR/commit, changed-file inventory and static test results. No merge, database
   connection, AWS access or secret access is authorised in this finalisation task.

## Acceptance

Vault reviews the finalised Infra candidate together with the merged Platform revocation artifact before
routing the normal Infra PR merge. Only then may Vault issue the single Local Mac production packet.

**INFRA SOURCE-ONLY IMPLEMENTATION ACTIVE — ONE IMMUTABLE MIGRATION, ONE PINNED BOUNDED REVOCATION
PATH, LEDGER-PRESERVING ROLLBACK, NO GENERIC SQL RUNNER, NO SECRET VALUES AND NO PRODUCTION EXECUTION.**
