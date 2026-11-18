---
title: "Academy Platform Hotfix — Offline Integrity Diagnostic Authority"
type: delegated-local-offline-diagnostic-authority
status: consumed-failed-safe-infra-pr-presentation-pending
recorded_date: 2026-11-13
attempted_date: 2026-11-13
sanitized_status: failed
sanitized_failed_check: forward_artifact_verification
executor_preflight_invoked: false
execution_surface: founder-local-mac-terminal
infra_main: 0597da79a3505f267e6cf892df08c568e2df6937
platform_main: 8b71c918e03402e7327b49da00bf24224e1764a9
migration: 20261118170637_admin_entitlements_read_columns
forward_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
rollback_sha256: 5501510c3abfb026c777a93c5dabe61249b38cd7566bd62105a4d779f197452d
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Forward-Artifact-Verifier-Static-Review-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Read-Only-Preflight-Execution-Authority-2026-11-13]]"
  - "[[Academy-Infra-Preflight-Symbolic-Diagnostic-Merge-Evidence-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, infra, offline-integrity, diagnostic, founder-delegated]
---

# Academy Platform Hotfix — Offline Integrity Diagnostic Authority

## Trigger and bounded decision

The sole revised executor-preflight packet stopped safely at `offline-integrity` before it invoked the
executor `preflight` command. Its raw output was destroyed and the revised preflight authority is
consumed. Founder-delegated bounded-delivery authority now permits exactly one replacement **offline-only
local readiness diagnostic** to identify the symbolic local prerequisite that stopped the packet.

This is not an executor-preflight retry, a production diagnostic or an apply/revoke route. It cannot
unlock apply or establish a runtime pass.

## Permitted operation

From the five canonical local Academy repositories only, the packet may:

1. verify Python 3.9+ availability;
2. verify the expected `academy-infra` and `academy-platform` repository roots, `main` branches and clean
   worktrees without listing their contents;
3. fetch only the `origin/main` Git ref and compare the local/remote heads with the immutable commits in
   this record, without checkout, pull, reset, merge, rebase, commit, push or source modification; and
4. run only the executor's offline `validate-manifest` and `verify-forward-artifact --platform-root`
   commands, parsing their structured results without printing them.

It may not invoke executor `preflight`, `apply` or `revoke`; use a service profile; call `psql`; access a
database, AWS, secrets, local service-profile configuration or application data; change source, Git
working-tree state, configuration, infrastructure or deployment; or return raw output.

## Sanitized return and fail-closed route

The packet may return only `OFFLINE_INTEGRITY_STATUS=PASS` or `FAILED`, the immutable source commits and
artifact hashes on PASS, or exactly one `OFFLINE_FAILED_CHECK` on failure. The approved failure enum is:
`python_runtime`, `infra_repository`, `platform_repository`, `infra_branch`, `platform_branch`,
`infra_worktree`, `platform_worktree`, `infra_remote_main`, `platform_remote_main`, `infra_head`,
`platform_head`, `manifest_validation`, `forward_artifact_verification` or `internal`.

It must destroy all raw local output on every path and may not be rerun in the same packet. A PASS records
only local/offline readiness; it does not authorise a new executor preflight or apply. Vault must review
its sanitized result and issue any future production authority separately.

## Consumed outcome

The diagnostic was executed once and returned only `FAILED` with
`OFFLINE_FAILED_CHECK=forward_artifact_verification`, `EXECUTOR_PREFLIGHT_INVOKED=NO`,
`NO_MIGRATION_APPLIED=YES` and `RAW_LOGS_DESTROYED=YES`. It is therefore consumed and must not be retried.
The outcome is recorded in
`[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]`.

Platform Lane passed the immutable Git-object attestation: the exact forward artifact path/SHA-256
matched and its worktree was not mutated. Infra then found only insufficient focused offline successful-
verifier coverage. The one-file test patch then passed local validation, but requires exact-boundary
commit/push/normal-PR presentation
(`[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Implementation-Outcome-2026-11-13]]`). The next
route is
`[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Presentation-Authority-2026-11-13]]`. It
cannot unlock a Local Mac retry or apply.

**OFFLINE-ONLY DIAGNOSTIC FAILED SAFELY — NO EXECUTOR PREFLIGHT, DATABASE/AWS/SECRET ACCESS, SOURCE
CHANGE, APPLY/REVOKE OR PRODUCTION MUTATION OCCURRED. DO NOT RETRY.**
