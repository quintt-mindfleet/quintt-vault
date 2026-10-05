---
title: "D-2026-10-05 — The planner is the database engine"
type: decision-log
status: living
version: v1.0
last_updated: 2026-10-05
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Distributor-OS-Build-State-Register-v0.1]]"
  - "[[Distributor-OS-Build-Backlog-v0.1]]"
  - "[[D-2026-10-03-dispatch-lifecycle-routes]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-05-planner-is-the-database-engine.md
tags: [decision-log, planner, dpe, distributor-os]
---

# D-2026-10-05 — The planner is the database engine

## Status

**decided** by ctopod (Engineering decision authority); AG informed 2026-10-05.

## Context

Two planners exist. The database holds a complete, tested engine of ten `dpe_` functions. The TypeScript services are an older second planner.

## Decision

1. The database engine is the planner. The TypeScript pipeline and its routes are retired once the new routes land (C107).
2. The plan API is a preview and a persist. POST /api/dispatch_plans/preview is read-only; POST /api/dispatch_plans persists through `dpe_persist_plan` with the hash and base version; a stale preview answers 409.
3. The stock allocation serves only shops that will receive a stop (C105).
4. A golden-path live check comes before input write surfaces.
5. Location verification is designed after the golden path (H5, H6, H24).

## Consequences

- Shops with NULL or unreadable cadence, unverified location, or no capacity are excluded with a reason.
- Allocation under shortage ignores `priority_tier` (C108) and a re-plan's allocation still counts delivered shops (C110); both are recorded.

## Evidence

Reproduced C105 against the real function sources: the old allocator gave stock to shops that never receive a stop. The fix passes the tests.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-05 | Birth. Logs the database engine as the planner, the plan API shape, the allocation fix and the golden-path-first order. | ctopod (Engineering) |
