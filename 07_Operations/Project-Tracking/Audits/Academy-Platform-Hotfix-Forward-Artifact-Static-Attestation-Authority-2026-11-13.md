---
title: "Academy Platform Hotfix — Forward Artifact Static Attestation Authority"
type: delegated-platform-source-static-attestation-authority
status: completed-pass-infra-verifier-static-review-pending
recorded_date: 2026-11-13
attested_date: 2026-11-13
packet_id: PLATFORM-HOTFIX-FORWARD-ARTIFACT-STATIC-ATTESTATION-01
sanitized_status: pass
forward_artifact_checksum_match: true
worktree_mutated: false
owner_lane: arena-2-platform-lane
repository: academy-platform
immutable_platform_main: 8b71c918e03402e7327b49da00bf24224e1764a9
forward_artifact: supabase/migrations/20261118170637_admin_entitlements_read_columns.sql
expected_forward_sha256: 775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Forward-Artifact-Verifier-Static-Review-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Source-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Read-Only-Preflight-Execution-Authority-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, platform, artifact, sha256, source-only, static-attestation]
---

# Academy Platform Hotfix — Forward Artifact Static Attestation Authority

## Routing header

```text
PACKET ID: PLATFORM-HOTFIX-FORWARD-ARTIFACT-STATIC-ATTESTATION-01
PACKET NAME: Immutable Forward Artifact Static Attestation
RELAY TO ARENA 2 LANE: Platform Lane
LOCAL EXECUTION REQUIRED: No
LOCAL EXECUTION SURFACE: None
RETURN OUTPUT TO: Vault
```

## Trigger and scope

The consumed offline-only Local Mac diagnostic returned only
`OFFLINE_FAILED_CHECK=forward_artifact_verification`. It reached neither executor preflight nor a
production connection. The symbolic result cannot distinguish the immutable Platform artifact from the
Infra verifier/manifest/output contract, so this authority orders the narrow first discriminator:
Platform-only static attestation of the already merged Git object.

The Platform Lane may inspect only `academy-platform` at immutable commit
`8b71c918e03402e7327b49da00bf24224e1764a9` and the one named forward artifact. It must not modify the
repository or use any other Academy repository.

## Required static checks

Using Git-object reads only (not the working-tree file), the lane must:

1. verify that the immutable commit exists and resolves exactly to the commit in this record;
2. verify that `supabase/migrations/20261118170637_admin_entitlements_read_columns.sql` exists in that
   Git object;
3. compute the SHA-256 of that object content without printing the SQL; and
4. compare it with `775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5`.

The lane may use local Git plumbing and standard checksum tooling only. It must not check out, reset,
merge, rebase, pull, fetch, commit, push, edit, test against a database, inspect secrets/configuration,
access AWS/production/deployment, read application data or expose source content/raw command output.

## Sanitized return and disposition

Return only these fields:

```text
PLATFORM_STATIC_ATTESTATION_STATUS=PASS|FAILED
PLATFORM_MAIN_SHA=8b71c918e03402e7327b49da00bf24224e1764a9
FORWARD_ARTIFACT_PATH=supabase/migrations/20261118170637_admin_entitlements_read_columns.sql
EXPECTED_FORWARD_ARTIFACT_SHA256=775e05fb089711ddd4f4e9b7a652cdeb3562172d16f1db317c04c20f5bd9ddb5
ACTUAL_FORWARD_ARTIFACT_SHA256=<sha256-or-null>
FORWARD_ARTIFACT_CHECKSUM_MATCH=YES|NO
WORKTREE_MUTATED=NO
```

On a PASS, Vault routes a separate Infra-only source review of the pinned manifest/verifier contract. On
a FAILED checksum comparison or missing object, stop: the forward artifact is immutable and no edit,
replacement, Local Mac retry, apply/revoke or manual SQL action is authorised.

## Completed result

Platform Lane returned PASS: the actual forward artifact SHA-256 equals the immutable expected digest and
its worktree was not mutated. The attestation outcome is recorded in
`[[Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Outcome-2026-11-13]]`.

The active next gate is
`[[Academy-Infra-Forward-Artifact-Verifier-Static-Review-Authority-2026-11-13]]`. It is source-only and
cannot authorise a Local Mac retry, apply or revocation.

**PLATFORM-ONLY STATIC ATTESTATION PASSED — NO SOURCE CHANGE, DATABASE/AWS/SECRET ACCESS, DEPLOYMENT,
LOCAL MAC OPERATION OR PRODUCTION MUTATION OCCURRED. ROUTE ONLY THE INFRA SOURCE-ONLY REVIEW.**
