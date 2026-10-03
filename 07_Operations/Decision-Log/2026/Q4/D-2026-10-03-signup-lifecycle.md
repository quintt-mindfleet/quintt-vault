---
title: "D-2026-10-03 — signup lifecycle: REGISTERED added, READY not added, OWNER removed"
type: decision-log
status: living
version: v1.0.1
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[D-2026-10-03-identity-token-verification]]"
  - "[[D-2026-10-03-users-auth-fk-restrict]]"
  - "[[Distributor-OS-Build-State-Register-v0.1]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-signup-lifecycle.md
tags: [decision-log, signup, lifecycle, tenants, owner, provisioning, distributor-os]
---

# D-2026-10-03 — signup lifecycle: REGISTERED added, READY not added, OWNER removed

## Status

**decided, ratified** (AG alone; Founder-only project, Mano review vacant)

## Context

Signup and login were impossible on the migrated schema: no `REGISTERED` status,
`OWNER` role, and a non-atomic provisioning path leaving orphan Auth users/tenants.
Atomic provisioning landed in `3528853`: `public.provision_tenant` writes the tenant,
user, membership and settings in one transaction. `f416ac0` then declared the
lifecycle: it added `REGISTERED` to the tenant statuses (ACTIVE, SUSPENDED and
CLOSED already existed) and gave `provision_tenant` a `p_initial_status` parameter.

## Decision

Declare **`REGISTERED`** as a tenant status (tenants status check, migration
`20261004030000_declare_signup_lifecycle.sql`, `f416ac0`); the statuses are
REGISTERED, ACTIVE, SUSPENDED, CLOSED. `provision_tenant` gains `p_initial_status`
(`REGISTERED` or `ACTIVE`, default `ACTIVE`) by replacing the 6-argument function:
self-serve signup creates the tenant `REGISTERED` and onboarding activates it once;
administrator provisioning creates it `ACTIVE`. Deliberately **do NOT add `READY`**
(nothing drives a tenant to it). Replace the **`OWNER`** role with **`ADMIN`**
everywhere (the founding member of a signup tenant is `ADMIN`; `OWNER` could not
exist under the schema); the last-admin guard applies within the remaining roles.
`ARCHIVED` → `CLOSED` transition retained.

## Alternatives

- **Add `READY` now** — rejected: would needlessly broaden activation surface
  before the readiness gate (C24) is built.
- **Keep `OWNER`** — rejected: it could not actually exist post-refactor and
  removing it closes the C39 elevation surface.

## Consequences

- Signup is atomic: `provision_tenant` writes tenant, user, membership and settings
  in one transaction, so a failed signup leaves no orphan tenant. The GoTrue user
  created before the RPC is deleted best-effort on failure (C36 closed by
  `3528853`, `d2db7d4`, `f416ac0`).
- `REGISTERED` is a real, creatable status; `READY` stays out of the enum until
  the readiness gate exists.
- OWNER-based privilege paths are closed (C39 closed by `3528853`, `d2db7d4`,
  `f416ac0`).

## Correction log

Corrected 2026-10-03 against [[Distributor-OS-Build-State-Register-v0.1]] and commits `3528853`, `d2db7d4`, `f416ac0`. Decision intent unchanged; v1.0 factual statements corrected:

- Atomic provisioning (`provision_tenant`) landed in `3528853`; `f416ac0` declared `REGISTERED` and added `p_initial_status`.
- `REGISTERED` is a tenant status; `p_initial_status` is a separate `provision_tenant` parameter (REGISTERED|ACTIVE, default ACTIVE).
- `OWNER` is replaced by `ADMIN` (Build Backlog C39), not merely removed.
- C36 and C39 are closed by `3528853`, `d2db7d4` and `f416ac0` together (Build Backlog).
- "No orphan Auth users" restated: the GoTrue user is deleted best-effort when provisioning fails, so a failed cleanup can still leave one.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs decision: REGISTERED added, READY deliberately not added, OWNER removed, ARCHIVED→CLOSED retained. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-10-03 | Factual correction against Build-State-Register-v0.1, `3528853`, `d2db7d4`, `f416ac0`: atomic provisioning attributed to `3528853`; REGISTERED vs p_initial_status distinguished; OWNER replaced by ADMIN; C36/C39 commit sets per Backlog; orphan-user claim restated. | ctopod (Engineering) |
