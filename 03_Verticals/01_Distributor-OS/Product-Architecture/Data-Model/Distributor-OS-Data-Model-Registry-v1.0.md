---
title: Distributor OS Data Model & RLS Registry
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-17
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Data-Model-Registry-v1.0.md
tags: [distributor-os, data-model, rls, migrated-from-notion]
---
# Distributor OS Data Model & RLS Registry

Migrated from the Notion export on 2026-09-17 (Group 3/9). This registry enumerates the 20 tables of the Distributor-OS data model with their canonical RLS posture. Full policy text (Policies, Policies details, Indexes, Spec Link, Columns, Write Model, dates) lives in each table's own page — see [[Distributor-OS-Data-Model-and-RLS-v1.0]] for the operational write model and [[Distributor-OS-Master-KB-v1.0]] for vault placement.

| Table | Tenant Scoped | tenant_id NOT NULL | RLS Enabled | Risk Notes |
| --- | --- | --- | --- | --- |
| ai_requests | Yes | Yes | Yes | Never store raw prompts/responses if they can contain sensitive data.<br>Ensure every AI call writes a record (including BLOCKED/ERROR) for audit completeness.<br>Keep cost_estimate deterministic (versioned pricing table; avoid ad-hoc logic). |
| ai_usage_limits | Yes | Yes | Yes | Enforce budget checks in API middleware; DB is config store.<br>Do not allow managers to change limits (prevents cost creep/internal misuse).<br>Make fallback behavior deterministic and auditable; log enforcement decisions to event_journal. |
| vehicles | Yes | Yes | Yes | Added 2026-09-25 to fill a gap in already-Approved canon (SPEC-DPE-001 requires vehicle-capacity data, never added during the D82 reconciliation).<br>capacity_units is a v1 simplification — single scalar budget, not SKU-UOM-aware.<br>Linked to dispatch_assignments via vehicle_id as of 2026-09-26 (DPE Phase 1, Stage 4). |
| warehouses | Yes | Yes | Yes | Added 2026-09-25 alongside vehicles to fill a gap in already-Approved canon (SPEC-DPE-001 lists warehouses as a Planning Engine dependency, never added during the D82 reconciliation).<br>No consumer wired yet — inventory_batches.warehouse_id was added 2026-09-26 (DPE Phase 0) but no allocator/route-origin logic populates or reads it.<br>STAFF is read-only (simpler than shops' join-based pattern; no staff-to-warehouse relationship exists yet to join against). |
| shop_sku_profiles | Yes | Yes | Yes | Added 2026-09-26 to realize DR (explicit SKU demand) for DPE Phase 1 Stage 2, per Founder decision: persistent per-shop standing profile, not per-run input.<br>FK behavior is CASCADE (not RESTRICT) on shop_id/sku_id — a profile row is the join itself, no independent lifecycle worth protecting.<br>STAFF has zero access (standing commercial config, same posture as inventory_batches). |
| dispatch_assignments | Yes | Yes | Yes | RLS boundary for staff visibility—never widen staff reads to tenant scope.<br>Enforce versioning rule: no in-place assignment updates on override.<br>If staff_id mapping is wrong, staff can read another staff route; treat current_staff_id() as security-critical.<br>`vehicle_id` added 2026-09-26 (DPE Phase 1, Stage 4) — nullable FK to vehicles.id, ON DELETE RESTRICT. |
| dispatch_line_items | Yes | Yes | Yes | Staff should never see pricing—keep only qty + sku reference.<br>Versioning rule: no in-place updates on override; new version rows only.<br>Validate staff visibility through assignment join (not just tenant_id). |
| dispatch_route_cache | Yes | Yes | Yes | Never allow clients to write this table; route generation must be backend/service-role only.<br>Pick one geometry format and freeze it (encoded polyline recommended).<br>Cache invalidation is via version increment, not update-in-place (prevents route jumping). |
| dispatch_runs | Yes | Yes | Yes | Critical invariant: no silent recompute after APPROVED.<br>Enforce status transitions + version increments in API/RPC.<br>inputs_hash must be stable for determinism tests.<br>Ensure staff visibility only via assignment join. |
| dispatch_stops | Yes | Yes | Yes | Primary staff execution surface; lock down updates to status/timestamps only.<br>Prevent “jump back”: reject updates where dispatch_version != current assignment/run version.<br>Handle post-override writes with VERSION_CONFLICT at API.<br>Never allow staff to update assignment_id, stop_order, shop_id. |
| event_journal | Yes | Yes | Yes | Never allow UPDATE/DELETE; corrections are compensating events.<br>Keep payload bounded; store heavy artifacts elsewhere and reference ids.<br>Treat as audit backbone; ensure event_type/ref_type/ref_id are stable and queryable. |
| inventory_batches | Yes | Yes | Yes | Allocator must use transactional locking (SELECT ... FOR UPDATE) to prevent negative stock.<br>If using qty_reserved, mutate it only within the same allocator transaction.<br>Treat this as derived state; reconcile from inventory_ledger to correct drift.<br>`warehouse_id` added 2026-09-26 (DPE Phase 0, FK → warehouses.id, ON DELETE RESTRICT) — schema link only, not yet consumed by allocator. |
| inventory_ledger | Yes | Yes | Yes | Never allow UPDATE/DELETE; corrections via compensating entries.<br>Write ledger entries in the same transaction that reserves/decrements batches.<br>Validate ref_type/ref_id consistency to keep auditability strong. |
| invoice_lines | Yes | Yes | Yes | Do not expose price fields (unit_price, line_amount) to staff endpoints.<br>Enforce tenant_id consistency with parent invoice (API + DB constraint/trigger).<br>Prefer insert-only behavior post-issuance; corrections via credit/debit note pattern or compensating events. |
| invoices | Yes | Yes | Yes | Staff must never access invoices (financial separation).<br>Invoice totals must be computed server-side (deterministic + auditable).<br>If cancellations are allowed, capture reason + actor in event_journal (compensating events). |
| payments | Yes | Yes | Yes | Prefer corrections via compensating (negative) payments rather than UPDATE/DELETE.<br>Validate invoice_id belongs to same tenant + shop (if present).<br>Ensure reference_no uniqueness where relevant (method-dependent) to prevent duplicate postings.<br>Always emit PaymentRecorded to event_journal for audit trail. |
| shops | Yes | Yes | Yes | Minimize staff shop visibility; do not leak full shop list.<br>For offline UX, use API-controlled projections (not broader RLS).<br>Ensure the assignment join path is correct; wrong joins can broaden staff visibility.<br>`priority_tier` added 2026-09-26 (DPE Phase 0) — see table page CHANGELOG. |
| sku_prices | Yes | Yes | Yes | NEW 2026-09-27 (ADR-FIN-002, D139) — resolves the NaN-price gap in automated invoice generation. Columns: id (PK), tenant_id (FK → tenants.id), sku_id (FK → skus.id), shop_id (FK → shops.id, NULL = tenant-wide default price, non-null = per-shop negotiated override), unit_price (numeric, CHECK >= 0), effective_from (date, default current_date), created_by_user_id (FK → users.id), created_at. Index: (tenant_id, sku_id, shop_id, effective_from desc) for as-of pricing. Explicitly NOT dispatch_line_items or skus — pricing stays invisible to staff; same RLS posture as invoice_lines and shop_sku_profiles (ADMIN/MANAGER only). Prefer shop-specific then tenant-default row at invoice_date; refuse INVOICE_PRICE_NOT_FOUND if none; log caller-supplied divergences as InvoicePriceOverridden to event_journal.<br>Supports tenant-default + per-shop override + price history modes simultaneously; later price changes never retroactively alter issued invoices (unit_price captured at issuance on invoice_lines). |
| skus | Yes | Yes | Yes | Safe for staff read if SKU names already appear in route line items.<br>Do not store pricing here unless finance governance is ready.<br>Keep SKU catalog deterministic and minimal (not ERP-grade). |
| staff_profiles | Yes | Yes | Yes | current_staff_id(tenant_id) must be correct; any bug can cause staff cross-access.<br>Avoid staff self-update unless absolutely necessary; prefer manager/RPC-controlled edits.<br>If user_id is enabled later, ensure uniqueness to prevent multiple staff_profiles per user per tenant.<br>`max_shops_per_route` added 2026-09-26 (DPE Phase 0) — independent of `vehicles.max_shops_per_route`, see table page CHANGELOG. |
| tenant_memberships | Yes | Yes | Yes | This table controls tenant isolation; bugs can cause full RLS bypass.<br>Prevent self-escalation of role/status via UPDATE.<br>Prefer admin-only writes; invitations should be RPC-only with server-side validation. |
| tenant_settings | Yes | Yes | Yes | Avoid storing secrets/credentials here.<br>Prevent manager writes without audit; prefer admin-only writes.<br>Dispatch computation must snapshot settings at run creation to keep deterministic execution.<br>Treat feature_flags changes as governed; record changes to event_journal. |
| tenants | No | No | Yes | High-impact table: broad read leaks tenant roster.<br>Never accept tenant_id from client; derive via membership.<br>Plan enforcement must be deterministic in API/middleware (not via RLS). |
| users | No | No | Yes | Do not store tenant_id here; membership drives tenant isolation.<br>RLS cannot easily restrict columns—enforce column-level update restrictions in API/RPC.<br>Treat PII carefully; avoid wide SELECT exposure. |

![Canonical RLS Pattern diagram](generated-image-1772641530008.png)
