---
title: "V-Farm — System Architecture"
type: vertical-kb
status: living
version: v1.0
last_updated: 2026-09-18
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[V-Farm-ADR-001-Core-Reuse-Strategy-v1.0]]"
  - "[[V-Farm-IP-Boundary-Spec-v1.0]]"
  - "[[V-Farm-Data-Model-v1.0]]"
  - "[[V-Farm-PMO-and-Master-Index-v1.0]]"
  - "[[8-Layer-Architecture]]"
vault_path: "Quintuple-KB/10_Client-Engagements/V-Farm/02_Architecture/V-Farm-System-Architecture-v1.0.md"
tags: [v-farm, system-architecture, topology, iaags-core, 8-layer]
---

# V-Farm — System Architecture

> Integrator document. Composes VF-02 (ADR-001), VF-03 (IP Boundary), VF-04
> (Data Model) into one topology. Introduces no new architectural decisions —
> where this document appears to decide something not already settled upstream,
> that is a drafting error, not a new authority for this document to hold.

---

## §1 — Intent & Scope

**In scope:** repo topology, request flow, local-dev → GitHub → staging path,
8-Layer mapping, component inventory with status.

**Not in scope:** field-level schema (VF-04 §6, deferred to build time), per-module
build specs (VF-06), commercial terms (`V-Farm-Engagement-Terms-v1.0`).

**Deployment context (stated once, governs everything below):** local-first
development and testing per Founder instruction — no cloud dependency until
functionally complete locally. First GitHub push occurs at M1 readiness, not
before. First staging deploy follows the push. This is a deliberate departure
from Distributor-OS/Academy's continuous-cloud-dev pattern, appropriate to a
solo, single-client, 45–60 day build with no team to coordinate against.

## §2 — Repository Topology

One local monorepo (per VF-03 §4), two packages, one direction of dependency:

```
v-farm/
├── iaags-core/ (Quintuple IP — VF-03 §2)
└── vfarm-app/ (VA5-licensed deliverable — VF-03 §3, consumes iaags-core)
```

No separate `iaags-core` repo at this stage. Split-out is deferred to the trigger
condition already stated in ADR-001 §2 — a second real consumer.

## §3 — System Diagram

```mermaid
flowchart TB
    subgraph Client["vfarm-app — VA5 Deliverable"]
        CustApp[Customer App]
        FarmApp[Farmer App]
        CutApp[Cutting Center App]
        DelApp[Delivery App]
        Admin[Admin Console]
        CCTV[CCTV Access Layer]
    end

    subgraph Core["iaags-core — Quintuple IP"]
        Ent[Entitlement]
        Wallet[Wallet Ledger]
        Orders[Order Management]
        Trace[Traceability]
        Gov[Governance / Audit Log]
    end

    DB[(Postgres — single instance,<br/>RLS-compatible schema)]

    CustApp --> Ent
    CustApp --> Wallet
    CustApp --> Orders
    FarmApp --> Orders
    CutApp --> Orders
    CutApp --> Trace
    DelApp --> Orders
    Admin --> Orders
    Admin --> Wallet
    CCTV --> CustApp

    Ent --> DB
    Wallet --> DB
    Orders --> DB
    Trace --> DB
    Gov -.audit write.-> DB
    Ent -.audit write.-> Gov
    Wallet -.audit write.-> Gov
    Orders -.audit write.-> Gov
```

Every state-changing call into `iaags-core` writes to `Gov` (audit log) as a
side effect, not an optional add-on — this is the Layer 8 requirement made
structural, per VF-04 §4.

## §4 — 8-Layer Mapping

| Layer | V-Farm instantiation | Governing doc |
|---|---|---|
| 1 — Infrastructure | Local dev machine → single-instance Postgres on staging (no multi-region, no HA — appropriate to single-tenant scale) | This doc |
| 2 — Data | VF-04's two-schema model | [[V-Farm-Data-Model-v1.0]] |
| 3 — Intelligence | Not applicable — V-Farm's MVP scope (Schedule A) contains no LLM/AI component. Flagged explicitly so its absence isn't mistaken for an oversight. | This doc |
| 4 — Perception | Customer/Farmer/CuttingCenter app inputs (registration, batch status, QC entries) | VF-06 (module specs, planned) |
| 5 — Reasoning | Order lifecycle state-machine logic in `order-management` | [[V-Farm-IP-Boundary-Spec-v1.0]] §2 |
| 6 — Execution | Order confirmation, wallet debit, package/QR generation | [[V-Farm-IP-Boundary-Spec-v1.0]] §2 |
| 7 — Coordination | Not applicable — single-agent, no persona mesh, no multi-agent orchestration in scope | This doc |
| 8 — Governance | `governance` module — audit log, RLS-compatible schema | [[V-Farm-Data-Model-v1.0]] §4 |

Layers 3 and 7 are honestly marked not-applicable rather than force-fit — consistent
with Academy's own FLAG-COORD precedent of naming an absence rather than papering over it.

## §5 — Component Inventory

| Component | Package | Status | Spec |
|---|---|---|---|
| Entitlement | iaags-core | Designed (VF-03/VF-04) | VF-06 pending |
| Wallet Ledger | iaags-core | Designed | VF-06 pending |
| Order Management | iaags-core | Designed | VF-06 pending |
| Traceability | iaags-core | Designed | VF-06 pending |
| Governance/Audit | iaags-core | Designed | VF-06 pending |
| vfarm-schema | vfarm-app | Designed | VF-06 pending |
| Customer/Farmer/CuttingCenter/Delivery Apps | vfarm-app | Not started | VF-06 pending |
| Admin Console | vfarm-app | Not started | VF-06 pending |
| CCTV Access | vfarm-app | Not started | VF-06 pending |

Every row's actual build status moves in VF-07 (Execution Register), not here —
this table freezes design status only, per Phase 0 discipline.

## §6 — Request Lifecycle (representative — order placement)

1. Customer places order (`vfarm-app.customer-app`)
2. Entitlement check (`iaags-core.entitlement`) — reject if inactive
3. Wallet balance check (`iaags-core.wallet-ledger`)
4. Order created, status `pending` (`iaags-core.order-management`)
5. Farm/batch allocation (`vfarm-app.farmer-app` ↔ `iaags-core.orders` FK)
6. Cutting center processing → traceability package created (`iaags-core.traceability`)
7. Delivery assignment, manual status updates (`vfarm-app.delivery-app`)
8. Settlement, wallet debit (`iaags-core.wallet-ledger`)
9. Every step 2–8 writes to `iaags-core.governance` (audit log)

Matches the 19-step SRS workflow (`V-Farm-SRS-Ingest-Record-v1.0`) at the level
this document operates — full step-by-step detail lives in VF-06.

## §7 — Local → GitHub → Staging Path

| Stage | Trigger | Scope |
|---|---|---|
| Local dev | Immediate | Both packages, workspace-linked, no cloud dependency |
| First GitHub push | M1 functional demo readiness (registration → membership → order → wallet → status flow working locally) | Full monorepo, `iaags-core/LICENSE.md` and `vfarm-app/LICENSE.md` present from first push, not added later |
| Staging deploy | Immediately following first push | Both packages deployed together (monorepo, single deploy unit at this scale) |
| M2 / UAT | Per `V-Farm-Engagement-Terms-v1.0` Acceptance Window | Staging environment, VA5 designated reviewer |

## §8 — Deviations

None from VF-02/VF-03/VF-04. Layers 3 and 7 marked not-applicable (§4) is a
documentation honesty choice, not a deviation from any locked decision.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-18 | Initial system architecture. Composes ADR-001/IP-Boundary/Data-Model into topology, 8-layer mapping (Layers 3/7 marked N/A), component inventory, request lifecycle, local→GitHub→staging path. | masterpod, Founder-approved |