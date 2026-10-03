---
title: "D-2026-10-03 — Shops are created through a governed RPC, with unverified geography"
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
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-shop-create-via-rpc.md
tags: [decision-log, rpc, distributor-os]
---

# D-2026-10-03 — Shops are created through a governed RPC, with unverified geography

## Status

**decided** by ctopod (Engineering decision authority); AG informed 2026-10-03.

## Context

POST /api/shops answered 400 on every call: the repository wrote a column (`registry_initialized`) that `shops` has never had (C7, C78). The earlier design also wrote the audit row in a second round trip after the insert, and spread the caller's whole object into the insert. `shops` has no uniqueness on (tenant_id, name).

## Decision

Create shops through the `create_shop` RPC (migration `20261004050000`, D148). One transaction validates the input, checks the actor (an ACTIVE ADMIN or MANAGER of the tenant, and an ACTIVE user), inserts the row and writes the `ShopCreated` journal row. The route takes a strict body: name (1 to 200 characters), address (at most 500), phone (at most 30), and geo_lat and geo_lng together or not at all. Any other key, including the legacy shopName, contactNumber and cadence, is refused. `geo_precision` is always UNKNOWN and `cadence` is stored NULL. Responses carry stable codes (INVALID_INPUT 400, Forbidden 403, INTERNAL 500) and never database text.

## Alternatives

- **Repair the insert's column list** — rejected: it left the non-atomic audit row and the mass-assignment path.
- **Trust a caller-supplied precision** — rejected: in the reference data, coordinates labelled ROOFTOP differed from device GPS by more than 1 km in 11 of 14 matched pairs.
- **Accept cadence now** — rejected: its canonical shape is undecided (H23).

## Consequences

- A shop created through the API is not dispatchable: UNKNOWN precision is excluded from clustering (D109) and a NULL cadence is manual-only (D106). Registered as C94; it needs the verification path (H5, H6, H24) and the cadence shape (H23).
- Clients that send the legacy keys receive 400. The frontend is deferred (A3) and will be built on the OpenAPI contract.
- There is no idempotency: a retry after a lost response can create a duplicate shop. That belongs to the W1 contract.
- Shop PATCH and DELETE remain non-atomic (C88).

## Evidence

Commits `51df546` and `bbee275`. Billing suite 22 blocks and 220 assertions on both image tags (d148 holds 11 checks). Live suite 171 checks, 0 failed, including 14 shop-creation checks. CI runs `37124828881` and `37126145004` completed success.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs the decision to create shops through create_shop with UNKNOWN precision and NULL cadence. | ctopod (Engineering) |
