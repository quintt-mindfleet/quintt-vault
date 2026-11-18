---
title: "Academy Infra Hotfix — Offline Verifier Symbolic Diagnostic Design Authority"
type: delegated-infra-source-diagnostic-design-authority
status: completed-pass-minimal-source-implementation-authorised
recorded_date: 2026-11-13
reviewed_date: 2026-11-13
packet_id: INFRA-HOTFIX-OFFLINE-VERIFIER-SYMBOLIC-DIAGNOSTIC-DESIGN-01
sanitized_status: pass
existing_symbolic_diagnostics: insufficient
minimal_source_change_required: true
preflight_error_contract_unchanged: true
production_access: false
worktree_mutated: false
owner_lane: arena-2-infra-lane
repository: academy-infra
infra_main: 5e49084af5d5583236c8b82f42d72492bcbff143
platform_main: 8b71c918e03402e7327b49da00bf24224e1764a9
prior_sanitized_failed_check: forward_artifact_verification
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Merge-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Forward-Artifact-Verifier-Static-Review-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Design-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Implementation-Authority-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, infra, verifier, diagnostics, source-only, design]
---

# Academy Infra Hotfix — Offline Verifier Symbolic Diagnostic Design Authority

## Routing header

```text
PACKET ID: INFRA-HOTFIX-OFFLINE-VERIFIER-SYMBOLIC-DIAGNOSTIC-DESIGN-01
PACKET NAME: Offline Forward-Artifact Verifier Symbolic Diagnostic Design
RELAY TO ARENA 2 LANE: Infra Lane
LOCAL EXECUTION REQUIRED: No
LOCAL EXECUTION SURFACE: None
RETURN OUTPUT TO: Vault
```

## Trigger and scope

The Local Mac offline-only diagnostic stopped at the coarse sanitized check
`forward_artifact_verification`. Platform attestation proved the immutable forward artifact path and hash
correct; Infra source review proved manifest binding, verifier dispatch and success output contract
correct; and PR #4 added the missing success-path test. No source behavior change has yet made the failed
offline verifier path safely distinguishable.

Inspect only Infra `main` `5e49084af5d5583236c8b82f42d72492bcbff143`. This is design/review only: do
not edit files, open a PR, modify tests, invoke executor commands, create fixtures, access Platform/Local
Mac/database/AWS/secrets/configuration/production, or expose source/raw errors.

## Required design result

Determine, from source and existing tests only:

1. whether the existing `verify-forward-artifact` structured result has enough sanitized fields to
   distinguish an absent/unreadable platform root, absent path, checksum mismatch, rollback-readiness
   failure, malformed output or internal failure without raw logs; and
2. if it does not, the minimal source-owned design boundary needed to add a dedicated safe symbolic
   verifier result while preserving the existing preflight error/check contract unchanged.

Do not invent the final enum silently. Return a proposed finite enum/codes only if source design requires
it, with no raw exception/SQL/path/profile/host/credential data. The design must preserve the immutable
forward/rollback artifacts and avoid generic SQL interfaces.

## Sanitized return

Return only:

```text
INFRA_OFFLINE_VERIFIER_DIAGNOSTIC_DESIGN_STATUS=PASS|FAILED
INFRA_MAIN_SHA=5e49084af5d5583236c8b82f42d72492bcbff143
EXISTING_SYMBOLIC_DIAGNOSTICS=SUFFICIENT|INSUFFICIENT
MINIMAL_SOURCE_CHANGE_REQUIRED=YES|NO
PROPOSED_CHANGED_FILES=<comma-separated-known-paths-or-none>
PROPOSED_FAILED_CHECK_ENUM=<comma-separated-symbols-or-none>
PROPOSED_ERROR_CODE_ENUM=<comma-separated-symbols-or-none>
PREFLIGHT_ERROR_CONTRACT_UNCHANGED=YES|NO
PRODUCTION_ACCESS=NO
WORKTREE_MUTATED=NO
```

A PASS design result does not authorise a Local Mac retry. Vault reviews the exact proposal and may
separately authorise only the minimum source implementation.

## Completed design review

The review passed with existing symbolic diagnostics `INSUFFICIENT`, a three-file minimal source boundary
and an unchanged preflight error contract. The exact finite verifier mapping is recorded in
`[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Design-Outcome-2026-11-13]]`.

The active next gate is the one source-only implementation packet in
`[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Implementation-Authority-2026-11-13]]`. It does not
authorise a Local Mac retry, executor invocation, deployment, apply or revocation.

**INFRA-ONLY DIAGNOSTIC DESIGN REVIEW PASSED — NO SOURCE CHANGE, LOCAL MAC OPERATION, DATABASE/AWS/SECRET
ACCESS, DEPLOYMENT, EXECUTOR INVOCATION, APPLY/REVOKE OR PRODUCTION MUTATION OCCURRED.**
