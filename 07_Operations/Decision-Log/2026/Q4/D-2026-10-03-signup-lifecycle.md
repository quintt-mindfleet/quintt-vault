---
title: "D-2026-10-03 — signup lifecycle: REGISTERED added, READY not added, OWNER removed"
type: decision-log
status: living
version: v1.0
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
The lifecycle refactor (`3528853`, `f416ac0`) made provisioning atomic via
`provision_tenant` and introduced explicit tenant statuses.

## Decision

Add **`REGISTERED`** as a tenant status in `provision_tenant`'s
`p_initial_status` parameter. Deliberately **do NOT add `READY`**. Remove the
**`OWNER`** role everywhere (it can no longer exist); last-admin guard applies
within the remaining roles. `ARCHIVED` → `CLOSED` transition retained.

## Alternatives

- **Add `READY` now** — rejected: would needlessly broaden activation surface
  before the readiness gate (C24) is built.
- **Keep `OWNER`** — rejected: it could not actually exist post-refactor and
  removing it closes the C39 elevation surface.

## Consequences

- Signup is atomic: no orphan Auth users or tenants (C36 closed at `3528853`).
- `REGISTERED` is a real, creatable status; `READY` stays out of the enum until
  the readiness gate exists.
- OWNER-based privilege paths are closed (C39 closed at `3528853`, `f416ac0`).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs decision: REGISTERED added, READY deliberately not added, OWNER removed, ARCHIVED→CLOSED retained. | Anand Ganesan (Founder & MD) |