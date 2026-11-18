---
title: "Academy Infra Hotfix — Fresh Non-Retry Local Diagnostic Design Authority"
type: founder-approved-infra-source-diagnostic-design-authority
status: authorised-awaiting-infra-lane-source-only-design
approved_date: 2026-11-13
packet_id: INFRA-HOTFIX-FRESH-NONRETRY-LOCAL-DIAGNOSTIC-DESIGN-01
owner_lane: arena-2-infra-lane
repository: academy-infra
infra_main: a6f41422d21694bac7f591bb2be3992d6196d108
platform_main: 8b71c918e03402e7327b49da00bf24224e1764a9
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Merge-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Read-Only-Preflight-Outcome-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, infra, verifier, diagnostics, non-retry, source-only, design]
---

# Academy Infra Hotfix — Fresh Non-Retry Local Diagnostic Design Authority

## Founder decision and boundary

Founder approved **design only** for a future fresh, bounded Local Mac diagnostic route. This decision
authorises no Local Mac execution, executor invocation, database/AWS/secret access, deployment, apply or
revocation.

The source-only design must treat the original preflight, revised preflight and offline-only diagnostic
as permanently consumed. It must not rename, replay, extend or infer their raw output. A future design may
be considered only if it is demonstrably distinct because it uses the post-merge symbolic verifier at
Infra `main` `a6f41422d21694bac7f591bb2be3992d6196d108`; this authority does not approve that future operation.

## Allowed source-only design review

Inspect only the assigned Infra repository at the immutable Infra `main` and the documented immutable
Platform main identity in this record. Do not edit files; create a branch/PR; run tests; invoke executor
commands; access Platform checkout, Local Mac, database, AWS, network services, credentials, secrets,
configuration or production; or expose raw source/error output.

Determine whether the merged `verify-forward-artifact` structured failure contract is sufficient to
design one new fail-closed Local Mac readiness packet that:

1. is explicitly distinct from all consumed packets;
2. can return only finite symbolic verifier failure pairs already merged in source;
3. cannot invoke executor `preflight`, `apply` or `revoke`;
4. cannot use `psql`, a service profile, database/AWS access, configuration inspection or secrets;
5. destroys raw local output on every path; and
6. stops before any local/production mutation.

If source behavior is insufficient, identify only the minimum source-owned issue and stop; do not modify
source or invent a local workaround.

## Sanitized return

Return only:

```text
INFRA_FRESH_NONRETRY_DIAGNOSTIC_DESIGN_STATUS=PASS|FAILED
INFRA_MAIN_SHA=a6f41422d21694bac7f591bb2be3992d6196d108
PLATFORM_MAIN_SHA=8b71c918e03402e7327b49da00bf24224e1764a9
MERGED_VERIFIER_SYMBOLS_USABLE=YES|NO
FRESH_SCOPE_DISTINCT_FROM_CONSUMED_PACKETS=YES|NO
NEW_SOURCE_CHANGE_REQUIRED=YES|NO
PROPOSED_LOCAL_SURFACE=<symbolic-summary-or-none>
PROPOSED_SANITIZED_FAILURE_ENUM=<comma-separated-symbols-or-none>
CONSUMED_PACKETS_REOPENED=NO
LOCAL_MAC_OPERATION=NO
PRODUCTION_ACCESS=NO
WORKTREE_MUTATED=NO
```

A PASS means only that Vault may review a proposed new non-retry packet. A separate explicit execution
decision is required before any Local Mac action.

**ONE INFRA-ONLY DESIGN REVIEW IS AUTHORISED — NO LOCAL MAC OPERATION, EXECUTOR INVOCATION, DATABASE/AWS/
NETWORK/SECRET ACCESS, DEPLOYMENT, APPLY/REVOKE OR PRODUCTION MUTATION IS AUTHORISED.**
