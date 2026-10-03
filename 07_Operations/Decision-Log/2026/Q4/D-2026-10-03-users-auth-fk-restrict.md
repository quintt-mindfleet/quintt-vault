---
title: "D-2026-10-03 — users FK RESTRICT and removal of legacy CASCADE key"
type: decision-log
status: living
version: v1.0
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

The schema carried a legacy `users_id_fkey` on tenant-related tables with
`ON DELETE CASCADE`, which would silently delete tenant-scoped rows when a user
record disappeared — a data-integrity risk for finance and audit tables. The
lifecycle refactor (`3528853`) introduced a single authoritative FK with
`ON DELETE RESTRICT`, and the legacy CASCADE key was removed (`41cdebb`).

## Decision

The **`users` FK to tenant-scoped tables is `RESTRICT`** — a single FK
(`users_id_auth_fkey`) replacing the legacy CASCADE key. Delete of a referenced
user is blocked unless tenant-scoped rows are removed by an explicit, governed
path first.

## Alternatives

- **Keep `ON DELETE CASCADE`** — rejected: silent row loss under user deletion.
- **`SET NULL`** — rejected: would orphan tenant-scoped rows and break NOT NULL
  postures in finance/audit tables.

## Consequences

- Deleting a user can no longer silently cascade-destroy tenant data.
- Explicit removal now requires a deliberate, auditable path (see
  `remove_membership`), with concurrency of that path still to be proven (C80).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs decision: users FK is RESTRICT (single `users_id_auth_fkey`), legacy CASCADE key removed. | Anand Ganesan (Founder & MD) |