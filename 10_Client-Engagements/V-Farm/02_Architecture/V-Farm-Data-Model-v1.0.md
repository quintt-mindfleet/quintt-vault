---
title: "V-Farm — Data Model"
type: vertical-kb
status: living
version: v1.0
last_updated: 2026-09-18
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[V-Farm-IP-Boundary-Spec-v1.0]]"
  - "[[V-Farm-ADR-001-Core-Reuse-Strategy-v1.0]]"
  - "[[V-Farm-SRS-Ingest-Record-v1.0]]"
vault_path: "Quintuple-KB/10_Client-Engagements/V-Farm/02_Architecture/V-Farm-Data-Model-v1.0.md"
tags: [v-farm, data-model, schema, iaags-core]
---

# V-Farm — Data Model

> Entity-level model split by the §2/§3 boundary in `V-Farm-IP-Boundary-Spec-v1.0`.
> This document specifies entities and relationships, not full column-level DDL —
> field-level detail is authored at build time in VF-06 (Module Specs) against
> Schedule A's item-level register, not fabricated here in advance of that reconciliation.

---

## §1 — Scope

Built from the verified 19-step V-FARM workflow (`V-Farm-SRS-Ingest-Record-v1.0`)
and MSA Schedule A's Database module disposition (4 Full / 3 Partial / 3 Deferred
of 10 total items). The exact VF-DB-NNN item-to-table mapping is reconciled in
VF-07 (Execution Register) once build starts — this document establishes the
entity shape, not the item-level checklist.

## §2 — `iaags-core` Schema (Quintuple IP)

| Table | Purpose | Key relationships |
|---|---|---|
| `entitlements` | Membership tier, activation status, entitlement rules | Referenced by `vfarm-app.customers` |
| `wallet_accounts` | One per customer, prepaid balance | 1:1 with `vfarm-app.customers` |
| `wallet_ledger_entries` | Append-only ledger (top-up, debit, refund) | FK → `wallet_accounts` |
| `orders` | Order header, lifecycle status | FK → `vfarm-app.customers`, `vfarm-app.livestock_batches` |
| `order_items` | Line items | FK → `orders` |
| `order_status_history` | State-machine transition log | FK → `orders` |
| `traceability_packages` | Package ID, QR reference | FK → `orders`, `vfarm-app.cutting_center_requests` |
| `traceability_events` | Chain-of-custody event log (farm → cutting → cold storage → dispatch → delivery) | FK → `traceability_packages` |
| `audit_log` | Immutable, append-only, Layer 8 governance record — every state-changing action across both schemas | No inbound FK (deliberately decoupled — see §4) |

## §3 — `vfarm-app` Schema (Client-Specific)

| Table | Purpose | Key relationships |
|---|---|---|
| `customers` | Registration, KYC, address | FK → `iaags-core.entitlements`, `iaags-core.wallet_accounts` |
| `family_accounts` | Multi-member household grouping (Partial scope per Schedule A) | FK → `customers` |
| `farms` | Farm registry | — |
| `livestock_batches` | Batch/animal-group records, health/quarantine status | FK → `farms` |
| `farmer_profiles` | Farmer app users | FK → `farms` |
| `cutting_center_requests` | Batch verification, weighing, QC, packing status | FK → `livestock_batches`, `iaags-core.orders` |
| `delivery_assignments` | Driver, manual status updates (no live GPS — Deferred per Schedule A) | FK → `iaags-core.orders` |
| `cctv_registry` | Camera/farm mapping, access-control metadata | FK → `farms` |
| `cctv_access_tokens` | Simulated/test-feed session tokens | FK → `cctv_registry`, `customers` |
| `admin_users` | Admin console accounts | — |

## §4 — Relationships & Schema-Extension Pattern

`vfarm-app` tables reference `iaags-core` primary keys via foreign key — they do
**not** duplicate `iaags-core`'s columns. This mirrors `Platform-Architecture-ADR-v1.0`
§3.3's schema-extension principle (extend, don't fork) even though `iaags-core`
itself is a declared-debt substitute for the formal configuration layer per
ADR-001 §5 — the *extension discipline* is worth honoring even where the
*extraction mechanism* is a substitute.

`audit_log` deliberately has no inbound FK from either schema — it's an
append-only write target both schemas' state-changing operations call into,
not a joined table. This matches the governance-first requirement without
coupling the audit mechanism to either schema's lifecycle.

## §5 — Tenancy Model

V-FARM is a **single-tenant deployment** — one client, VA5, not a multi-tenant
SaaS like Distributor-OS. No `tenant_id` + RLS multi-tenancy complexity is
required for this engagement's actual operation.

**Design choice:** tables are still structured RLS-*compatible* (a `tenant_id`
column reserved but defaulted to a single value, not actively enforced) — cheap
to include now, meaningfully reduces future rework if `iaags-core` ever serves a
second tenant. This is a small forward-compatibility investment, not scope creep
against Schedule A — it costs schema design time only, no additional build time
against the 77 in-scope requirements.

## §6 — Open Items

Field-level DDL, indexes, and migration sequencing are deferred to build time
(VF-06/VF-07) — not fabricated here. This document is frozen at the entity/
relationship level per Vertical-Build-Methodology Phase 0 discipline: contracts
frozen before consumers build against them, but only the contracts that are
actually decided, not placeholder detail.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-18 | Initial data model. Entity-level split across iaags-core/vfarm-app schemas, relationships, single-tenant-with-RLS-headroom design choice. Field-level DDL explicitly deferred to build time. | masterpod, Founder-approved |