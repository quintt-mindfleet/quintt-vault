---
title: "D-2026-10-03 — users FK RESTRICT and removal of legacy CASCADE key"
type: decision-log
status: living
version: v1.0.1
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Distributor-OS-Build-State-Register-v0.1]]"
  - "[[D-2026-10-03-signup-lifecycle]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-users-auth-fk-restrict.md
tags: [decision-log, users, foreign-key, restrict, cascade, distributor-os]
---

# D-2026-10-03 — users FK RESTRICT and removal of legacy CASCADE key

## Status

**decided, ratified** (AG alone; Founder-only project, Mano review vacant)

## Context

The schema carried a legacy `users_id_fkey` on `public.users.id` referencing
`auth.users(id)` with `ON DELETE CASCADE`. A GoTrue identity deletion therefore
silently deleted the `public.users` row, and `tenant_memberships_user_id_fkey` is
itself `ON DELETE CASCADE`, so memberships followed. Migration
`20261004010000_users_auth_users_fk.sql` (`3528853`) replaced the legacy key with a
single FK, `users_id_auth_fkey`, with `ON DELETE RESTRICT`, dropping the legacy
constraint in the same migration. `41cdebb` is a separate change
(`remove_membership`, C2).

## Decision

`public.users.id` references `auth.users(id)` with **`ON DELETE RESTRICT`**, as a
single FK (`users_id_auth_fkey`) replacing the legacy CASCADE key. Deleting a
GoTrue identity that still has a `public.users` row is refused; the row must be
removed first, deliberately.

## Alternatives

- **Keep `ON DELETE CASCADE`** — rejected: silent row loss under identity deletion.
- **`SET NULL`** — rejected: `public.users.id` is the primary key and cannot be
  nulled.

## Consequences

- Deleting a GoTrue identity can no longer silently cascade-delete its
  `public.users` row; it is refused while that row exists.
- Signup rollback is unaffected: a failed `provision_tenant` leaves an auth user
  with no `public.users` row, which `SignupService` deletes best-effort (`f416ac0`).
- Membership removal is governed separately by `remove_membership` (`41cdebb`, C2);
  its concurrency is not yet proven (C80).

## Correction log

Corrected 2026-10-03 against [[Distributor-OS-Build-State-Register-v0.1]] and commits `3528853` and `41cdebb`. Decision intent unchanged; v1.0 factual statements corrected:

- The key is `public.users.id` → `auth.users(id)`, not a key on tenant-related tables. Legacy `users_id_fkey` was ON DELETE CASCADE; `users_id_auth_fkey` is ON DELETE RESTRICT.
- The legacy key was dropped in `3528853`, not `41cdebb` (which is `remove_membership`, C2).
- Removed unsupported finance/audit-table claims; SET NULL is excluded because `users.id` is the primary key.
- Consequences restated: RESTRICT refuses deletion of a GoTrue identity that still has a `public.users` row; membership removal is governed separately (C80 open).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs decision: users FK is RESTRICT (single `users_id_auth_fkey`), legacy CASCADE key removed. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-10-03 | Factual correction against Build-State-Register-v0.1, `3528853`, `41cdebb`: FK is users.id → auth.users(id); legacy key dropped in `3528853` not `41cdebb`; SET NULL rationale and consequences restated. | ctopod (Engineering) |
