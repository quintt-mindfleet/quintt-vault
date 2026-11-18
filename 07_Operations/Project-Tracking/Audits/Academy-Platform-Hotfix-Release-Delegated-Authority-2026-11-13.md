---
title: "Academy Platform Hotfix Release — Founder-Delegated Delivery Authority"
type: founder-delegated-delivery-authority
status: infra-merged-local-preflight-command-extraction-pending
recorded_date: 2026-11-13
owner: Vault coordination
execution_surface: arena-2-platform-lane-then-founder-local-mac
scope: [academy-platform, admin-entitlements, controlled-release]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Release-Validation-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Source-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Platform-Hotfix-Revocation-Artifact-Evidence-2026-11-13]]"
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Implementation-Authority-2026-11-13]]"
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Review-2026-11-13]]"
  - "[[Academy-Infra-Aurora-Single-Migration-Release-Merge-Evidence-2026-11-13]]"
  - "[[Academy-Path-A-Schema-Only-Capture-Execution-Approval-2026-11-13]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, founder-delegated, platform, hotfix, release, entitlements]
---

# Academy Platform Hotfix Release — Founder-Delegated Delivery Authority

## Founder direction recorded

The Founder delegated delivery planning and bounded release decisions to Vault coordination, with the
Founder performing only direct copy/paste execution at the Local Mac when a Local Mac operation is ready.
Vault must not repeatedly seek business approval for ordinary lane routing, static validation, PR review,
merge recommendation, release preparation or post-release verification within the locked scope. It must
stop only on an objective safety or correctness failure and route the corrective work to its owning lane.

This authority does not permit credential disclosure, manual production SQL grants, broad entitlement
access, bypass-RLS paths, data exports, deployment of unrelated changes, or an unsupported claim that
runtime behavior has been proven. Normal source control, least privilege, backup/rollback, controlled
release and tenant-boundary checks remain mandatory.

## Immediate delivery decision

The failed Path A schema-only capture is closed for the current incident. It is not a prerequisite for
shipping the narrow Admin entitlement hotfix. Its safe failure produced no baseline evidence and must not
be retried or used as a production diagnostic.

## Source validation outcome and ordered delivery route

`[[Academy-Platform-Hotfix-Release-Validation-2026-11-13]]` records a passed source gate. Platform
Lane then merged PR #30, followed by PR #31 containing the paired narrow revocation artifact. Resulting
Platform `main` is `8b71c918e03402e7327b49da00bf24224e1764a9`, as recorded in
`[[Academy-Platform-Hotfix-Source-Merge-Evidence-2026-11-13]]` and
`[[Academy-Platform-Hotfix-Revocation-Artifact-Evidence-2026-11-13]]`. The two merged deltas remain the
locked forward migration and its exact checksum-pinned privilege-only inverse; static validation passed
and no prohibited access or source expansion was found.

The Platform hotfix now moves through this controlled route:

1. **Source merge complete:** the exact one-file migration is now in Platform `main`. This advances
   source only; it has not applied a production migration and must not be substituted by manual SQL.
2. **Bounded Infra implementation complete:** `INFRA-HOTFIX-AURORA-RELEASE-RUNBOOK-01` confirmed no
   existing canonical Aurora path. Infra Lane created and finalised PR #2 with the repository-owned
   source-only executor/runbook, manifest binding, named local libpq service-profile mode and 15 passing
   offline tests. The Vault review in
   `[[Academy-Infra-Aurora-Single-Migration-Release-Review-2026-11-13]]` authorises its normal merge.
3. **Platform companion revocation complete:** Platform Lane merged the checksum-pinned narrow
   compensating-revocation artifact in PR #31. It reverses only the candidate's column-privilege delta
   and introduced no other source change.
4. **Infra merge complete:** Infra Lane merged reviewed PR #2 at `683d193e`. It did not connect to or
   deploy to Aurora; the merge is source control only.
5. **Local Mac controlled preflight:** Vault extracts the exact merged runbook/executor interface, then
   supplies the Founder one executable Local Mac packet to pull canonical sources, verify offline
   artifacts and perform the read-only executor preflight. The packet must not print credentials,
   connection values, raw logs or application data. Only a sanitized preflight pass unlocks the separate
   one-migration apply packet.
6. **Post-release proof:** run read-only ACL/RLS metadata confirmation plus a minimal, tenant-safe Admin
   regression through the normal application surface. Confirm the two unchanged Admin projections work
   for an eligible Admin, non-Admin/tenant boundaries remain protected, no table-wide or `id` access was
   granted, and no unrelated API behavior changed. A failed check triggers the prevalidated rollback or
   corrective Platform/Infra packet.

## Workstream separation

Learner Analytics remains an independent API/Frontend evidence task. A fresh privacy-safe browser
manifest must identify the six actual requests before any learner source change. It does not delay the
narrow Platform entitlement hotfix.

A future disposable-baseline programme may resume only when it has an approved non-production design and
actual isolated provenance. It is not a release prerequisite for this controlled live hotfix.

## Definition of complete for this incident

This incident is complete only when the exact migration is merged and applied through the normal release
path, the limited post-release Admin regression succeeds, the tenant/non-Admin boundary remains intact,
and Vault records the sanitized release and verification evidence. Source merge alone is not completion;
Path A capture alone was never completion.

**FOUNDER-DELEGATED DELIVERY AUTHORITY ACTIVE — PLATFORM FORWARD/REVOCATION ARTIFACTS AND INFRA PR #2
ARE MERGED. THE ONLY PRODUCTION OPERATIONS GATE IS THE SOURCE-EXACT READ-ONLY LOCAL MAC EXECUTOR
PREFLIGHT. VAULT OWNS ROUTING, GATES AND NEXT ACTIONS WITHIN THIS LOCKED HOTFIX SCOPE; THE FOUNDER
RECEIVES ONLY READY-TO-RUN COPY/PASTE PACKETS.**
