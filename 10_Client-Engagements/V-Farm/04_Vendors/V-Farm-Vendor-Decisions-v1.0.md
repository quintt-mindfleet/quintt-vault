---
title: "V-Farm — Vendor & External Service Decisions"
type: vertical-kb
status: living
version: v1.0
last_updated: 2026-09-18
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[V-Farm-Module-Specs-Persona-Surface-v1.0]]"
  - "[[V-Farm-System-Architecture-v1.0]]"
  - "[[V-Farm-PMO-and-Master-Index-v1.0]]"
vault_path: "Quintuple-KB/10_Client-Engagements/V-Farm/04_Vendors/V-Farm-Vendor-Decisions-v1.0.md"
tags: [v-farm, vendors, integrations, procurement]
---

# V-Farm — Vendor & External Service Decisions

> Single register of every external service V-Farm depends on. Two states:
> **Decided** (Founder-preferred, ready to build against once account exists)
> and **Pending consent** (either vendor account creation or client sign-off
> still required before it's final). Nothing here is live infrastructure —
> this tracks the decision, not the integration.

---

## §1 — Tier 1: Deployment-blocking

| Service | Decision | Status | Note |
|---|---|---|---|
| Managed Postgres | **Supabase** | Pending consent — vendor account/billing setup required. Recommended to client. | Staging DB target once created. |
| App hosting | **Fly.io** | Pending consent — vendor account/billing setup required. | Runs Fastify backend; frontend build served from same or a paired static host. |

## §2 — Tier 2: Named in signed scope (VF-INT-001/002)

| Service | Decision | Status | Note |
|---|---|---|---|
| OTP / SMS-auth (VF-INT-001) | **MSG91** | Decided | DLT registration lead time not yet started — flag before assuming live-OTP readiness on any date. |
| Payment gateway (VF-INT-002) | **Razorpay** | Decided | Sandbox tier sufficient for current MVP scope (Full-but-sandbox per VF-06b §8). Live merchant KYC is VA5's own dependency (their entity, their bank account), not ours to set up. |

## §3 — Tier 3: Deferred to Phase 2, decisions locked in early

| Service | Decision | Status | Note |
|---|---|---|---|
| Transactional SMS (VF-INT-005) | **MSG91** | Decided | Same vendor as OTP — likely one integration, not two. |
| WhatsApp Business API (VF-INT-006) | **WATI** | Decided | |
| Push notifications (VF-INT-004) | **Firebase Cloud Messaging** | Decided | |
| Maps / geocoding / routing (VF-INT-003) | **OSRM** | Decided | Reuses the routing engine already running for Distributor-OS — genuine `iaags-core`-style infrastructure reuse, not a new vendor relationship. |
| Cloud object storage (production version of VF-INT-008) | **Cloudflare (R2)** | Decided | Local-first storage remains the MVP approach per VF-INT-008 Partial; this is the production target once that's revisited. |

## §4 — Live camera streaming (VF-INT-007) — open, client-dependent

**Not a vendor-selection decision** — this is a hybrid hardware-ownership model requiring client input, distinct from every other row above.

Per client communication (2026-09-18): VA5 will provide CCTV hardware for some farms; the remaining target-audience farms are expected to use their own existing cameras.

**Architecture implication, not yet resolved:** the current `cctv_registry` schema (`V-Farm` `cctv-access` module) assumes camera registration without an ownership/procurement-source field. A hybrid model — some client-provided, some farmer-owned — likely needs an ownership/source attribute on `cctv_registry` if VF-INT-007 is ever built out beyond the software access-control layer. **Flagged for design revisit when VF-INT-007 moves from Deferred to active scope — not a current build blocker**, since the MVP's simulated-feed approach doesn't distinguish camera provenance today.

No vendor named — genuinely blocked on client procurement decisions, not a research task.

---

## §5 — Status Legend

- **Decided** — Founder preference set; safe to build integration code against once the item leaves Deferred status.
- **Pending consent** — requires vendor account creation/billing setup (Tier 1) before anything can actually connect to it.
- **Client-dependent** — blocked on VA5's own decisions, not ours to resolve.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-18 | Initial vendor register. Tier 1 (Supabase, Fly.io) pending consent; Tier 2 (MSG91, Razorpay) decided per signed scope; Tier 3 (MSG91, WATI, Firebase, OSRM, Cloudflare R2) decided for Deferred items; VF-INT-007 flagged as client-dependent hybrid hardware model, not a vendor decision, with a noted schema implication for future design work. | Anand Ganesan (Founder & MD) |
