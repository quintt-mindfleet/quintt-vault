---
title: "Academy Infra Hotfix — Offline Verifier Symbolic Diagnostic Design Outcome"
type: infra-source-diagnostic-design-outcome
status: passed-minimal-source-implementation-authorised
reviewed_date: 2026-11-13
execution_surface: arena-2-infra-lane-source-only
infra_main: 5e49084af5d5583236c8b82f42d72492bcbff143
existing_symbolic_diagnostics: insufficient
minimal_source_change_required: true
proposed_changed_files:
  - deploy/aurora/single_migration_executor.py
  - tests/aurora/test_single_migration_executor.py
  - runbooks/aurora-single-migration-20261118170637.md
proposed_failed_check_enum:
  - platform_root
  - forward_artifact_path
  - checksum_mismatch
  - sql_safety
  - rollback_readiness
  - malformed_output
  - internal
  - "null"
proposed_error_code_enum:
  - VERIFIER_PLATFORM_ROOT_UNAVAILABLE
  - VERIFIER_FORWARD_ARTIFACT_PATH_UNAVAILABLE
  - VERIFIER_CHECKSUM_MISMATCH
  - VERIFIER_SQL_SAFETY_FAILED
  - VERIFIER_ROLLBACK_NOT_READY
  - VERIFIER_MALFORMED_OUTPUT
  - VERIFIER_INTERNAL_FAILED
preflight_error_contract_unchanged: true
production_access: false
worktree_mutated: false
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Design-Authority-2026-11-13]]"
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Implementation-Authority-2026-11-13]]"
  - "[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Merge-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, infra, verifier, diagnostics, source-only, design, pass]
---

# Academy Infra Hotfix — Offline Verifier Symbolic Diagnostic Design Outcome

## Sanitized result

The source-only design review passed at Infra `main`
`5e49084af5d5583236c8b82f42d72492bcbff143`. Existing verifier diagnostics are insufficient to identify
the specific offline verifier failure without raw output. The design requires a minimal three-file
source change: the executor, its focused offline tests and the locked single-migration runbook.

The proposed verifier-only finite symbols are recorded in the front matter. `null` is the no-failure
state; every failed verifier result must carry exactly one non-null failed check and exactly one paired
symbolic error code. The existing executor-preflight failed-check/error-code contract remains unchanged.
No worktree mutation or production access occurred in the design review.

## Decision and next route

Under the delegated bounded-delivery authority, route one Infra-only implementation packet for the exact
three-file design boundary. The implementation must add deterministic, data-free offline coverage for the
verifier mapping, preserve all existing successful verifier fields, retain the preflight contract unchanged
and prevent raw exception/error disclosure. It must then return only local validation evidence; normal PR
presentation, independent review and merge remain separate gates.

**OFFLINE VERIFIER DESIGN PASSED — ONE MINIMAL SOURCE-ONLY IMPLEMENTATION IS AUTHORISED. NO LOCAL MAC
RETRY, EXECUTOR INVOCATION, DATABASE/AWS/SECRET ACCESS, DEPLOYMENT, APPLY/REVOKE OR PRODUCTION MUTATION
IS AUTHORISED.**
