---
title: V-Farm SRS Ingest Record
type: vertical-kb
status: living
version: v1.2
last_updated: 2026-09-18
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - masterpod
  - researchpod
related:
  - "[[D-2026-09-16-va5-investment-vfarm-engagement]]"
vault_path: Quintuple-KB/10_Client-Engagements/V-Farm/00_Source/V-Farm-SRS-Ingest-Record-v1.0.md
tags: [v-farm, ingest-record, srs, requirement-register, vertical-kb]
---

# V-Farm SRS Ingest Record

## Provenance

- **Source files:** `V_FARM_Corrected_Developer_Ready_SRS_v1.0.docx` (SRS) and `V_FARM_App_Development_Requirement_Sheet_v1.0.xlsx` (requirement register, 14 sheets: Master Index + 13 module sheets).
- **Location:** `/Users/ag/AG Folder/Quintuple/Reference-Sources/V-farm/` (external reference, binary).
- **File dates:** 2026-09-14 (both files). SRS document header: Version 1.0, 02 September 2026.
- **Vault status:** Not vault-tracked — binary `.docx`/`.xlsx`, excluded by `.gitignore`. This record is the vault-native transcription of the parts relevant to the engagement.

## End-to-End V-FARM Workflow (SRS §3, verbatim)

1. Customer Registration → KYC / Address → Terms & Consent
2. Select Membership / Subscription Plan → Customer Entitlements Activated
3. Customer Adds Prepaid Balance (Wallet) → Ledger Entry
4. Customer Views Farm / Livestock / Availability / CCTV
5. Demand Forecast → Production Planning → Farm Allocation
6. Farm Production → Health Monitoring → Disease / Quarantine Controls
7. Expected Output → Available Inventory → Reserved Inventory
8. Customer Selects Product / Entitlement → Order Created
9. Payment / Wallet Validation → Inventory Reservation → Order Confirmation
10. Farm / Batch Allocation → Processing Request
11. Cutting Center Receives Request → Animal / Batch Verification
12. Processing → Actual Weighing → QC → Final Packing
13. Package ID Generated → QR Created → Traceability Chain Completed
14. Cold Storage → Dispatch → Delivery Assignment
15. Driver Pickup Scan → Route / GPS → Customer Notification
16. Delivery OTP / POD → Delivered → Order Completed
17. Actual Weight Reconciliation → Refund / Additional Payment / Wallet Adjustment where required
18. Farm Share + V FARM Charges + Processing + Delivery + Taxes / Adjustments → Settlement
19. Analytics / Reports / Audit Trail

## Requirement Register — Module & Count Table (Master Index sheet, verbatim)

| Module | P0 | P1 | P2 | Total |
|---|---|---|---|---|
| Customer App | 12 | 2 | 0 | 14 |
| Farmer App | 10 | 0 | 0 | 10 |
| Cutting Center | 9 | 0 | 0 | 9 |
| Delivery | 8 | 0 | 0 | 8 |
| Admin | 9 | 1 | 0 | 10 |
| CCTV | 6 | 1 | 0 | 7 |
| Wallet | 6 | 0 | 0 | 6 |
| Orders | 8 | 0 | 0 | 8 |
| Database | 10 | 0 | 0 | 10 |
| APIs | 11 | 1 | 0 | 12 |
| Integrations | 6 | 2 | 0 | 8 |
| Testing | 10 | 0 | 0 | 10 |
| **Total** | **105** | **7** | **0** | **112** |

12 modules, 112 requirements total. P0 = 105, P1 = 7, P2 = 0.

## Key Business Rules (SRS §6, verbatim)

- Customer wallet is a prepaid balance and must be ledger-controlled; membership/entitlement is a separate domain.
- Inventory cannot be allocated to two confirmed orders at the same time.
- Reserved quantity must be time-bound and released automatically on expiry/cancellation according to business rules.
- Actual processed weight is authoritative for final quantity/billing where the product is weight-based.
- QC rejection must block package release until an approved disposition is recorded.
- Every final package must have a unique Package ID; QR must resolve to the package traceability record.
- Traceability must remain immutable/auditable from farm production through customer delivery.
- Quarantined batches cannot be reserved, allocated, processed or delivered.
- Customer PII must be exposed to farmers only when operationally necessary; delivery receives only required delivery information.
- Every financial movement must create an auditable ledger transaction.
- Settlement cannot be marked paid until required order, weight, QC and delivery records are complete.
- CCTV access must be role-based and all privileged access must be logged.
- Refunds and adjustments must reference the original order/transaction and reason.
- All critical status changes must retain timestamp, actor, source and audit record.

## Traceability Model (SRS §7, verbatim)

Required identity chain: Farm ID → Production/Livestock Batch ID → Processing Event ID → Actual Weight → QC Record → Package ID → QR → Cold Storage Record → Dispatch → Delivery → Customer Order.

## Item-Level Register (Derived)

> **Derived, not signed.** This register assigns a per-item disposition (Full / Partial / Deferred) to every row of the 112-item requirement register. It is derived transparently by the Hands from (a) the signed module-level scope in [[V-Farm-Engagement-Terms-v1.0]] and (b) the exclusion criteria logged in [[D-2026-09-16-va5-investment-vfarm-engagement]]. It does not itself constitute signed scope. Where an item-level assignment conflicts with a module-level count, the signed module-level counts in [[V-Farm-Engagement-Terms-v1.0]] remain authoritative for gating build scope.

### Derivation Method

Signal precedence, applied per item, highest first:

1. **S1 — Named exact match.** The item or its named semantic is explicitly named in the `Scope by Module` notes of [[V-Farm-Engagement-Terms-v1.0]] (e.g. "Camera-event linkage (VF-CC-009) deferred with live CCTV") → assign the stated disposition.
2. **S2 — Keyword match.** The item matches a per-module description in the signed notes (e.g. "Family/livestock-detail/camera schemas reduced or deferred") → assign the nearest credible disposition.
3. **S3 — Category-level exclusion.** The item belongs to a class gated on infrastructure outside Quintuple's control, per [[D-2026-09-16-va5-investment-vfarm-engagement]]: live CCTV hardware; live GPS / native-app-dependent delivery tracking; full multi-party settlement engine; load/performance/mobile-device-matrix testing → Deferred.
4. **S4 — Default Full.** No signal applies → deliver in scope.
5. **S5 — Founder decision.** Where S1–S4 leave a module unreconciled against the signed count, the Founder makes the disposition call directly, logged here with explicit S5 tag — distinct from algorithmic derivation.

### Derived Counts vs Signed Counts (checksum)

| Module | Signed F | Signed P | Signed D | Derived F | Derived P | Derived D | Check |
|---|---|---|---|---|---|---|---|
| Customer App | 5 | 2 | 7 | 5 | 2 | 7 | Match |
| Farmer App | 10 | 0 | 0 | 10 | 0 | 0 | Match |
| Cutting Center | 8 | 0 | 1 | 8 | 0 | 1 | Match |
| Delivery | 6 | 0 | 2 | 6 | 0 | 2 | Match |
| Admin | 6 | 1 | 3 | 6 | 1 | 3 | Match |
| CCTV | 6 | 0 | 1 | 6 | 0 | 1 | Match |
| Wallet | 4 | 1 | 1 | 4 | 1 | 1 | Match |
| Orders | 3 | 3 | 2 | 3 | 3 | 2 | Match |
| Database | 4 | 3 | 3 | 6 | 3 | 1 | Accepted variance (Founder decision, not force-fit) — 6F/3P/1D delivered vs 4F/3P/3D signed, 2 extra Full |
| APIs | 7 | 1 | 4 | 7 | 1 | 4 | Match |
| Integrations | 2 | 1 | 5 | 2 | 1 | 5 | Match |
| Testing | 1 | 3 | 6 | 1 | 3 | 6 | Match |
| **Total** | **62** | **15** | **35** | **64** | **15** | **33** | 1 accepted variance (Database) |

Signed totals (112 items): 62 F / 15 P / 35 D. Derived totals (112 items): 64 F / 15 P / 33 D. Derivation never force-fits: where the signed notes do not name an item, the Founder resolves it directly (S5) or the residual variance is recorded as Founder-accepted at the foot of this section rather than guessed.

### Customer App (14 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-CUS-001 | Login with mobile OTP | P0 | Full | S4 default — core M1 authentication |
| VF-CUS-002 | Create/edit customer profile | P0 | Full | S4 default — registration core in M1 |
| VF-CUS-003 | Create family and manage members | P0 | Deferred | S1 — "Family accounts" named deferred |
| VF-CUS-004 | Show farm, wallet, orders and alerts | P0 | Full | S4 default — M1 dashboard |
| VF-CUS-005 | View assigned farm and ownership status | P0 | Partial | S5 — Founder decision (2026-09-18): farm-detail view off M1 critical path |
| VF-CUS-006 | Browse available products and availability | P0 | Full | S4 default |
| VF-CUS-007 | Book product subject to availability/cutoff | P0 | Full | S4 default — M1 order path |
| VF-CUS-008 | Open authorized live farm/processing cameras | P0 | Deferred | S3 — live CCTV hardware-gated (Decision-Log); software layer demoed on simulated feed |
| VF-CUS-009 | View farm-to-fork traceability | P0 | Deferred | S1 — "customer-facing traceability view" named deferred |
| VF-CUS-010 | Track order delivery | P0 | Deferred | S1 — "live-map delivery tracking" named deferred |
| VF-CUS-011 | View and book farm visits/stays | P1 | Deferred | S1 — "farm-visit booking" named deferred |
| VF-CUS-012 | Receive operational notifications | P0 | Deferred | S1 — "notifications" named deferred |
| VF-CUS-013 | View history, invoice and status | P0 | Partial | S5 — Founder decision (2026-09-18): invoice-amount dependency on deferred pricing |
| VF-CUS-014 | Create and track support tickets | P1 | Deferred | S1 — "support tickets" named deferred |

### Farmer App (10 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-FRM-001 | View assigned farm dashboard | P0 | Full | S4 default — note: "Full — all items in scope" |
| VF-FRM-002 | Add/update livestock or batch records | P0 | Full | S4 default — note: "Full — all items in scope" |
| VF-FRM-003 | Record animal health events | P0 | Full | S4 default — note: "Full — all items in scope" |
| VF-FRM-004 | Record vaccination schedule/status | P0 | Full | S4 default — note: "Full — all items in scope" |
| VF-FRM-005 | Record feed consumption | P0 | Full | S4 default — note: "Full — all items in scope" |
| VF-FRM-006 | Update production and availability | P0 | Full | S4 default — note: "Full — all items in scope" |
| VF-FRM-007 | Record mortality and reason | P0 | Full | S4 default — note: "Full — all items in scope" |
| VF-FRM-008 | View farm-linked demand/orders | P0 | Full | S4 default — note: "Full — all items in scope" |
| VF-FRM-009 | View settlement and earnings | P0 | Full | S4 default — note: "Full — all items in scope" |
| VF-FRM-010 | Receive farm/order alerts | P0 | Full | S4 default — note: "Full — all items in scope" |

### Cutting Center (9 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-CC-001 | Receive processing queue | P0 | Full | S4 default |
| VF-CC-002 | Create processing batch | P0 | Full | S4 default |
| VF-CC-003 | Record actual processing weight | P0 | Full | S4 default |
| VF-CC-004 | Update processing status | P0 | Full | S4 default |
| VF-CC-005 | Record package details | P0 | Full | S4 default |
| VF-CC-006 | Generate and link QR to package | P0 | Full | S4 default |
| VF-CC-007 | Record storage location/status | P0 | Full | S4 default |
| VF-CC-008 | Mark package dispatched | P0 | Full | S4 default |
| VF-CC-009 | Link camera/time to processing batch | P0 | Deferred | S1 — "Camera-event linkage (VF-CC-009) deferred with live CCTV" |

### Delivery (8 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-DLV-001 | Delivery partner login | P0 | Full | S4 default |
| VF-DLV-002 | View assigned deliveries | P0 | Full | S4 default |
| VF-DLV-003 | Display route and stops | P0 | Deferred | S1 — "Live GPS routing/tracking (VF-DLV-003, VF-DLV-005) deferred — MVP uses manual driver status updates" |
| VF-DLV-004 | Confirm pickup from center | P0 | Full | S1 — manual driver status update in scope |
| VF-DLV-005 | Share active delivery location | P0 | Deferred | S1 — "Live GPS routing/tracking (VF-DLV-003, VF-DLV-005) deferred — MVP uses manual driver status updates" |
| VF-DLV-006 | Verify customer delivery OTP | P0 | Full | S4 default — manual delivery flow |
| VF-DLV-007 | Capture proof of delivery | P0 | Full | S4 default — manual delivery flow |
| VF-DLV-008 | Record failed delivery reason | P0 | Full | S4 default — manual delivery flow |

### Admin (10 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-ADM-001 | View operational KPI dashboard | P0 | Full | S4 default |
| VF-ADM-002 | Manage users and roles | P0 | Full | S4 default |
| VF-ADM-003 | Onboard and manage partner farms | P0 | Full | S4 default |
| VF-ADM-004 | Manage catalogue, pricing, availability | P0 | Full | S4 default |
| VF-ADM-005 | Configure plans and entitlements | P0 | Full | S4 default |
| VF-ADM-006 | Monitor and manage order exceptions | P0 | Full | S4 default |
| VF-ADM-007 | Manage cameras and access permissions | P0 | Partial | S2/S3 — camera-management software layer built; live camera hardware pending → reduced delivery |
| VF-ADM-008 | View revenue, commission and settlements | P0 | Deferred | S1 — "Finance/settlement engine ... deferred" |
| VF-ADM-009 | Export operational reports | P1 | Deferred | S1 — "reports export (P1) deferred" |
| VF-ADM-010 | View admin activity/audit logs | P0 | Deferred | S1 — "audit-log view deferred" |

### CCTV (7 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-CCTV-001 | Register IP camera with unique ID | P0 | Full | S2 — software layer ("registry") built |
| VF-CCTV-002 | Provide authorized live video | P0 | Full | S1 — "demoed on a simulated/test video feed" per CCTV note; software layer in scope |
| VF-CCTV-003 | Restrict camera by role/farm/plan | P0 | Full | S2 — software layer ("access control") built |
| VF-CCTV-004 | Show camera online/offline status | P0 | Full | S2 — software layer ("health") built |
| VF-CCTV-005 | Link camera/time window to batch | P0 | Full | S2 — software layer ("event-linkage") built |
| VF-CCTV-006 | Configure retention and recording policy | P1 | Deferred | S1 — "Recording/retention policy (P1) deferred" |
| VF-CCTV-007 | Prevent direct unauthorized camera access | P0 | Full | S2 — software layer ("security tokens") built |

### Wallet (6 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-WAL-001 | Display current balance | P0 | Full | S4 default |
| VF-WAL-002 | Add funds through payment gateway | P0 | Full | S4 default — M1 wallet top-up; built against sandbox gateway |
| VF-WAL-003 | Deduct booking amount | P0 | Full | S4 default — core ledger debit |
| VF-WAL-004 | Process eligible refunds | P0 | Partial | S2 — refund rules + gateway TBD → reduced implementation in MVP |
| VF-WAL-005 | Show transaction history | P0 | Full | S4 default |
| VF-WAL-006 | Admin adjustment with reason/audit | P0 | Deferred | S1 — "Admin manual adjustment deferred" |

### Orders (8 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-ORD-001 | Check inventory before booking | P0 | Full | S4 default |
| VF-ORD-002 | Create and modify cart | P0 | Full | S4 default |
| VF-ORD-003 | Enforce booking cutoff rules | P0 | Partial | S2 — cutoff enforced manually in MVP; full rules engine reduced |
| VF-ORD-004 | Calculate product, processing, delivery, discount | P0 | Deferred | S1 — "Full multi-party settlement pricing ... deferred" |
| VF-ORD-005 | Authorize payment/wallet deduction | P0 | Partial | S2 — payment gateway TBD → reduced |
| VF-ORD-006 | Create processing and delivery tasks | P0 | Deferred | S1 — "fulfilment-task auto-generation deferred" |
| VF-ORD-007 | Apply cancellation/refund rules | P0 | Partial | S2 — refund gateway TBD → reduced |
| VF-ORD-008 | Maintain immutable order event history | P0 | Full | S4 default — core audit/ledger |

### Database (10 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-DB-001 | User master and role relationships | P0 | Full | S4 default |
| VF-DB-002 | Family/member/ownership relationships | P0 | Partial | S2 — "Family ... schemas reduced or deferred" |
| VF-DB-003 | Farm master and partner data | P0 | Full | S4 default |
| VF-DB-004 | Animal/batch inventory records | P0 | Partial | S2 — "livestock-detail ... reduced or deferred" |
| VF-DB-005 | Catalogue and price versions | P0 | Deferred | S5 — Founder decision (2026-09-18): catalogue/price-versioning tied to deferred multi-party settlement engine (VF-ORD-004) |
| VF-DB-006 | Order header/line/event data | P0 | Full | S4 default |
| VF-DB-007 | Ledger-based wallet transactions | P0 | Full | S4 default |
| VF-DB-008 | Camera registry and entitlements | P0 | Partial | S2 — "camera schemas reduced or deferred" |
| VF-DB-009 | Farm-processing-package-delivery links | P0 | Full | S4 default — trace identity chain core to M1 |
| VF-DB-010 | Security and business audit logs | P0 | Full | S4 default — audit records core |

> **Note (S5, 2026-09-18):** the remaining 2 signed-Deferred items are **not assigned** —
> Founder decision to accept the resulting favorable-to-client scope variance rather than
> force a conflicting pick against the already-committed VF-06a/VF-06b Full specs.

### APIs (12 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-API-001 | POST /auth/otp/request | P0 | Full | S4 default |
| VF-API-002 | POST /auth/otp/verify | P0 | Full | S4 default |
| VF-API-003 | GET /farms/{id} | P0 | Full | S4 default |
| VF-API-004 | GET /products | P0 | Full | S4 default |
| VF-API-005 | POST /orders | P0 | Full | S4 default |
| VF-API-006 | GET /orders/{id} | P0 | Full | S4 default |
| VF-API-007 | GET /wallet/balance | P0 | Full | S4 default |
| VF-API-008 | POST /wallet/topup | P0 | Partial | S2 — payment gateway TBD → reduced |
| VF-API-009 | GET /cameras/{id}/stream-token | P0 | Deferred | S1 — "CCTV stream-token ... endpoints deferred" |
| VF-API-010 | GET /trace/{qr} | P0 | Deferred | S1 — "trace-QR ... endpoints deferred" |
| VF-API-011 | POST /deliveries/{id}/status | P0 | Deferred | S1 — "delivery-status ... endpoints deferred" |
| VF-API-012 | POST /notifications/send | P1 | Deferred | S1 — "notification (P1) endpoints deferred" |

### Integrations (8 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-INT-001 | OTP authentication provider | P0 | Full | S4 default — core auth |
| VF-INT-002 | Indian payment gateway | P0 | Full | S4 default — gateway adapter built against sandbox; live onboarding Phase 2 |
| VF-INT-003 | Geocoding/routing/maps | P0 | Deferred | S1 — "Maps ... deferred" |
| VF-INT-004 | Push notifications | P0 | Deferred | S1 — "push ... deferred" |
| VF-INT-005 | Transactional SMS | P1 | Deferred | S1 — "SMS (P1) ... deferred" |
| VF-INT-006 | Transactional WhatsApp | P1 | Deferred | S1 — "WhatsApp (P1) ... deferred" |
| VF-INT-007 | IP camera RTSP/WebRTC streaming | P0 | Deferred | S1 — "live CCTV streaming deferred" |
| VF-INT-008 | Cloud object storage | P0 | Partial | S2 — cloud storage reduced to local-first media/file storage for MVP; live cloud provisioning Phase 2 |

### Testing (10 items)

| Item | Requirement | Pri | Disposition | Basis |
|---|---|---|---|---|
| VF-TST-001 | Test authentication flows | P0 | Partial | S2 — auth flows tested as part of core build; dedicated QA cycle reduced |
| VF-TST-002 | Test customer booking through delivery | P0 | Deferred | S1 — "E2E full-lifecycle ... testing deferred" |
| VF-TST-003 | Test credit/debit/refund/ledger integrity | P0 | Partial | S2 — wallet ledger core; refund-path tests reduced with gateway TBD |
| VF-TST-004 | Test authorization and live stream | P0 | Deferred | S3 — live stream gated on CCTV hardware |
| VF-TST-005 | Test QR farm-to-delivery chain | P0 | Deferred | S1/S3 — trace-QR API deferred |
| VF-TST-006 | Test GPS/OTP/POD/failure | P0 | Deferred | S3 — live GPS delivery deferred |
| VF-TST-007 | Test role and API authorization | P0 | Partial | S2 — authorization tested for built scope; reduced matrix |
| VF-TST-008 | Load test critical APIs | P0 | Deferred | S1 — "load/performance ... testing deferred" |
| VF-TST-009 | Test Android/iOS/device matrix | P0 | Deferred | S1 — "mobile-device-matrix testing deferred (moot until native app exists)" |
| VF-TST-010 | Business owner acceptance testing | P0 | Full | S1 — UAT sign-off is the M2 acceptance gate |

### Accepted Variances (Founder decision, not force-fit)

- **Database (derived 6 F / 3 P / 1 D vs signed 4 F / 3 P / 3 D).** VF-DB-005 assigned Deferred
  via S5 (Founder decision, 2026-09-18). The remaining **2 signed-Deferred items are not
  assigned** — the Founder accepted the favorable-to-client scope variance (2 extra Full items)
  rather than force a pick against the already-committed VF-06a/VF-06b Full specs. Residual
  variance is recorded here, not hidden.

### Derivation Integrity

- Every requirement string above is verbatim from the `Requirement` column (C) of the source register xlsx (Master Index + 12 module sheets); priorities are verbatim from column E.
- All 112 items are assigned exactly one disposition. Module checksums against signed Scope-by-Module counts are shown in the table above; the one residual deviation (Database) is recorded as an Accepted Variance by Founder decision, not force-fit.
- This section is an amendment to a living record (frontmatter now v1.2). It does not alter any signed count in [[V-Farm-Engagement-Terms-v1.0]].

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-16 | Initial ingest record. Transcription of SRS §3 19-step workflow, §6 business rules, and Master-Index module count table (12 modules / 112 requirements: P0 105, P1 7, P2 0) from the V-FARM source binaries. | Anand Ganesan (Founder & MD) |
| v1.1 | 2026-09-18 | Appended § Item-Level Register (Derived): transparent per-item Full/Partial/Deferred disposition for all 112 register items, derived from signed module-level scope ([[V-Farm-Engagement-Terms-v1.0]]) + Decision-Log [[D-2026-09-16-va5-investment-vfarm-engagement]] exclusion criteria — not itself signed scope. Checksummed per module vs signed F/P/D counts → 2 modules flagged [UNRECONCILED] (Customer App: 2 Partial unnamed; Database: 3 Deferred unnamed), not force-fit. Frontmatter-only version bump v1.0→v1.1, filename unchanged. | Anand Ganesan (Founder & MD) |
| v1.2 | 2026-09-18 | [UNRECONCILED] flags resolved by Founder decision (S5, new fifth derivation signal). Customer App: VF-CUS-005/VF-CUS-013 → Partial → Match (5F/2P/7D). Database: VF-DB-005 → Deferred; remaining 2 signed-Deferred unassigned → Accepted variance 6F/3P/1D vs 4F/3P/3D signed (favorable-to-client, 2 extra Full), not force-fit. [UNRECONCILED] section replaced by Accepted Variances. Frontmatter-only version bump v1.1→v1.2, filename unchanged. | Anand Ganesan (Founder & MD) |