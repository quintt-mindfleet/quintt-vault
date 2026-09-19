---
title: "V-Farm — IP Boundary Spec"
type: vertical-kb
status: living
version: v1.0
last_updated: 2026-09-18
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, legalpod]
related:
  - "[[V-Farm-ADR-001-Core-Reuse-Strategy-v1.0]]"
  - "[[V-Farm-PMO-and-Master-Index-v1.0]]"
  - "[[V-Farm-Engagement-Terms-v1.0]]"
vault_path: "Quintuple-KB/10_Client-Engagements/V-Farm/02_Architecture/V-Farm-IP-Boundary-Spec-v1.0.md"
tags: [v-farm, ip-boundary, iaags-core, legal, architecture]
---

# V-Farm — IP Boundary Spec

> Formalizes the code-level boundary between Quintuple's IP and VA5's licensed
> deliverable, implementing ADR-001's decision and the signed MSA's Clause 7
> at the repository level. This document is the operational reference; the MSA
> is the legal authority. Where they conflict, the MSA governs and this document
> is corrected to match.

---

## §1 — Legal Basis

Per the signed MSA (Effective Date 2026-09-16):

- **Clause 7.2** — Platform Architecture (defined 1.4: "the reusable software
  architecture, frameworks, data models, and components developed by Service
  Provider... excluding Client Data and Client Materials"), including without
  limitation the entitlement/membership engine, wallet-ledger engine,
  order-management engine, and traceability data-model components, is Quintuple's
  exclusive IP.
- **Clause 7.3** — VA5 receives a non-exclusive, royalty-free, perpetual license
  to use this architecture *as incorporated into the Deliverables*, for its own
  internal operation of the Platform. VA5 may not extract, reverse-engineer,
  sublicense, or independently exploit it.
- **Clause 7.1** — Client Materials (the SRS, business data, domain-specific
  documentation VA5 supplied) remain VA5's exclusive IP.
- **Clause 7.4** — Quintuple retains the right to reuse, adapt, and license the
  Platform Architecture to other clients and engagements.

## §2 — `iaags-core` Module Inventory (Quintuple IP, Clause 7.2)

Zero V-FARM-specific domain logic. Each module is generic enough to serve a future
second consumer without modification.

| Module | Function | Origin |
|---|---|---|
| `entitlement` | Membership tier definition, activation, entitlement-check logic | New — generalized during this engagement |
| `wallet-ledger` | Prepaid balance, ledger entries, balance adjustment | Adapted from Distributor-OS's wallet/settlement engine |
| `order-management` | Order lifecycle state machine (create → reserve → confirm → fulfil → settle) | Adapted from Distributor-OS's order-management engine |
| `traceability` | Generic package-ID/QR/chain-of-custody data model | New — generalized from V-FARM's SRS, kept domain-agnostic |
| `governance` | Audit-log middleware, RLS scaffolding, decision-logging hooks | Adapted from Distributor-OS's Layer 8 governance/audit implementation |

## §3 — `vfarm-app` Module Inventory (Licensed Deliverable, Clause 7.3)

Everything specific to V-FARM's domain (livestock, farms, cutting centers) and
everything driven directly by VA5's SRS/Schedule A.

| Module | Function | Schedule A Module(s) |
|---|---|---|
| `vfarm-schema` | Livestock/farm/family/batch domain model | Database (partial) |
| `customer-app` | Registration, KYC, membership selection, wallet top-up, order placement, CCTV view | Customer App |
| `farmer-app` | Farm production, health/quarantine status entry, batch allocation | Farmer App |
| `cutting-center-app` | Batch verification, processing, weighing, QC, package/QR generation | Cutting Center |
| `delivery-app` | Manual driver status updates, delivery assignment | Delivery |
| `admin-console` | V-FARM-specific admin views (family accounts, farm allocation, settlement view) | Admin |
| `cctv-access` | Access-control layer, security tokens, simulated/test feed integration | CCTV |

`vfarm-app` **consumes** `iaags-core` via package interface (function/class calls
across a defined module boundary) — it does not duplicate `iaags-core`'s logic,
and `iaags-core` contains no import or reference back into `vfarm-app`. This
one-directional dependency is what makes §5's unplug scenario mechanically possible.

## §4 — Repository Structure & Licensing

v-farm/ (local workspace; GitHub push per V-Farm-System-Architecture-v1.0)
├── iaags-core/
│ ├── entitlement/ wallet-ledger/ order-management/ traceability/ governance/
│ └── LICENSE.md ← states: "Quintuple Technology Pvt Ltd exclusive IP,
│ licensed to VA5 Construction Pvt Ltd under MSA
│ dated 2026-09-16, Clause 7.2–7.4. Non-extractable,
│ non-sublicensable per Clause 7.3."
├── vfarm-app/
│ ├── vfarm-schema/ customer-app/ farmer-app/ cutting-center-app/
│ │ delivery-app/ admin-console/ cctv-access/
│ └── LICENSE.md ← states: "Delivered to VA5 Construction Pvt Ltd
│ under MSA dated 2026-09-16, Schedule A. Consumes
│ iaags-core under its own separate license terms
│ — see iaags-core/LICENSE.md."
└── README.md ← states this boundary explicitly, points to this
document, for any future reader (including a
future Quintuple engineer who isn't in this
conversation)

## §5 — The "Unplug" Scenario, Precisely Stated

If VA5 ever asserts they only want what their SRS specified: the correct response
is **not** "we remove `iaags-core` and hand VA5 the rest" — Clause 7.3 already
prevents VA5 from independently exploiting `iaags-core` regardless of delivery
packaging, so there is no scenario where VA5 gains standalone access to it.

What this boundary actually enables operationally: because `vfarm-app` depends on
`iaags-core` through a defined interface rather than inline logic, Quintuple can
answer a scope dispute quickly and defensibly — "here is exactly what Schedule A
asked for (`vfarm-app`) and here is the separately-licensed platform capability
that powers it (`iaags-core`)" — without needing code archaeology to draw that
line under time pressure. The clean separation is a **speed-and-defensibility**
tool for Quintuple, not an extraction mechanism for VA5.

## §6 — Deviations / Open Items

None at authoring. If `vfarm-app` code ever needs to reach back into `iaags-core`
internals (bypassing the module interface) to hit a deadline, that is a boundary
violation and must be logged here, not silently merged.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-18 | Initial spec. Module inventories for both packages, repo structure, license file content, unplug-scenario clarified against MSA Clause 7.3 (not an extraction mechanism). | masterpod, Founder-approved |