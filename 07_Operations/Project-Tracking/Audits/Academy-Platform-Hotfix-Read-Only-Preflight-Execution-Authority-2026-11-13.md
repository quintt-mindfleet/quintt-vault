---
title: "Academy Platform Hotfix — Delegated Read-Only Release Preflight Authority"
type: delegated-production-read-only-preflight-authority
status: authorised-awaiting-founder-local-mac-execution
recorded_date: 2026-11-13
execution_surface: founder-local-mac-terminal
infra_main: 683d193e522858d7ec43dc73b205e28d44d57928
platform_main: 8b71c918e03402e7327b49da00bf24224e1764a9
migration: 20261118170637_admin_entitlements_read_columns
forward_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
rollback_sha256: 5501510c3abfb026c777a93c5dabe61249b38cd7566bd62105a4d779f197452d
connection_method: local-libpq-service-profile-name-only-no-values-disclosed
service_profile: quintt-academy-prod-writer
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Revocation-Artifact-Evidence-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, infra, release, preflight, founder-delegated, read-only]
---

# Academy Platform Hotfix — Delegated Read-Only Release Preflight Authority

## Authorised operation

Under the Founder-delegated delivery authority, Vault authorises one Local Mac **read-only executor
preflight only** using the existing named local libpq service profile
`quintt-academy-prod-writer`. The profile name is operational metadata; no service configuration value,
connection string, hostname, password, token, certificate or raw environment value may be displayed,
recorded or returned.

The packet must first pull the canonical Platform and Infra `main` sources to the immutable commits in
this record, verify clean worktrees, validate the pinned manifest and verify the forward migration
artifact against its SHA-256. It may then invoke only:
`preflight --service-profile <profile>`. It may not invoke `apply` or `revoke`.

## Required fail-closed assertions

The preflight must return sanitized success only when all of these checks pass: intended database
sentinel, PostgreSQL major, active TLS, least-privilege execution role, existing migration ledger,
predecessor head `20261116000000` and target migration absence. The runner must make no DDL/ACL change,
ledger write, revoke or apply operation. Any command failure, dirty/unexpected source state, artifact
mismatch, non-success JSON status, missing check or failed check stops the packet and destroys local raw
output without a retry in the same packet.

## Permitted return

Return only the packet's final sanitized status lines: pass/fail, immutable source SHAs, artifact hash
confirmation, named preflight-check keys/status and raw-log-destruction confirmation. Do not return JSON
bodies, logs, paths, service profile values, hostnames, credentials, raw SQL or business data.

**READ-ONLY PREFLIGHT AUTHORISED — NO APPLY, REVOKE, DDL, ACL CHANGE, LEDGER WRITE OR DEPLOYMENT IS
AUTHORised BY THIS PACKET. A SEPARATE VAULT DECISION FOLLOWS ONLY A SANITIZED PRELIGHT PASS.**
