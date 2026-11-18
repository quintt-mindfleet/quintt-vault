---
title: "Academy Infra Preflight Symbolic Diagnostic — Source Merge Evidence"
type: infra-source-merge-evidence
status: merged-infra-test-patch-local-pass-pr-presentation-pending
merged_date: 2026-11-13
repository: quintt-ai/academy-infra
pull_request: 3
merge_commit: 0597da79a3505f267e6cf892df08c568e2df6937
main_sha_after_merge: 0597da79a3505f267e6cf892df08c568e2df6937
reviewed_candidate_commit: a717aa8f0fcbd312887a784216fda8d910fb19c5
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Hotfix-Read-Only-Preflight-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Read-Only-Preflight-Execution-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Forward-Artifact-Verifier-Static-Review-Authority-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, infra, preflight, diagnostics, source-merge, release]
---

# Academy Infra Preflight Symbolic Diagnostic — Source Merge Evidence

## Merged source result

Infra Lane merged PR #3. Merge commit and resulting `origin/main` are both
`0597da79a3505f267e6cf892df08c568e2df6937`. The merged changed-file boundary is exactly:

- `deploy/aurora/single_migration_executor.py`;
- `runbooks/aurora-single-migration-20261118170637.md`; and
- `tests/aurora/test_single_migration_executor.py`.

The merged executor permits only `connection`, `target_sentinel`, `pg_major`, `tls_active`,
`least_privilege_role`, `existing_ledger`, `predecessor_head`, `target_absence`, `internal` or `null` as
`preflight_failed_check`. Its paired symbolic codes are `PREFLIGHT_CONNECTION_FAILED`,
`PREFLIGHT_TARGET_SENTINEL_FAILED`, `PREFLIGHT_PG_MAJOR_FAILED`, `PREFLIGHT_TLS_ACTIVE_FAILED`,
`PREFLIGHT_LEAST_PRIVILEGE_ROLE_FAILED`, `PREFLIGHT_EXISTING_LEDGER_FAILED`,
`PREFLIGHT_PREDECESSOR_HEAD_FAILED`, `PREFLIGHT_TARGET_ABSENCE_FAILED` and
`PREFLIGHT_INTERNAL_FAILED`. It emits no raw PostgreSQL message, SQL fragment,
connection/profile/host value, credential, user name or stack trace.

Reported merge validation passed: PR/head/boundary/contract/mergeability review, `git diff --check`,
Python compilation, manifest JSON validation, `validate-manifest`, CLI/preflight help and all 17 offline
Aurora executor tests. No production, AWS, database, credential, secret or deployment access occurred.

## Outcome and next gate

The one revised read-only Local Mac packet was executed and stopped safely at `offline-integrity` before
it invoked executor preflight. It returned no underlying diagnostic, applied no migration and destroyed
its raw output (`[[Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]`). The
symbolic executor contract was consequently not reached and has no new runtime result.

Neither preflight packet may be retried. The one separately authorised offline-only local readiness
diagnostic was also consumed at `forward_artifact_verification`, without executor preflight or a migration
(`[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]`).

Platform Lane passed the immutable Git-object attestation: the forward artifact path/SHA-256 matched
and its worktree was not mutated. Infra then found the manifest/verifier/structured-output contract
conforming but focused successful-verifier test coverage insufficient. The one-file test patch then
passed local validation, but requires literal-boundary commit/push/normal-PR presentation
(`[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Implementation-Outcome-2026-11-13]]`). The next
route is `[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Presentation-Authority-2026-11-13]]`.
It cannot unlock apply.

**SYMBOLIC DIAGNOSTIC SOURCE REMAINS MERGED — BOTH AUTHORISED PREFLIGHT PACKETS FAILED SAFELY WITHOUT
MUTATION; NO RETRY, APPLY/REVOKE OR PRODUCTION MUTATION IS AUTHORISED.**
