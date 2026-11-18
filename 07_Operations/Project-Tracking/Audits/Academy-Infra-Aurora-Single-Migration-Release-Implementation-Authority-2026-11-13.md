---
title: "Academy Infra Aurora Single-Migration Release Mechanism — Delegated Implementation Authority"
type: delegated-infra-source-implementation-authority
status: merged-infra-test-patch-local-pass-pr-presentation-pending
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
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Review-2026-11-13]]"
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Infra-Preflight-Symbolic-Diagnostic-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Forward-Artifact-Verifier-Static-Review-Authority-2026-11-13]]"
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

## Candidate implementation and Vault review

Infra Lane amended source-only PR #2 at `8125d7dc1d34ebc970258fdf8de6a4984ac1325e`. The manifest now
pins the merged Platform rollback path and SHA-256, marks rollback `READY`, preserves ledger history
with `ledger_action: none`, binds the forward relative path/predecessor/metadata target, and fails closed
on a mismatch. The executor implements an explicit named local libpq service-profile option with strict
non-secret identifier validation, isolated `PGSERVICE` child propagation and sanitized output.

The candidate's reported changed-file boundary remains the migration manifest, executor, runbook and
focused tests. Diff, compilation, JSON validation, CLI help validation and all 15 offline unit tests
passed. No merge, database connection, AWS access, secret access or production action occurred.

`[[Academy-Infra-Aurora-Single-Migration-Release-Review-2026-11-13]]` accepts the candidate source
boundary and authorises normal merge of PR #2. The merge remains source-only.

## Source merge and next stage

Infra PR #2 merged normally at `683d193e522858d7ec43dc73b205e28d44d57928`, as recorded in
`[[Academy-Infra-Aurora-Single-Migration-Release-Merge-Evidence-2026-11-13]]`. Its first source-exact
Local Mac preflight failed safely without mutation but returned only opaque `PREFLIGHT_QUERY_FAILED`.
Infra PR #3 then merged at `0597da79a3505f267e6cf892df08c568e2df6937`, adding only symbolic
preflight diagnostics (`[[Academy-Infra-Preflight-Symbolic-Diagnostic-Merge-Evidence-2026-11-13]]`).

That one revised source-exact Local Mac packet was executed and stopped at `offline-integrity` before
executor preflight, with no migration applied and raw logs destroyed
(`[[Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]`). It is consumed. The
existing approved read-only profile configuration was neither inspected nor exposed. Neither the original
opaque preflight nor this revised packet may be rerun.

That separately authorised offline-only readiness diagnostic was executed once and stopped safely at
`forward_artifact_verification`, without executor preflight or a migration
(`[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]`). It is consumed.

Platform Lane passed the immutable Git-object attestation: the forward artifact path/SHA-256 matched
and its worktree was not mutated. Infra then found the manifest/verifier/structured-output contract
conforming but focused successful-verifier test coverage insufficient. The one-file test patch then
passed local validation, but requires literal-boundary commit/push/normal-PR presentation
(`[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Implementation-Outcome-2026-11-13]]`). The
current route is `[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Presentation-Authority-2026-11-13]]`.
It cannot unlock the one-migration apply packet; only a future, separately authorised revised executor
preflight PASS could do so.

**INFRA SOURCE AND SYMBOLIC DIAGNOSTICS ARE MERGED — BOTH AUTHORISED PREFLIGHT PACKETS FAILED SAFELY
WITHOUT MUTATION. NO EXECUTOR/DATABASE RETRY OR PRODUCTION EXECUTION IS AUTHORISED.**
