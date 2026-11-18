---
title: "Academy Platform Hotfix — Read-Only Preflight Outcome"
type: controlled-production-read-only-preflight-outcome
status: failed-safe-no-migration-applied-symbolic-diagnostic-required
attempted_date: 2026-11-13
execution_surface: founder-local-mac-terminal
sanitized_status: failed
sanitized_failure_stage: read-only-preflight
sanitized_error_code: PREFLIGHT_QUERY_FAILED
migration_applied: false
raw_logs_destroyed: true
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Hotfix-Read-Only-Preflight-Execution-Authority-2026-11-13]]"
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Merge-Evidence-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, infra, preflight, safe-failure, production-read-only]
---

# Academy Platform Hotfix — Read-Only Preflight Outcome

## Sanitized result

The authorised Local Mac packet completed offline source and artifact gates, then stopped during the
executor's read-only database preflight. The only returned result was:

- `HOTFIX_PREFLIGHT_STATUS=FAILED`
- `FAILURE_STAGE=read-only-preflight`
- `PREFLIGHT_ERROR_CODE=PREFLIGHT_QUERY_FAILED`
- `NO_MIGRATION_APPLIED=YES`
- `RAW_LOGS_DESTROYED=YES`

No forward migration, revocation, DDL, ACL change, ledger write, production data read, raw log, source
output, connection value or credential was returned. The outcome provides no runtime pass and does not
authorise apply.

## Decision

Do not rerun the same opaque preflight or inspect deleted local raw logs. The merged executor currently
collapses a failed preflight database query into `PREFLIGHT_QUERY_FAILED`, which is insufficient to route
the exact corrective work without exposing raw errors.

Vault routes `INFRA-HOTFIX-PREFLIGHT-SYMBOLIC-DIAGNOSTIC-01`: a source-only Infra Lane correction that
must separate connection and each expected preflight check into a safe symbolic failure code/check field,
with no SQL/log/host/credential content. After source review and merge, Vault will issue one revised
read-only preflight packet that returns only the symbolic phase/check outcome. No apply packet is allowed
until it passes.

**READ-ONLY PREFLIGHT FAILED SAFELY — NO MIGRATION APPLIED. DIAGNOSE THROUGH A PINNED, SOURCE-ONLY
SYMBOLIC-STATUS IMPROVEMENT; DO NOT RETRY THE OPAQUE PACKET.**
