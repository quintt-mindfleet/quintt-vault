---
title: "Academy Platform Hotfix — Delegated Read-Only Release Preflight Authority"
type: delegated-production-read-only-preflight-authority
status: amended-preflight-and-offline-diagnostic-consumed-infra-pr-presentation-pending
recorded_date: 2026-11-13
amended_date: 2026-11-13
revised_preflight_attempted_date: 2026-11-13
revised_preflight_sanitized_status: failed
revised_preflight_failure_stage: offline-integrity
revised_executor_preflight_invoked: false
execution_surface: founder-local-mac-terminal
original_infra_main: 683d193e522858d7ec43dc73b205e28d44d57928
revised_infra_main: 0597da79a3505f267e6cf892df08c568e2df6937
platform_main: 8b71c918e03402e7327b49da00bf24224e1764a9
migration: 20261118170637_admin_entitlements_read_columns
forward_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
rollback_sha256: 5501510c3abfb026c777a93c5dabe61249b38cd7566bd62105a4d779f197452d
connection_method: local-libpq-service-profile-name-only-no-values-disclosed
service_profile: academy_prod_catalog_readonly
profile_authorisation: existing-approved-read-only-profile-name-only
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Infra-Preflight-Symbolic-Diagnostic-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Forward-Artifact-Verifier-Static-Review-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Revocation-Artifact-Evidence-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, infra, release, preflight, founder-delegated, read-only]
---

# Academy Platform Hotfix — Delegated Read-Only Release Preflight Authority

## Authorised operation

The original source-exact preflight has already been consumed and failed safely with opaque
`PREFLIGHT_QUERY_FAILED`. It must not be rerun. This amendment authorises exactly one **replacement
read-only executor preflight** using Infra `main` `0597da79a3505f267e6cf892df08c568e2df6937`, which
contains the reviewed symbolic diagnostic correction.

Profile selection is reconciled before execution: the prohibited writer profile is not authorised and
must not be invoked. The replacement packet may use only the existing approved name-only local libpq
service profile `academy_prod_catalog_readonly`; it must not inspect, create, edit, print or otherwise
expose its configuration. Selecting this existing read-only profile is not a Path A rerun, a profile
change within the consumed opaque run, or a production configuration change.

The packet must first pull the canonical Platform and Infra `main` sources to the immutable commits in
this record, verify clean worktrees, validate the pinned manifest and verify the forward migration
artifact against its SHA-256. It may then invoke only:
`preflight --service-profile academy_prod_catalog_readonly`. It may not invoke `apply` or `revoke`.

On failure the revised executor may return only the approved symbolic error code paired with
`PREFLIGHT_FAILED_CHECK`, never a raw underlying error.

## Revised-preflight outcome

The replacement packet has now been consumed. It returned only `FAILED` at `offline-integrity`,
`NO_MIGRATION_APPLIED=YES` and `RAW_LOGS_DESTROYED=YES`, as recorded in
`[[Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]`. By the packet's reviewed
control flow, that stage occurs before executor `preflight`; the executor database preflight was not
invoked. The failure does not identify an underlying prerequisite, and its destroyed raw output may not
be recovered or inferred.

This authority therefore permits no retry, apply or revocation. The separately recorded offline-only
readiness diagnostic was executed once and stopped safely at `forward_artifact_verification`, without
executor preflight or a migration
(`[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]`). It is consumed.

Platform Lane passed the immutable Git-object attestation: the exact forward artifact path and SHA-256
match and no worktree mutation occurred. Infra then found only insufficient focused offline successful-
verifier coverage. The one-file test patch then passed local validation, but requires exact-boundary
commit/push/normal-PR presentation
(`[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Implementation-Outcome-2026-11-13]]`). The
current gate is
`[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Presentation-Authority-2026-11-13]]`. It
cannot invoke executor `preflight`, connect to the database, or unlock apply.

## Required fail-closed assertions

The preflight must return sanitized success only when all of these checks pass: intended database
sentinel, PostgreSQL major, active TLS, least-privilege execution role, existing migration ledger,
predecessor head `20261116000000` and target migration absence. On a database-side preflight failure,
`PREFLIGHT_FAILED_CHECK` is limited to `connection`, `target_sentinel`, `pg_major`, `tls_active`,
`least_privilege_role`, `existing_ledger`, `predecessor_head`, `target_absence`, `internal` or `null`.
Its paired code is limited respectively to `PREFLIGHT_CONNECTION_FAILED`,
`PREFLIGHT_TARGET_SENTINEL_FAILED`, `PREFLIGHT_PG_MAJOR_FAILED`, `PREFLIGHT_TLS_ACTIVE_FAILED`,
`PREFLIGHT_LEAST_PRIVILEGE_ROLE_FAILED`, `PREFLIGHT_EXISTING_LEDGER_FAILED`,
`PREFLIGHT_PREDECESSOR_HEAD_FAILED`, `PREFLIGHT_TARGET_ABSENCE_FAILED` or
`PREFLIGHT_INTERNAL_FAILED`. The runner must make no DDL/ACL change,
ledger write, revoke or apply operation. Any command failure, dirty/unexpected source state, artifact
mismatch, non-success JSON status, missing check or failed check stops the packet and destroys local raw
output without a retry in the same packet.

## Permitted return

Return only the packet's final sanitized status lines: pass/fail, immutable source SHAs, artifact hash
confirmation, named preflight-check keys/status, `PREFLIGHT_FAILED_CHECK` on a failure and raw-log-
destruction confirmation. Do not return JSON bodies, logs, paths, service profile values, hostnames,
credentials, raw SQL or business data.

**READ-ONLY PREFLIGHT AUTHORISED — NO APPLY, REVOKE, DDL, ACL CHANGE, LEDGER WRITE OR DEPLOYMENT IS
AUTHORISED BY THIS PACKET. A SEPARATE VAULT DECISION FOLLOWS ONLY A SANITIZED PRELIGHT PASS.**
