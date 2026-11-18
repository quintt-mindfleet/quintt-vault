---
title: "Academy Platform Hotfix — Scoped Revocation Artifact Evidence"
type: platform-rollback-artifact-evidence
status: merged-awaiting-infra-manifest-binding
merged_date: 2026-11-13
repository: quintt-ai/academy-platform
pull_request: 31
merge_commit: 8b71c918e03402e7327b49da00bf24224e1764a9
main_sha_after_merge: 8b71c918e03402e7327b49da00bf24224e1764a9
rollback_artifact: supabase/rollbacks/20261118170637_admin_entitlements_read_columns.sql
rollback_sha256: 5501510c3abfb026c777a93c5dabe61249b38cd7566bd62105a4d779f197452d
protected_forward_migration: 20261118170637_admin_entitlements_read_columns
protected_forward_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Hotfix-Source-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Implementation-Authority-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, hotfix, rollback, revocation, entitlements]
---

# Academy Platform Hotfix — Scoped Revocation Artifact Evidence

## Merged rollback artifact

Platform Lane created and merged PR #31. Merge commit and resulting Platform `origin/main` are both
`8b71c918e03402e7327b49da00bf24224e1764a9`. The only changed file is the tracked rollback artifact
recorded in this document front matter. Its immutable SHA-256 is
`5501510c3abfb026c777a93c5dabe61249b38cd7566bd62105a4d779f197452d`.

Static diff validation, Platform conformance validation, exact inverse/hash validation and GitHub
build-and-test all passed. The artifact contains one narrow `REVOKE SELECT … RESTRICT` operation that
reverses only the forward candidate's exact 15 `public.entitlements` column privileges for
`authenticated`. It introduces no table-wide access, data operation, RLS/policy/helper/API/role change,
or production action.

## Remaining integration gate

No rollback SQL has run. Infra PR #2 remains source-only and intentionally fails closed until its pinned
manifest binds this artifact path and SHA-256, declares a ledger-preserving compensating action, and
supports a named local libpq service reference without exposing connection values. Vault will review the
updated Infra result before merging it or issuing any Local Mac command.

**SCOPED PLATFORM REVOCATION ARTIFACT MERGED — ONLY INFRA MANIFEST/EXECUTION-CONTRACT FINALISATION
REMAINS BEFORE SOURCE REVIEW OF THE AURORA RELEASE MECHANISM.**
