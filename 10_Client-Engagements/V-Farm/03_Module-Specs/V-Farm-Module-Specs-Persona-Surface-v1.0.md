---
title: "V-Farm — Persona Surface & Integration Module Specs (VF-06b)"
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
  - "[[V-Farm-Module-Specs-Core-Domain-v1.0]]"
  - "[[V-Farm-PMO-and-Master-Index-v1.0]]"
vault_path: "Quintuple-KB/10_Client-Engagements/V-Farm/03_Module-Specs/V-Farm-Module-Specs-Persona-Surface-v1.0.md"
tags: [v-farm, module-specs, persona-surface, m2, vfarm-app]
---

# V-Farm — Persona Surface & Integration Module Specs (VF-06b)

> Covers the modules that gate M2 (full scope live on staging, UAT sign-off):
> Customer App, Farmer App, Cutting Center, Delivery, Admin, CCTV, APIs,
> Integrations, Testing. All in `vfarm-app` per `V-Farm-IP-Boundary-Spec-v1.0`
> §3, except CCTV-access-layer's registry/token components which sit in
> `iaags-core/governance`-adjacent territory — flagged per item below.
> Specs items marked Full/Partial only, per the derived disposition register
> in `V-Farm-SRS-Ingest-Record-v1.0` §Item-Level Register. Deferred items are
> named, not specced.

---

## §0 — Carried-Forward Items from VF-06a (resolved / in force)

1. **Database disposition — resolved 2026-09-18 (S5).** The 3 unnamed Deferred
   items were resolved by Founder decision (logged in
   `V-Farm-SRS-Ingest-Record-v1.0` §Item-Level Register): VF-DB-005 → Deferred
   (tied to VF-ORD-004), the remaining 2 accepted as a favorable-to-client
   scope variance. No table remains under an unconfirmed Full/Deferred split;
   see VF-06a §0/§4.
2. **VF-ORD-004/006 pricing and task-generation gap** (VF-06a §3) — still in
   force. Directly affects §3 (Cutting Center) and §4 (Delivery) below, where
   "processing request" and "delivery assignment" are described in the SRS
   workflow as auto-generated from orders. Per VF-ORD-006 (Deferred), this
   document specs **manual task creation** at the cutting-center/delivery
   surface level — a farmer or admin manually marks a batch "ready for
   cutting" and creates the cutting-center/delivery record by hand, rather
   than the order layer auto-generating it. This is the concrete resolution
   of VF-06a §5 item 2's "confirm with VF-06b" note. The related Orders
   pricing-sequencing question (VF-06a §3) was resolved 2026-09-18 — see
   VF-06a §3/§5; it is no longer an open item.

---

## §1 — Customer App (14 items — 5 Full / 2 Partial / 7 Deferred)

Resolved 2026-09-18: the 2 Partial items are now named by Founder decision — logged
as **S5 signals** in `V-Farm-SRS-Ingest-Record-v1.0` §Item-Level Register (Customer
App rows: VF-CUS-005, VF-CUS-013). All 5 Full and 2 Partial items are specced below;
the 7 Deferred items are named, not specced.

| Item | Requirement | Disposition | Build spec |
|---|---|---|---|
| VF-CUS-001 | Login with mobile OTP | Full | Consumes `iaags-core` OTP flow (VF-INT-001). |
| VF-CUS-002 | Create/edit customer profile | Full | Writes `vfarm-app.customers`; triggers entitlement lookup per VF-06a §1. |
| VF-CUS-004 | Show farm, wallet, orders, alerts | Full | Dashboard aggregate read — no new writes. |
| VF-CUS-005 | View assigned farm and ownership status | Partial | Reduced — ownership-status display off M1 critical path (S5, 2026-09-18); the assigned-farm read still feeds the M1 dashboard (VF-CUS-004), but no dedicated ownership-status view. |
| VF-CUS-006 | Browse available products and availability | Full | Read `livestock_batches` availability, respecting the "cannot allocate to two confirmed orders" business rule (SRS §6) — reservation check lives in Orders (VF-06a §3), this is read-only browse. |
| VF-CUS-007 | Book product subject to availability/cutoff | Full | Triggers VF-ORD-001/002/003 (VF-06a §3). |
| VF-CUS-013 | View history, invoice and status | Partial | Reduced — history/status read built (orders + `order_status_history`, customer-scoped), but invoice display without computed total pending VF-ORD-004 (deferred pricing) — no amount shown until that resolves (S5, 2026-09-18). |

## §2 — Farmer App (10 items — all Full)

| Item | Requirement | Build spec |
|---|---|---|
| VF-FRM-001 | Farm dashboard | Aggregate read: assigned farm's batches, orders, alerts. |
| VF-FRM-002 | Add/update livestock/batch records | Writes `livestock_batches`. |
| VF-FRM-003 | Record animal health events | Writes health-event log — simple table, not a full clinical record system. |
| VF-FRM-004 | Record vaccination schedule/status | Writes vaccination status field(s) on `livestock_batches` or a linked table — pick one at build time. |
| VF-FRM-005 | Record feed consumption | Writes feed log — simple table. |
| VF-FRM-006 | Update production and availability | Writes `livestock_batches` availability, feeds VF-CUS-006's read. |
| VF-FRM-007 | Record mortality and reason | Writes to `livestock_batches` status + reason field. |
| VF-FRM-008 | View farm-linked demand/orders | Read `orders` filtered by farm allocation. |
| VF-FRM-009 | View settlement and earnings | Depends on VF-ADM-004's admin-set catalogue price (resolved 2026-09-18 — see VF-06a §3), not VF-ORD-004's deferred calculation. "Earnings" shows order count/status at the flat admin-set price, not a computed multi-party split. |
| VF-FRM-010 | Receive farm/order alerts | Notification trigger points defined, actual delivery channel per §7 Integrations below (push/SMS/WhatsApp all Deferred — in-app alert list only for MVP). |

## §3 — Cutting Center (9 items — 8 Full / 1 Deferred)

| Item | Requirement | Disposition | Build spec |
|---|---|---|---|
| VF-CC-001 | Receive processing queue | Full | Per §0.2 — manually created from a farmer/admin action, not auto-generated from order confirmation. |
| VF-CC-002 | Create processing batch | Full | Writes `cutting_center_requests`. |
| VF-CC-003 | Record actual processing weight | Full | SRS business rule: "actual processed weight is authoritative for final quantity/billing" — this value overrides any estimate. |
| VF-CC-004 | Update processing status | Full | State field on `cutting_center_requests`. |
| VF-CC-005 | Record package details | Full | Writes `traceability_packages` (iaags-core). |
| VF-CC-006 | Generate and link QR to package | Full | SRS business rule: "every final package must have unique Package ID; QR must resolve to traceability record." |
| VF-CC-007 | Record storage location/status | Full | Cold-storage field on `traceability_packages` or linked event. |
| VF-CC-008 | Mark package dispatched | Full | Writes `traceability_events` (iaags-core), dispatch event. |
| VF-CC-009 | Link camera/time to processing batch | — | Deferred. Not built. |

**QC rejection business rule** (SRS §6): "QC rejection must block package release until an approved disposition is recorded" — build this as a hard gate on VF-CC-006/008, not a soft warning.

## §4 — Delivery (8 items — 6 Full / 2 Deferred)

| Item | Requirement | Disposition | Build spec |
|---|---|---|---|
| VF-DLV-001 | Delivery partner login | Full | Shares auth pattern with VF-CUS-001. |
| VF-DLV-002 | View assigned deliveries | Full | Per §0.2 — manually assigned, not auto-generated from VF-ORD-006 (Deferred). |
| VF-DLV-003 | Display route and stops | — | Deferred (live GPS). |
| VF-DLV-004 | Confirm pickup from center | Full | Manual status update: `delivery_assignments.status = 'picked_up'`. |
| VF-DLV-005 | Share active delivery location | — | Deferred (live GPS). |
| VF-DLV-006 | Verify customer delivery OTP | Full | OTP verification at delivery, separate from login OTP (VF-INT-001) — confirm if same or separate OTP mechanism at build time. |
| VF-DLV-007 | Capture proof of delivery | Full | Photo/signature capture — local-first storage per VF-INT-008 (Partial). |
| VF-DLV-008 | Record failed delivery reason | Full | Status + reason field. |

## §5 — Admin (10 items — 6 Full / 1 Partial / 3 Deferred)

| Item | Requirement | Disposition | Build spec |
|---|---|---|---|
| VF-ADM-001 | Operational KPI dashboard | Full | Aggregate reads across orders/wallet/farms — no new writes. |
| VF-ADM-002 | Manage users and roles | Full | `admin_users` CRUD + role assignment. |
| VF-ADM-003 | Onboard/manage partner farms | Full | `farms` CRUD. |
| VF-ADM-004 | Manage catalogue, pricing, availability | Full | **Note:** "pricing" here is catalogue list-price management, distinct from VF-ORD-004's Deferred order-total calculation — this item is in scope, that one isn't. Keep the distinction explicit in build to avoid scope confusion. |
| VF-ADM-005 | Configure plans and entitlements | Full | Spec'd already in VF-06a §1. |
| VF-ADM-006 | Monitor/manage order exceptions | Full | Admin view + manual override on `order_status_history`. |
| VF-ADM-007 | Manage cameras and access permissions | Partial | Registry/access-control management UI for the CCTV items built in §6 below; live-hardware-dependent permission actions excluded. |
| VF-ADM-008 | Revenue/commission/settlements | — | Deferred. |
| VF-ADM-009 | Export operational reports | — | Deferred (P1). |
| VF-ADM-010 | Admin activity/audit logs | — | Deferred — note this is the *admin-facing view* of the audit log; the `iaags-core.governance` audit log itself is still written per VF-05 §3 regardless, it's just not exposed in the Admin UI for MVP. |

## §6 — CCTV (7 items — 6 Full / 1 Deferred)

Software access-control layer only; live camera hardware out of scope per MSA Clause 2.4.

| Item | Requirement | Disposition | Build spec |
|---|---|---|---|
| VF-CCTV-001 | Register IP camera with unique ID | Full | `cctv_registry` CRUD (vfarm-app, per VF-04 §3). |
| VF-CCTV-002 | Provide authorized live video | Full | Simulated/test feed only — no real RTSP/WebRTC stream (that's VF-INT-007, Deferred). |
| VF-CCTV-003 | Restrict camera by role/farm/plan | Full | Access-control logic, ties to VF-ADM-007 (Partial) and entitlement (VF-06a §1). |
| VF-CCTV-004 | Camera online/offline status | Full | Health-check field, can be mocked against the simulated feed. |
| VF-CCTV-005 | Link camera/time window to batch | Full | Event-linkage table — distinct from VF-CC-009 (Deferred, real camera-to-processing linkage); this is the software-layer version. |
| VF-CCTV-006 | Retention/recording policy config | — | Deferred (P1). |
| VF-CCTV-007 | Prevent unauthorized direct access | Full | `cctv_access_tokens` (iaags-core-adjacent per IP-Boundary §3) — session-token gating. |

## §7 — APIs (12 items — 7 Full / 1 Partial / 4 Deferred)

| Item | Endpoint | Disposition |
|---|---|---|
| VF-API-001 | POST /auth/otp/request | Full |
| VF-API-002 | POST /auth/otp/verify | Full |
| VF-API-003 | GET /farms/{id} | Full |
| VF-API-004 | GET /products | Full |
| VF-API-005 | POST /orders | Full |
| VF-API-006 | GET /orders/{id} | Full |
| VF-API-007 | GET /wallet/balance | Full |
| VF-API-008 | POST /wallet/topup | Partial — sandbox gateway only |
| VF-API-009 | GET /cameras/{id}/stream-token | — Deferred |
| VF-API-010 | GET /trace/{qr} | — Deferred |
| VF-API-011 | POST /deliveries/{id}/status | — Deferred |
| VF-API-012 | POST /notifications/send | — Deferred (P1) |

No build notes beyond disposition — these map directly to the module specs
above (§1–§6) that consume them; a separate API-contract-freeze document is
out of scope at this engagement's size (per PMO Index §1 document-count
discipline) unless build reveals a real need for one.

## §8 — Integrations (8 items — 2 Full / 1 Partial / 5 Deferred)

| Item | Integration | Disposition | Note |
|---|---|---|---|
| VF-INT-001 | OTP auth provider | Full | Any Indian OTP/SMS-auth provider with a sandbox tier — pick at build time, not specced here. Vendor selection deliberately deferred (2026-09-18, Founder decision) — current stub in vfarm-app/src/server.ts accepts any 6-digit OTP for local MVP development. Real provider integration (request/verify contract, session-token handling) is a pre-M1-demo task, not a blocker for backend logic development. |
| VF-INT-002 | Payment gateway | Full | **Full but sandbox-only** — live merchant onboarding is a V-FARM-side dependency (KYC, settlement account), not a Quintuple build item; flag this distinction to VA5 explicitly so "Full" isn't misread as "live payments work on day one." |
| VF-INT-003 | Geocoding/routing/maps | — | Deferred |
| VF-INT-004 | Push notifications | — | Deferred |
| VF-INT-005 | Transactional SMS | — | Deferred (P1) |
| VF-INT-006 | Transactional WhatsApp | — | Deferred (P1) |
| VF-INT-007 | IP camera streaming | — | Deferred |
| VF-INT-008 | Cloud object storage | Partial | Local-first storage for MVP (media/files written to local/staging disk, not a cloud bucket) — consistent with the local-first development instruction governing this whole engagement. |

## §9 — Testing (10 items — 1 Full / 3 Partial / 6 Deferred)

| Item | Scope | Disposition |
|---|---|---|
| VF-TST-001 | Auth flow tests | Partial — covered as part of core build, no dedicated QA cycle |
| VF-TST-002 | E2E full lifecycle | — Deferred |
| VF-TST-003 | Ledger integrity tests | Partial — wallet core tested; refund-path reduced |
| VF-TST-004 | Auth + live stream tests | — Deferred |
| VF-TST-005 | QR trace-chain tests | — Deferred |
| VF-TST-006 | GPS/OTP/POD/failure tests | — Deferred |
| VF-TST-007 | Role/API authorization tests | Partial — reduced matrix |
| VF-TST-008 | Load testing | — Deferred |
| VF-TST-009 | Device-matrix testing | — Deferred (moot, no native app) |
| VF-TST-010 | Business owner UAT | Full | This **is** the M2 acceptance gate per `V-Farm-Engagement-Terms-v1.0` — not optional, the only Testing item that's contractually load-bearing regardless of its P0/Full label on paper. |

---

## §10 — Open Items

1. §0.2's manual-task-creation resolution for Cutting Center/Delivery — implemented as specced above; revisit if VF-ORD-004/006 ever get unblocked and a real auto-generation path becomes in-scope.
2. VF-INT-002's sandbox-vs-live distinction (§8) — recommend stating this explicitly to VA5 before M1 demo to avoid a scope-perception gap at the client review.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-18 | Initial Persona Surface & Integration specs (Customer/Farmer/Cutting-Center/Delivery/Admin/CCTV/APIs/Integrations/Testing) against the derived Item-Level Register. Resolves VF-06a §5 item 2 (manual task creation for cutting-center/delivery). Carries forward Database and Customer-App unnamed-item gaps as unresolved. | masterpod, Founder-approved |
| v1.1 | 2026-09-18 | Customer App gap resolved by Founder decision (S5, logged in `V-Farm-SRS-Ingest-Record-v1.0` §Item-Level Register): VF-CUS-005 → Partial (ownership-status view off M1 critical path), VF-CUS-013 → Partial (invoice display without computed total pending VF-ORD-004). §1 now specs all 5 Full + 2 Partial items (14 total — 7 Deferred named, not specced); §0 item 1 (Database) marked resolved (see VF-06a §0); §10 Open Items reduced (Customer App gap removed). Frontmatter-only version bump v1.0→v1.1, filename unchanged. | masterpod, Founder-approved |
| v1.2 | 2026-09-18 | VF-FRM-009 build note updated to reference the resolved Orders pricing basis (VF-06a §3) — admin-set catalogue price, not deferred multi-party calculation. Frontmatter-only version bump v1.1→v1.2, filename unchanged. | masterpod, Founder-approved |
| v1.3 | 2026-09-18 | VF-INT-001 vendor decision formally flagged — vendor selection deliberately deferred (Founder decision); code stub accepts any 6-digit OTP for local MVP development; real provider integration (request/verify contract, session-token handling) scoped as a pre-M1-demo task, not a backend-logic blocker. Version bump v1.2→v1.3, filename unchanged. | masterpod, Founder-approved |