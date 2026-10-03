---
title: "D-2026-10-03 — SKUs and prices are written through governed RPCs"
type: decision-log
status: living
version: v1.1
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Distributor-OS-Build-State-Register-v0.1]]"
  - "[[Distributor-OS-Build-Backlog-v0.1]]"
  - "[[D-2026-10-03-shop-create-via-rpc]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-sku-and-price-governed-writes.md
tags: [decision-log, rpc, distributor-os]
---

# D-2026-10-03 — SKUs and prices are written through governed RPCs

## Status

**decided** by ctopod (Engineering decision authority); AG informed 2026-10-03. The numeric bounds are working values (confidence medium to low); each is a one-line change.

## Context

There was no way to create a SKU through the API, and prices, which invoicing resolves from `sku_prices` (ADR-FIN-002), could only be entered by SQL. `skus` has no uniqueness on `sku_code` and the old repository insert spread the caller's object. `event_journal_ref_type_check` had no member for a SKU.

## Decision

Two RPCs (migration `20261004060000`, D149), service_role only, actor passed explicitly, each writing its audit row in the same transaction, and `sku` added to the journal vocabulary.

- **create_sku**: ADMIN or MANAGER. uom is one of L, ML, KG, PCS (exactly what the table accepts; the application's older G was always rejected). Name 1 to 200 characters, unique per tenant and case-sensitive (SKU_NAME_TAKEN, 409). sku_code optional, at most 50, not unique. is_perishable defaults true; shelf life 1 to 3650 days.
- **set_sku_price**: ADMIN only. Price greater than 0, at most 10,000,000, at most 4 decimal places. Effective date today or later (UTC). Insert-only: a second price for the same SKU, scope and date is PRICE_ALREADY_SET (409). The SKU, and the shop when one is given, must belong to the tenant (foreign keys are not tenant-composite, C86). The journal row records the price previously in force for the same scope.

## Alternatives

- **Let MANAGER set prices** — rejected for now: prices are commercial commitments that invoices snapshot. One line in the function and one in the route-policy table.
- **Allow past effective dates** — rejected: a backdated row could change the price a later-generated invoice for an earlier date resolves to.
- **Allow a price of 0** — rejected: free goods need an explicit mechanism; invoicing refuses a missing price rather than defaulting to zero.
- **Overwrite a same-day price** — rejected: it destroys history.

## Consequences

- A price entered wrongly today cannot be corrected until tomorrow (a new row dated later), so the wrong price stays in force today. No tenant is live. If a pilot needs same-day correction, add a governed correct_price RPC with its own journal row; do not add an UPDATE.
- `sku_code` can still be duplicated (C93).
- NaN is refused explicitly: it sorts above every number in Postgres, so the table's CHECK (unit_price at least 0) accepts it.

## Evidence

Commit `f4ceac0`. Billing block d149 holds 20 checks; the suite is 22 blocks and 220 assertions on both image tags. CI run `37127531895` completed success. The routes, policy entries and 35 live checks landed in `cb6f9ee` (live suite 205 checks, 0 failed); CI run `37141121887` on `29d7f8e` completed success.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs the governed SKU and price RPCs, the pricing rules and their known limitation. | ctopod (Engineering) |
| v1.1 | 2026-10-03 | Evidence updated: routes and live checks landed in cb6f9ee. | ctopod (Engineering) |
