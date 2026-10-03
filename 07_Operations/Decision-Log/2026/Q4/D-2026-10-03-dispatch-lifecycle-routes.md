---
title: "D-2026-10-03 — The dispatch lifecycle is served through the governed RPCs"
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
  - "[[Distributor-OS-Build-Backlog-v0.1]]"
  - "[[D-2026-10-03-sku-and-price-governed-writes]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-dispatch-lifecycle-routes.md
tags: [decision-log, dispatch, lifecycle, rpc, distributor-os]
---

# D-2026-10-03 — The dispatch lifecycle is served through the governed RPCs

## Status

**decided** by ctopod (Engineering decision authority); AG informed 2026-10-03.

## Context

The database already held tested, SECURITY DEFINER lifecycle functions (`approve_dispatch_run`, `start_dispatch_run`, `complete_dispatch_run`, `override_dispatch_run`, `update_dispatch_stop_status`). The application did not use them: its approval and execution routes wrote columns that do not exist and were switched off by policy, and no route let field staff report a delivery at all. The functions take no tenant argument; the tenant is the run's tenant, found through the actor's membership.

## Decision

Serve the lifecycle through those functions, following ADR-DISPATCH-001 and ADR-EXEC-001.

- Routes: POST /api/dispatch_runs/:dispatch_run_id/{approve,start,complete} with `expected_version`, POST .../override with `base_version` and an optional reason, and POST /api/deliveries/:dispatch_stop_id/status for stop writes. The underscore path only; hyphenated aliases and PATCH variants are not enabled.
- Roles: run transitions are ADMIN or MANAGER; the stop write is STAFF only, on the caller's own assignment, matching ADR-EXEC-001 and the database function. A new `staffOnly` policy expresses it.
- The service verifies that the run or stop belongs to the request's tenant before calling the function, so a user who administers two tenants cannot act on one tenant's run while their request names another.
- Errors: not found or not permitted is 404 NOT_FOUND_OR_FORBIDDEN; a stale version, including a stop from a superseded version, is 409 VERSION_MISMATCH; a wrong state is 409 INVALID_TRANSITION; completing with unfinished stops is 409 INCOMPLETE_STOPS. No database text or id appears in any body.

## Alternatives

- **Repair the legacy services and repository methods** — rejected: they write nonexistent columns, bypass the state machine and journal after the write.
- **Let ADMIN or MANAGER write stop statuses** — rejected: ADR-EXEC-001 says operational changes go through override and versioning, and the function refuses them.

## Consequences

- A stop write that names the wrong run answers 404, not the 409 ADR-EXEC-001 describes for a stop outside the version. A 409 there would confirm to a staff member that a stop they cannot see exists. A wrong version still answers 409.
- Responses carry no `event_id` and the stop write has no `Idempotency-Key` header (C99); a repeated identical stop update is idempotent by construction.
- Cancel is not part of this decision (E12-B). Reservations are not reconciled at override or completion (C102).
- The legacy code is orphaned and is deleted in a cleanup commit (C97).

## Evidence

Commit `3468e54`. Live suite 251 checks, 0 failed, including 46 lifecycle checks. Route policy table 120 entries. CI run `37155431922` completed success.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs serving the lifecycle through the governed RPCs, the role split and the deliberate 404 on a mismatched run. | ctopod (Engineering) |
