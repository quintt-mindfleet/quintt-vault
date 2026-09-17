---
title: "V-Farm — Core Domain Module Specs (VF-06a)"
type: vertical-kb
status: living
version: v1.1
last_updated: 2026-09-18
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[V-Farm-SRS-Ingest-Record-v1.0]]"
  - "[[V-Farm-System-Architecture-v1.0]]"
  - "[[V-Farm-IP-Boundary-Spec-v1.0]]"
  - "[[V-Farm-Data-Model-v1.0]]"
  - "[[V-Farm-PMO-and-Master-Index-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/09_V-Farm/03_Module-Specs/V-Farm-Module-Specs-Core-Domain-v1.0.md"
tags: [v-farm, module-specs, core-domain, m1, iaags-core]
---

# V-Farm — Core Domain Module Specs (VF-06a)

> Covers the modules that gate M1 (functional demo: registration → membership →
> order → wallet → farmer/cutting-center/delivery status flow): Entitlement,
> Wallet, Orders, Database. Specs items marked Full/Partial only, per the derived
> disposition register in `V-Farm-SRS-Ingest-Record-v1.0` §Item-Level Register.
> Deferred items are named but not specced — nothing to build.

---

## §0 — Database Disposition (resolved 2026-09-18)

Resolved by Founder decision — no longer blocking. The disposition call is logged as
explicit **S5 signals** in `V-Farm-SRS-Ingest-Record-v1.0` §Item-Level Register
(Derivation Method, signal 5; Database table + footnote + Accepted Variances):

- **VF-DB-005 (Catalogue and price versions) → Deferred.** Tied to the deferred
  multi-party settlement pricing engine (VF-ORD-004) — named but not specced, nothing
  to build.
- **Remaining 2 signed-Deferred → not assigned.** Accepted as a favorable-to-client
  scope variance (6 F / 3 P / 1 D delivered vs 4 F / 3 P / 3 D signed — 2 extra Full).

All six Full rows specced in §4 below (VF-DB-001, 003, 006, 007, 009, 010) are
confirmed in scope and carry no remaining resolution condition.

---

## §1 — Entitlement (synthesized — no dedicated SRS module)

Entitlement isn't a standalone SRS module; it's assembled from Customer App's
membership-adjacent items and Admin-005. Lives in `iaags-core/entitlement` per
`V-Farm-IP-Boundary-Spec-v1.0` §2.

| Item | Source | Disposition | Build spec |
|---|---|---|---|
| VF-ADM-005 | Admin | Full | Plan/tier CRUD (admin-side). Writes to `iaags-core.entitlements` table. |
| VF-CUS-002 | Customer App | Full | Profile creation triggers entitlement lookup on registration — not plan selection itself (no dedicated "select membership" item exists in the register; implied by workflow step 2 in the 19-step SRS flow, built against `entitlements` table's activation-status field). |

**Note:** the SRS's 19-step workflow step 2 ("Select Membership/Subscription Plan
→ Customer Entitlements Activated") has no corresponding item ID in the 112-item
register — a genuine gap in the source SRS, not a derivation artifact. Build this
against `iaags-core.entitlements` schema (VF-04 §2) using the workflow narrative
as the spec of record since no item ID exists to cite.

## §2 — Wallet (6 items — 4 Full / 1 Partial / 1 Deferred)

`iaags-core/wallet-ledger`, tables `wallet_accounts` + `wallet_ledger_entries` (VF-04 §2).

| Item | Requirement | Disposition | Build spec |
|---|---|---|---|
| VF-WAL-001 | Display current balance | Full | Read from `wallet_accounts.balance`, computed or cached from ledger sum — pick one at build time, log the choice here once decided. |
| VF-WAL-002 | Add funds through payment gateway | Full | Sandbox gateway integration (per VF-INT-002, Full but sandbox-only). Writes `wallet_ledger_entries` (type: top-up). |
| VF-WAL-003 | Deduct booking amount | Full | Order confirmation triggers ledger debit. Must be atomic with order status transition (VF-ORD-001 dependency) — no partial-debit state. |
| VF-WAL-004 | Process eligible refunds | Partial | Refund rules engine reduced — manual admin-triggered refund only, no automated eligibility calculation in MVP. |
| VF-WAL-005 | Show transaction history | Full | Read `wallet_ledger_entries` filtered by account, paginated. |
| VF-WAL-006 | Admin adjustment with reason/audit | — | Deferred. Not built. |

## §3 — Orders (8 items — 3 Full / 3 Partial / 2 Deferred)

`iaags-core/order-management`, tables `orders`, `order_items`, `order_status_history` (VF-04 §2).

| Item | Requirement | Disposition | Build spec |
|---|---|---|---|
| VF-ORD-001 | Check inventory before booking | Full | Reservation check against `livestock_batches` availability (vfarm-app) before order creation — cross-schema read, no write until confirmed. |
| VF-ORD-002 | Create and modify cart | Full | Pre-order state, in-memory or session-scoped — does not touch `orders` table until checkout. |
| VF-ORD-003 | Enforce booking cutoff rules | Partial | Manual cutoff check only (fixed time window), no configurable rules engine. |
| VF-ORD-004 | Calculate product/processing/delivery/discount pricing | — | Deferred (full multi-party settlement pricing). Not built — MVP order total is flat/manual pricing, spec this as the Partial-equivalent replacement if the client expects *some* total shown; flag if this creates a UX gap against VF-ORD-005/007 needing a number to act on. |
| VF-ORD-005 | Authorize payment/wallet deduction | Partial | Sandbox gateway (per VF-INT-002) + wallet debit (VF-WAL-003) — live gateway onboarding Phase 2. |
| VF-ORD-006 | Create processing/delivery tasks | — | Deferred (fulfilment-task auto-generation). Manual task creation only, if at all — confirm with cutting-center/delivery module specs (VF-06b) whether MVP needs *any* task record or just order-status field changes. |
| VF-ORD-007 | Apply cancellation/refund rules | Partial | Manual, paired with VF-WAL-004's manual refund. |
| VF-ORD-008 | Maintain immutable order event history | Full | Every status transition writes `order_status_history` — this is also the `iaags-core.governance` audit-log trigger point (VF-05 §3). |

**Cross-item risk flagged, not fabricated:** VF-ORD-004 being Deferred while VF-ORD-005/007
(Partial, payment/refund) are in scope creates a real sequencing question — you can't
authorize payment or refund against an amount if pricing calculation is deferred.
This needs a resolution before Orders build starts: either a minimal flat-pricing
stopgap gets specced (not currently in Schedule A as a named item), or VF-ORD-005/007's
Partial scope is redefined as "wallet deduction against admin-set price" rather than
"payment authorization against calculated price." Flagging here rather than picking
silently, since it changes what gets built.

## §4 — Database (10 items — 6 Full / 3 Partial / 1 Deferred)

Schema split per VF-04 §2/§3. Only Full/Partial items specced; the 1 Deferred item
(VF-DB-005) is named but not specced — nothing to build (§0).

| Item | Requirement | Disposition | Build spec |
|---|---|---|---|
| VF-DB-002 | Family/member/ownership relationships | Partial | Reduced — single-owner `customers` record, no `family_accounts` join table build (matches VF-CUS-003 Deferred — consistent, family accounts aren't in scope anywhere). |
| VF-DB-004 | Animal/batch inventory records | Partial | `livestock_batches` table built at reduced field-set — health/quarantine status as a simple enum, not a full state-machine (quarantine controls are SRS workflow step 6, deferred per Initiative-Blueprint's Phase 2 note on disease/quarantine). |
| VF-DB-008 | Camera registry and entitlements | Partial | `cctv_registry` built (matches VF-CCTV Full items — registry, access control, health, event-linkage are all Full), but entitlement linkage to plan tiers reduced. |
| VF-DB-001 | User master and role relationships | Full | `users` + `roles` master data and role mapping — entitlement integration point for VF-ADM-005. |
| VF-DB-003 | Farm master and partner data | Full | `farms` + partner records — master data for farmer profiles and farm-dashboard reads. |
| VF-DB-006 | Order header/line/event data | Full | `orders` / `order_items` / `order_status_history` — consumed by VF-ORD-001/002/008. |
| VF-DB-007 | Ledger-based wallet transactions | Full | `wallet_accounts` + `wallet_ledger_entries` (VF-04 §2) — consumed by VF-WAL-001/003/005. |
| VF-DB-009 | Farm-processing-package-delivery links | Full | Trace-identity chain core to M1 — package/QR (VF-CC-006) and delivery-link joins for the M1 demo flow. |
| VF-DB-010 | Security and business audit logs | Full | `audit_logs` writes triggered on governance events (VF-ORD-008 hook point, VF-05 §3). |

---

## §5 — Open Items

1. **§3 — VF-ORD-004/005/007 pricing sequencing.** Blocking for Orders build start, not for Wallet/Entitlement. The only remaining open item.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-18 | Initial Core Domain specs (Entitlement synthesized, Wallet, Orders, Database) against the derived Item-Level Register. Two build-blocking gaps flagged (§0 Database disposition, §3 Orders pricing sequencing) rather than resolved by assumption. | masterpod, Founder-approved |
| v1.1 | 2026-09-18 | Database disposition resolved by Founder decision (S5, logged in `V-Farm-SRS-Ingest-Record-v1.0` §Item-Level Register): VF-DB-005 → Deferred (tied to VF-ORD-004 settlement pricing); remaining 2 signed-Deferred accepted as favorable-to-client variance (6F/3P/1D vs 4F/3P/3D signed). §0 blocking flag removed; §4 completed with six confirmed Full rows (VF-DB-001/003/006/007/009/010); §5 Open Items reduced to the single remaining item — Orders pricing sequencing (VF-ORD-004/005/007, blocking for Orders only). Frontmatter-only version bump v1.0→v1.1, filename unchanged. | masterpod, Founder-approved |