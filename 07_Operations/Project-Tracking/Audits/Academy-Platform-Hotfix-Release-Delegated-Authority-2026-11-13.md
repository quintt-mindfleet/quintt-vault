---
title: "Academy Platform Hotfix Release — Founder-Delegated Delivery Authority"
type: founder-delegated-delivery-authority
status: source-merge-authorised-aurora-release-runbook-pending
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

`[[Academy-Platform-Hotfix-Release-Validation-2026-11-13]]` records a passed source gate: current
`main` and the merge base are `d59ba901`, candidate `51115f8a` is one clean commit ahead, and its only
delta is the locked forward migration with the expected SHA-256. Static validation passed and no
prohibited access or source expansion was found.

The Platform hotfix now moves through this controlled route:

1. **Normal PR and source merge:** Platform Lane creates a normal PR for exactly candidate `51115f8a`
   and merges only that validated one-file change to `main`. This advances source only; it is not a
   production migration and must not be substituted by manual SQL.
2. **Infra release-runbook gate:** `INFRA-HOTFIX-AURORA-RELEASE-RUNBOOK-01` inspects the canonical
   `academy-infra` repository without production/AWS access and returns the tracked normal Aurora
   release command, preflight, rollback/revocation procedure and ownership. The tracked Platform source
   did not contain this route; its Supabase workflow is not established for Aurora and its `db:migrate`
   route is unsafe because it rebuilds `public`.
3. **Bounded release-mechanism correction if absent:** if Infra confirms no existing safe canonical
   route, it must implement only the minimal repository-owned release mechanism needed for this exact
   migration, with credential references but no values, immutable migration-SHA guard, migration-head
   preflight, transaction/lock control, explicit rollback and no destructive/reset behavior. Vault will
   route that bounded source change through normal review before using it.
4. **Local Mac controlled release:** only after the merged SHA and canonical Aurora release command are
   known, Vault supplies the Founder one executable Local Mac packet to pull canonical
   `academy-platform` `main`, preflight the expected migration state, run the repository-owned release
   command and stop on failure. The packet must not print credentials, connection values, raw logs or
   application data.
5. **Post-release proof:** run read-only ACL/RLS metadata confirmation plus a minimal, tenant-safe Admin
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

**FOUNDER-DELEGATED DELIVERY AUTHORITY ACTIVE — SOURCE MERGE IS AUTHORISED; THE ONLY PRODUCTION
OPERATIONS BLOCKER IS THE MISSING CANONICAL AURORA RELEASE RUNBOOK. VAULT OWNS ROUTING, GATES AND NEXT
ACTIONS WITHIN THIS LOCKED HOTFIX SCOPE; THE FOUNDER RECEIVES ONLY READY-TO-RUN COPY/PASTE PACKETS.**
