---
title: "V-Farm — Core Domain Module Specs (VF-06a)"
type: vertical-kb
status: living
version: v1.3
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
vault_path: "Quintuple-KB/10_Client-Engagements/V-Farm/03_Module-Specs/V-Farm-Module-Specs-Core-Domain-v1.0.md"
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
| VF-ORD-004 | Calculate product/processing/delivery/discount pricing | — | Deferred (full multi-party settlement pricing engine). Resolved 2026-09-18 (Founder decision): no rules-engine calculation built. Order total for MVP is the catalogue list price set via VF-ADM-004 (Full, already in scope) — a flat, admin-set price, not a computed multi-party split. |
| VF-ORD-005 | Authorize payment/wallet deduction | Partial | Partial — sandbox gateway (VF-INT-002) + wallet debit (VF-WAL-003), against the admin-set catalogue price (VF-ADM-004), not a calculated total (VF-ORD-004 remains Deferred). "Authorization" means debiting the wallet for that fixed price. |
| VF-ORD-006 | Create processing/delivery tasks | — | Deferred (fulfilment-task auto-generation). Manual task creation only, if at all — confirm with cutting-center/delivery module specs (VF-06b) whether MVP needs *any* task record or just order-status field changes. |
| VF-ORD-007 | Apply cancellation/refund rules | Partial | Partial — manual refund (VF-WAL-004) against the same admin-set price basis as VF-ORD-005. No automated multi-party reversal calculation. |
| VF-ORD-008 | Maintain immutable order event history | Full | Every status transition writes `order_status_history` — this is also the `iaags-core.governance` audit-log trigger point (VF-05 §3). |

Resolved 2026-09-18 (Founder decision, S5): VF-ORD-005/007's Partial scope is defined as
wallet deduction/refund against VF-ADM-004's admin-set catalogue price — not against a
calculated multi-party settlement total. This requires no new build beyond what's already
specced in §3 and VF-06b §5 (Admin). Logged as an S5-equivalent scope clarification, not
a new item.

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

1. **Known risk, accepted, non-blocking (2026-09-18): `packAndQC`'s two-phase
   transaction is not atomic.** Implementation note (build-time discovery, not
   a design decision made here): `vfarm-app/cutting-center-app/index.ts`'s
   `packAndQC` cannot wrap QC approval, QR generation, and the `packed` status
   transition in a single database transaction, because `generateQR` is an
   external call to `iaags-core/traceability` that must complete between two
   separate commits. If the process fails between those two commits, a
   package can be left `qc_status='approved'` while its cutting-center request
   is stranded at `weighed` — a half-committed state no rollback can recover.
   `generateQR` is also not idempotent: a retry after partial failure would
   emit a duplicate `traceability.qr_generated` audit event.
   **Accepted for MVP** — low-probability under current single-user local
   development. **Must be resolved before any production/multi-user
   deployment** — via an idempotency key on QR generation, or restructuring
   to avoid the external call mid-transaction. Tracked here so it isn't
   rediscovered cold at M2 or production planning.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-18 | Initial Core Domain specs (Entitlement synthesized, Wallet, Orders, Database) against the derived Item-Level Register. Two build-blocking gaps flagged (§0 Database disposition, §3 Orders pricing sequencing) rather than resolved by assumption. | masterpod, Founder-approved |
| v1.1 | 2026-09-18 | Database disposition resolved by Founder decision (S5, logged in `V-Farm-SRS-Ingest-Record-v1.0` §Item-Level Register): VF-DB-005 → Deferred (tied to VF-ORD-004 settlement pricing); remaining 2 signed-Deferred accepted as favorable-to-client variance (6F/3P/1D vs 4F/3P/3D signed). §0 blocking flag removed; §4 completed with six confirmed Full rows (VF-DB-001/003/006/007/009/010); §5 Open Items reduced to the single remaining item — Orders pricing sequencing (VF-ORD-004/005/007, blocking for Orders only). Frontmatter-only version bump v1.0→v1.1, filename unchanged. | masterpod, Founder-approved |
| v1.2 | 2026-09-18 | Orders pricing-sequencing resolved by Founder decision: VF-ORD-005/007 Partial scope defined as wallet deduction against VF-ADM-004's admin-set catalogue price, not a calculated multi-party total. No new build required. §5 Open Items now empty — VF-06a fully build-ready. Frontmatter-only version bump v1.1→v1.2, filename unchanged. | masterpod, Founder-approved |
| v1.3 | 2026-09-18 | §5 Open Items: logged packAndQC two-phase transaction risk (non-atomic QC-approve → QR-generate → packed-transition sequence, discovered during build) as accepted-for-MVP, must-resolve-before-production. Frontmatter-only version bump v1.2→v1.3, filename unchanged. | masterpod |