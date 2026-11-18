---
title: "Academy Infra Aurora Single-Migration Release Mechanism — Delegated Implementation Authority"
type: delegated-infra-source-implementation-authority
status: authorised-source-only-implementation
recorded_date: 2026-11-13
owner_lane: arena-2-infra-lane
repository: academy-infra
scope: [aurora-postgresql, one-migration-executor, rollback, sanitized-release-reporting]
protected_migration: 20261118170637_admin_entitlements_read_columns
protected_migration_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
expected_predecessor_migration: 20261116000000
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Hotfix-Source-Merge-Evidence-2026-11-13]]"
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

## Required Platform companion

Platform Lane must add the paired, source-controlled compensating-revocation artifact using the existing
Platform rollback convention. It must be limited to the inverse privilege delta for this migration and
return its file path, commit SHA and SHA-256. The Infra executor must not be presented as release-ready
until that artifact is available and checksum-pinned.

## Acceptance

Infra Lane returns a PR/commit, changed-file inventory, static validation results, exact sanitized
execution interface, references-only configuration contract, and proof that no production or secret
access occurred. Vault then reviews the mechanism together with the Platform revocation artifact before
issuing the only Local Mac production packet.

**INFRA SOURCE-ONLY IMPLEMENTATION AUTHORISED — ONE IMMUTABLE MIGRATION, ONE BOUNDED REVOCATION PATH,
NO GENERIC SQL RUNNER, NO SECRET VALUES AND NO PRODUCTION EXECUTION.**
