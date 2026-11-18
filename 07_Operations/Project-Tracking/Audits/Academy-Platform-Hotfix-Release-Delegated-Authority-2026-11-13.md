---
title: "Academy Platform Hotfix Release — Founder-Delegated Delivery Authority"
type: founder-delegated-delivery-authority
status: active-platform-release-revalidation
recorded_date: 2026-11-13
owner: Vault coordination
execution_surface: arena-2-platform-lane-then-founder-local-mac
scope: [academy-platform, admin-entitlements, controlled-release]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]"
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

The Platform hotfix moves through the normal controlled source-and-release route, in this order:

1. **Platform Lane revalidation:** inspect the current Platform repository and establish the exact
   release candidate relative to current `main`. The lane must confirm that the release diff contains
   only forward migration `20261118170637_admin_entitlements_read_columns`, granting `authenticated`
   column-specific `SELECT` on exactly these 15 `public.entitlements` columns: `tenant_id`, `status`,
   `user_id`, `source`, `reason`, `transaction_reference`, `verified_at`, `updated_at`, `created_at`,
   `suspended_by`, `suspended_at`, `suspension_reason`, `revoked_by`, `revoked_at`, and
   `revocation_reason`.
2. **Source release gate:** the Platform Lane reports current-main SHA, candidate SHA, merge-base,
   changed-file list, migration-file SHA-256, syntax/static validation, precise rollback/revocation
   procedure and the normal repository deployment command. Any extra file, table-wide/unlisted-column
   access, role/policy/RLS/helper/API change, grant option, write capability or experimental migration
   dependency is an objective stop requiring a corrected Platform Lane packet.
3. **Normal PR and merge:** after the release gate passes, merge only the validated Platform change to
   `main` through the normal repository mechanism. No manual SQL substitute is permitted.
4. **Local Mac controlled release:** only after the merged SHA is known, Vault supplies the Founder one
   executable Local Mac packet to pull canonical `academy-platform` `main`, preflight the expected
   migration state, run the repository's normal migration/release command, and stop on failure. The
   packet must not print credentials, connection values, raw logs or application data.
5. **Post-release proof:** run read-only ACL/RLS metadata confirmation plus a minimal, tenant-safe Admin
   regression through the normal application surface. Confirm the two unchanged Admin projections work
   for an eligible Admin, non-Admin/tenant boundaries remain protected, no table-wide or `id` access was
   granted, and no unrelated API behavior changed. A failed check triggers the prevalidated rollback or
   corrective Platform packet.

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

**FOUNDER-DELEGATED DELIVERY AUTHORITY ACTIVE — VAULT OWNS ROUTING, GATES AND NEXT ACTIONS WITHIN THIS
LOCKED HOTFIX SCOPE; THE FOUNDER RECEIVES ONLY READY-TO-RUN LOCAL MAC COPY/PASTE PACKETS.**
