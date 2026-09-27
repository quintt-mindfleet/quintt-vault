---
title: SKU Pricing & Invoice Payment Terms Model
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-Spec-FIN-SPEC-001-Financial-Documents-and-Payment-Recording-Model-v1.0]]"
  - "[[Distributor-OS-ADR-FIN-001-Financial-Integrity-Rules-Invoices-and-Payments-v1.0]]"
  - "[[Distributor-OS-Table-dispatch_line_items-v1.0]]"
  - "[[Distributor-OS-Table-skus-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-FIN-002-SKU-Pricing-and-Invoice-Payment-Terms-Model-v1.0.md
tags: [distributor-os, data-model, adr-addendum, D139]
---

# SKU Pricing & Invoice Payment Terms Model (D139)

## Context

ADR-FIN-001 specifies client-supplied `unit_price` per invoice line with
server-computed totals — no stored price catalog was ever part of the
original design. `skus` and `dispatch_line_items` both explicitly forbid
storing price ("do not store pricing here unless finance governance is
ready" / "not stored here, avoid leakage"). This was workable under a
manual, ADMIN/MANAGER-driven invoice creation flow.

Automated invoice generation from dispatch data (`InvoiceGenerationService`,
`BatchInvoiceService`) was added without a price source to draw from,
producing `NaN` unit prices on every attempt — documented as a known gap
in `20260927180500_invoice_creation_rpcs.sql` and never resolved.

Founder confirmation (2026-09-27): the dairy vertical requires all three
pricing modes simultaneously — a tenant-wide default catalog price, a
per-shop negotiated override, and price history (so a later price change
never retroactively alters an already-issued invoice, which already holds
via `invoice_lines.unit_price` being captured at issuance).

## Decision

### New table: `sku_prices`

id uuid, PK
tenant_id uuid, not null, FK -> tenants.id
sku_id uuid, not null, FK -> skus.id
shop_id uuid, null, FK -> shops.id
-- NULL = tenant-wide default price
-- non-null = shop-specific negotiated override
unit_price numeric, not null, CHECK (unit_price >= 0)
effective_from date, not null, default current_date
created_by_user_id uuid, null, FK -> users.id
created_at timestamptz, not null, default now()


Indexes: `(tenant_id, sku_id, shop_id, effective_from desc)`.

**This table is explicitly NOT `dispatch_line_items` or `skus`.** Storing
price on `dispatch_line_items` was considered and rejected: that table is
staff-readable via the assignment join (`current_staff_id()`), and canon's
own risk notes on that table state pricing must never be visible to staff.
`sku_prices` follows the same RLS posture as `invoice_lines` and
`shop_sku_profiles` — ADMIN/MANAGER only, staff denied entirely.

### Resolution rule, at invoice-issuance time (server-side, inside `issue_invoice`)

For a given `(tenant_id, sku_id, shop_id, invoice_date)`:
1. Prefer the most recent `sku_prices` row where `shop_id` matches and
   `effective_from <= invoice_date`.
2. Fall back to the most recent row where `shop_id IS NULL` (tenant
   default) and `effective_from <= invoice_date`.
3. If neither exists, and the caller supplied no `unit_price`, refuse with
   `INVOICE_PRICE_NOT_FOUND` — never default to zero or a guessed value.
4. If the caller supplies an explicit `unit_price` that diverges from the
   resolved price, accept it (ad-hoc/negotiated discount is a legitimate
   real-world case) but log the divergence to `event_journal` as
   `InvoicePriceOverridden`, carrying both the resolved and the applied
   price, so ad-hoc pricing is visible in audit rather than silent.

This preserves ADR-FIN-001's principle (server-computed totals, from
verifiable inputs) while adding the missing resolution step automated
generation needs.

### `invoices.due_date`

No canon precedent existed for payment terms. New columns:

shops.payment_terms_days integer, null
tenant_settings.default_payment_terms_days integer, not null, default 30
invoices.due_date date, null


`due_date` is computed and **snapshotted onto the invoice at issue time**
(`invoice_date + coalesce(shop.payment_terms_days,
tenant_settings.default_payment_terms_days)`), following the same
determinism principle already stated on `tenant_settings`: "dispatch
computation must snapshot settings at run creation to keep deterministic
execution." A later change to a shop's or tenant's terms must never
retroactively alter an already-issued invoice's due date.

Once `due_date` exists and is populated, the `GET /invoices` `overdue`
filter and `outstanding_balance_service`'s bucket naming (currently
`age_*`, deliberately not `overdue_*` per D138) can be revisited — not
part of this decision, tracked separately.

## Consequences

- Positive: automated invoice generation becomes possible without
  guessing prices; three pricing modes satisfied with one table; staff
  price-visibility boundary preserved; audit trail for discounted
  invoices.
- Negative: a new table with no populating UI yet — invoice generation
  remains blocked until prices are entered for the SKUs in use. This is
  the correct failure mode (loud refusal) rather than silently invoicing
  at zero.
- Open item: `FIN-SPEC-001`'s status is inconsistent (frontmatter:
  `living`; body top-level metadata block: "Status: Approved"; §Version
  footer: "Status: **Draft** (Pending Approval)") — flagged for Founder
  clarification, does not block this addendum.

## Spec Link
- `FIN-SPEC-001`, `ADR-FIN-001`

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-27 | Initial creation. ADR-FIN-002 addendum to FIN-SPEC-001/ADR-FIN-001: `sku_prices` catalog with tenant-default + shop-override + history modes, price-resolution rule at `issue_invoice` (with `INVOICE_PRICE_NOT_FOUND` and `InvoicePriceOverridden` audit), payment-terms columns (`shops.payment_terms_days`, `tenant_settings.default_payment_terms_days`, `invoices.due_date` snapshotted at issue). Resolves the NaN-price known gap in automated invoice generation. D139. | ctopod (Engineering) |