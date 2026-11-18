---
title: "Academy Infra Aurora Single-Migration Release Mechanism — Vault Source Review"
type: infra-source-review
status: merge-authorised-local-preflight-pending
review_date: 2026-11-13
repository: quintt-ai/academy-infra
pull_request: 2
candidate_commit: 8125d7dc1d34ebc970258fdf8de6a4984ac1325e
protected_platform_main: 8b71c918e03402e7327b49da00bf24224e1764a9
forward_migration: 20261118170637_admin_entitlements_read_columns
forward_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
rollback_artifact: supabase/rollbacks/20261118170637_admin_entitlements_read_columns.sql
rollback_sha256: 5501510c3abfb026c777a93c5dabe61249b38cd7566bd62105a4d779f197452d
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Implementation-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Revocation-Artifact-Evidence-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, infra, aurora, migration, source-review, release]
---

# Academy Infra Aurora Single-Migration Release Mechanism — Vault Source Review

## Review decision

Vault reviewed the sanitized Infra Lane result for PR #2 at candidate
`8125d7dc1d34ebc970258fdf8de6a4984ac1325e`. The candidate's reported changed-file boundary is limited
to its migration manifest, single-migration executor, focused runbook and offline tests. It binds the
merged Platform forward and revocation artifacts with the immutable hashes in this record, preserves
migration history during compensating revocation (`ledger_action: none`), and explicitly fails closed on
unbound/mismatched artifacts or failed preflight.

The executor's service-profile mode is source-only, validated, mutually exclusive with named
secret-reference modes, supplied solely through `PGSERVICE` to isolated child PostgreSQL tooling and
redacted from sanitized output. It adds no profile name, host, credential or secret value to source.
The report further confirms TLS validation, target/major/role/ledger/head preflight, bounded advisory
lock/transaction/timeouts, one pinned artifact path and post-transaction metadata-only checks.

Static diff, Python compilation, manifest validation, CLI help validation and all 15 offline unit tests
passed. No database, AWS, production, credential, secret or deployment access occurred.

**Decision: PR #2 is authorised for normal source merge.** The merge is source control only and does not
permit preflight, apply, revoke, database access or deployment in the same step.

## Remaining operational gates

After Infra PR #2 merges, Vault will issue a single Local Mac packet in two fail-closed stages:

1. an offline source-artifact integrity verification followed by a read-only executor preflight using an
   approved least-privilege Aurora migration service profile; and
2. only if the preflight returns a sanitized pass, a separate one-migration apply command using the
   merged canonical Platform and Infra sources.

The first stage must confirm the actual execution role meets the runner's no-superuser, no-BYPASSRLS,
no-createdb, no-createrole, no-replication and non-`rds_superuser` requirements. A failure stops the
release without mutation and routes the exact corrective task; no bypass or substituted writer role is
permitted.

**INFRA PR #2 SOURCE MERGE AUTHORISED — PRODUCTION REMAINS UNCHANGED UNTIL THE REPOSITORY-OWNED
EXECUTOR'S READ-ONLY PREFLIGHT PASSES.**
