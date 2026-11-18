---
title: "Academy Infra Hotfix — Offline Verifier Symbolic Diagnostic Implementation Authority"
type: delegated-infra-source-diagnostic-implementation-authority
status: completed-pr-presented-review-pending
recorded_date: 2026-11-13
implemented_date: 2026-11-13
packet_id: INFRA-HOTFIX-OFFLINE-VERIFIER-SYMBOLIC-DIAGNOSTIC-IMPLEMENTATION-01
sanitized_status: pass
verifier_failed_check_enum_coverage: pass
verifier_error_code_enum_coverage: pass
success_verifier_contract_regression: pass
preflight_error_contract_unchanged: true
raw_error_leakage_guard: pass
focused_offline_tests: pass
diff_check: pass
worktree_source_change: true
production_access: false
owner_lane: arena-2-infra-lane
repository: academy-infra
base_infra_main: 5e49084af5d5583236c8b82f42d72492bcbff143
permitted_changed_files:
  - deploy/aurora/single_migration_executor.py
  - tests/aurora/test_single_migration_executor.py
  - runbooks/aurora-single-migration-20261118170637.md
required_failed_check_enum:
  - platform_root
  - forward_artifact_path
  - checksum_mismatch
  - sql_safety
  - rollback_readiness
  - malformed_output
  - internal
  - "null"
required_error_code_enum:
  - VERIFIER_PLATFORM_ROOT_UNAVAILABLE
  - VERIFIER_FORWARD_ARTIFACT_PATH_UNAVAILABLE
  - VERIFIER_CHECKSUM_MISMATCH
  - VERIFIER_SQL_SAFETY_FAILED
  - VERIFIER_ROLLBACK_NOT_READY
  - VERIFIER_MALFORMED_OUTPUT
  - VERIFIER_INTERNAL_FAILED
preflight_error_contract_must_remain_unchanged: true
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Design-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Design-Authority-2026-11-13]]"
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Implementation-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Presentation-Authority-2026-11-13]]"
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Presentation-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Review-Authority-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]"
  - "[[Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Merge-Outcome-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, infra, verifier, diagnostics, source-only, implementation-authority]
---

# Academy Infra Hotfix — Offline Verifier Symbolic Diagnostic Implementation Authority

## Routing header

```text
PACKET ID: INFRA-HOTFIX-OFFLINE-VERIFIER-SYMBOLIC-DIAGNOSTIC-IMPLEMENTATION-01
PACKET NAME: Offline Forward-Artifact Verifier Symbolic Diagnostic Implementation
RELAY TO ARENA 2 LANE: Infra Lane
LOCAL EXECUTION REQUIRED: No
LOCAL EXECUTION SURFACE: None
RETURN OUTPUT TO: Vault
```

## Exact source boundary

Work only from Infra `main` `5e49084af5d5583236c8b82f42d72492bcbff143`. The only permitted changed
files are:

1. `deploy/aurora/single_migration_executor.py`;
2. `tests/aurora/test_single_migration_executor.py`; and
3. `runbooks/aurora-single-migration-20261118170637.md`.

Do not change the manifest, migration, rollback artifact, wrapper packet, workflow, configuration,
service-profile handling or any other file. Do not amend prior commits.

## Required implementation contract

Modify only the `verify-forward-artifact` failure-result path so every verifier failure returns a stable,
structured, non-secret symbolic pair. Preserve the existing successful verifier result and all of its
fields/values, including `status=SUCCESS`, `checksum_match=true`, `preflight_status=NOT_RUN` and
`rollback_manifest_ready=true`.

Use exactly these non-null failure mappings:

| Failed check | Required error code |
|---|---|
| `platform_root` | `VERIFIER_PLATFORM_ROOT_UNAVAILABLE` |
| `forward_artifact_path` | `VERIFIER_FORWARD_ARTIFACT_PATH_UNAVAILABLE` |
| `checksum_mismatch` | `VERIFIER_CHECKSUM_MISMATCH` |
| `sql_safety` | `VERIFIER_SQL_SAFETY_FAILED` |
| `rollback_readiness` | `VERIFIER_ROLLBACK_NOT_READY` |
| `malformed_output` | `VERIFIER_MALFORMED_OUTPUT` |
| `internal` | `VERIFIER_INTERNAL_FAILED` |

`failed_check=null` is permitted only for a non-failed verifier result; it has no paired error code. Do
not use a generic/unspecified error code. Do not add any other failure symbol.

The existing preflight `preflight_failed_check` and paired preflight error-code contract must remain
byte-for-byte semantically unchanged: its permitted checks stay `connection`, `target_sentinel`,
`pg_major`, `tls_active`, `least_privilege_role`, `existing_ledger`, `predecessor_head`, `target_absence`,
`internal` or `null`, with their approved symbolic codes. Do not refactor, rename, broaden or merge the
preflight and verifier namespaces.

## Required test and runbook coverage

Add deterministic, data-free focused offline tests covering each non-null verifier mapping and the
successful no-failure result. Tests must assert that no raw exception text, SQL fragment, filesystem root,
absolute path, service profile, host, credential, username, stack trace, learner data or business data is
returned in the structured result.

Use only test-local temporary fixtures; do not inspect the actual Platform repository or its files. The
runbook change may document only the finite verifier mappings, their safe interpretation and the fact that
they do not authorise a Local Mac retry, executor preflight, apply or revoke. It must not add a command
packet or operational procedure.

## Prohibitions and validation

Do not install dependencies; run broad/global test suites; invoke `preflight`, `apply`, `revoke`, `psql`
or network/deployment tooling; access Platform, Local Mac, database, AWS, credentials, secrets,
configuration or production; or create/open a PR in this packet.

Run only the focused offline test module or narrow selection, plus `git diff --check`. Return only:

```text
INFRA_OFFLINE_VERIFIER_DIAGNOSTIC_IMPLEMENTATION_STATUS=PASS|FAILED
BASE_INFRA_MAIN_SHA=5e49084af5d5583236c8b82f42d72492bcbff143
CHANGED_FILES=deploy/aurora/single_migration_executor.py,tests/aurora/test_single_migration_executor.py,runbooks/aurora-single-migration-20261118170637.md
VERIFIER_FAILED_CHECK_ENUM_COVERAGE=PASS|FAILED
VERIFIER_ERROR_CODE_ENUM_COVERAGE=PASS|FAILED
SUCCESS_VERIFIER_CONTRACT_REGRESSION=PASS|FAILED
PREFLIGHT_ERROR_CONTRACT_UNCHANGED=YES|NO
RAW_ERROR_LEAKAGE_GUARD=PASS|FAILED
FOCUSED_OFFLINE_TESTS=PASS|FAILED
DIFF_CHECK=PASS|FAILED
WORKTREE_SOURCE_CHANGE=YES
PRODUCTION_ACCESS=NO
```

A passing local source result must undergo a separately authorised literal-boundary PR presentation,
independent PR review and normal merge. It does not authorise a Local Mac retry, executor preflight,
apply or revoke.

## Completed local validation

The reported three-file local implementation passed every required enum, regression, raw-error-guard,
focused-test and diff check. The result is recorded in
`[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Implementation-Outcome-2026-11-13]]`.

PR #5 has now presented the local patch. The active next gate is independent review under
`[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Review-Authority-2026-11-13]]`. It must verify
the literal Git boundary and contract protection before any normal merge decision; it cannot authorise
Local Mac activity, executor invocation, apply or revocation.

**THREE-FILE INFRA SOURCE-ONLY PATCH LOCAL VALIDATION AND PR PRESENTATION PASSED — NO MERGE, LOCAL MAC
OPERATION, DATABASE/AWS/SECRET ACCESS, DEPLOYMENT, EXECUTOR INVOCATION, APPLY/REVOKE OR PRODUCTION
MUTATION OCCURRED.**
