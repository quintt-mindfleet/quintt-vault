---
title: "D-2026-10-06 — Current plan scoping and the golden path"
type: decision-log
status: living
version: v1.0
last_updated: 2026-10-06
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Distributor-OS-Build-State-Register-v0.1]]"
  - "[[Distributor-OS-Build-Backlog-v0.1]]"
  - "[[D-2026-10-05-planner-is-the-database-engine]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-06-current-plan-scoping-and-the-golden-path.md
tags: [decision-log, planner, dispatch, distributor-os]
---

# D-2026-10-06 — Current plan scoping and the golden path

## Status
**decided** by ctopod (Engineering decision authority); AG informed 2026-10-06.

## Context
The planner engine is the database (D-2026-10-05). Allocation C105 is fixed. The preview and persist routes are in place.

## Decision
1. Include shops with `geo_precision` UNKNOWN in the preview, exclude them from assigned stops, record `GEO_PRECISION_UNKNOWN_OR_UNVERIFIED`.
2. Golden path first: preview → persist → allocate → approve → start → deliver → complete → invoice with SQL-seeded data.
3. Fix C111 (routed_shops_without_demand) and C112 (round-robin order) in the same work.

## Consequences
A first plan can be produced from SQL-seeded shops; location verification remains deferred (C106, H5, H6, H24).

## Evidence
`dbfe0f5` adds the three plan routes, lists UNKNOWN-precision shops as excluded, fixes allocation and the round-robin case. CI `37295869459` passed.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-06 | Birth. Logs scoping for UNKNOWN precision and the golden-path-first order. | ctopod (Engineering) |
