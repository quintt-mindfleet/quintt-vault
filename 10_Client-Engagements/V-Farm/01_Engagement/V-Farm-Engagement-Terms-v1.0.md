---
title: V-Farm Engagement Terms
type: vertical-kb
status: living
version: v1.0
last_updated: 2026-09-16
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - masterpod
  - cfopod
  - legalpod
related:
  - "[[D-2026-09-16-va5-investment-vfarm-engagement]]"
  - "[[V-Farm-SRS-Ingest-Record-v1.0]]"
vault_path: Quintuple-KB/10_Client-Engagements/V-Farm/01_Engagement/V-Farm-Engagement-Terms-v1.0.md
tags: [v-farm, engagement, mvp, msa, scope]
---

# V-Farm Engagement Terms

## Commercial Terms

| Term | Value |
|---|---|
| Total engagement fee | ₹15,00,000 |
| Advance (on signing) | ₹5,00,000 |
| Balance | ₹10,00,000 — milestone-linked |
| Timeline | 45–60 days from signing / advance receipt |
| Platform | Web-browser only. No native mobile app. |

## Milestones

| Milestone | Trigger | Amount |
|---|---|---|
| M1 — Mid-build functional demo | Core workflow (registration → membership → order → wallet → farmer/cutting-center/delivery status flow) running on staging | ₹5,00,000 |
| M2 — MVP acceptance | Full scope below live on staging, UAT sign-off by V-FARM's designated reviewer | ₹5,00,000 |

## MVP Scope — Coverage Summary

Against the 112-item requirement register (`[[V-Farm-SRS-Ingest-Record-v1.0]]`):

| Status | Count | % |
|---|---|---|
| Full delivery | 62 | 55% |
| Partial delivery (reduced scope) | 15 | 13% |
| Deferred to Phase 2 | 35 | 31% |
| **Total touched (Full + Partial)** | **77** | **69%** |

## Scope by Module

| Module | Full | Partial | Deferred | Notes |
|---|---|---|---|---|
| Customer App | 5 | 2 | 7 | Family accounts, live-map delivery tracking, customer-facing traceability view, notifications, farm-visit booking, support tickets deferred |
| Farmer App | 10 | 0 | 0 | Full — all items in scope |
| Cutting Center | 8 | 0 | 1 | Camera-event linkage (VF-CC-009) deferred with live CCTV |
| Delivery | 6 | 0 | 2 | Live GPS routing/tracking (VF-DLV-003, VF-DLV-005) deferred — MVP uses manual driver status updates (pickup/out-for-delivery/delivered) |
| Admin | 6 | 1 | 3 | Finance/settlement engine, reports export (P1), audit-log view deferred |
| CCTV | 6 | 0 | 1 | Software layer (registry, access control, health, event-linkage, security tokens) built. **Live-stream item demoed on a simulated/test video feed — real camera integration requires V-FARM to install and network physical cameras; wired in once hardware is live.** Recording/retention policy (P1) deferred |
| Wallet | 4 | 1 | 1 | Admin manual adjustment deferred |
| Orders | 3 | 3 | 2 | Full multi-party settlement pricing, fulfilment-task auto-generation deferred |
| Database | 4 | 3 | 3 | Family/livestock-detail/camera schemas reduced or deferred |
| APIs | 7 | 1 | 4 | CCTV stream-token, trace-QR, delivery-status, notification (P1) endpoints deferred |
| Integrations | 2 | 1 | 5 | Maps, push, SMS (P1), WhatsApp (P1), live CCTV streaming deferred |
| Testing | 1 | 3 | 6 | E2E full-lifecycle, load/performance, mobile-device-matrix testing deferred (moot until native app exists) |

Full per-item (VF-XXX-NNN) disposition available on request — cross-referenced against `[[V-Farm-SRS-Ingest-Record-v1.0]]`'s complete register.

## IP Clause

> All documents, specifications, business requirements, and domain data supplied by V-FARM remain V-FARM's exclusive intellectual property. All software architecture, reusable platform components, and technical implementation authored by Quintuple Technology in the course of this engagement — including but not limited to the entitlement, wallet-ledger, order-management, and traceability-data-model components — constitute Quintuple Technology's intellectual property, licensed to V-FARM for its own operational use under this engagement. This license does not transfer ownership of the underlying architecture.

## Warranty

15 days post-M2 acceptance for defect fixes at no additional cost, separate from new-feature requests.

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-16 | Initial engagement terms. MVP scope recomputed and corrected to 62 full / 15 partial / 35 deferred (77/112, 69% touched) against the full 112-item register — supersedes earlier conversational approximation of 74/112. | Anand Ganesan (Founder & MD) |