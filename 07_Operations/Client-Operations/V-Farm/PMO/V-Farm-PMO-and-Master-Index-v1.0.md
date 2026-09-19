---
title: "V-Farm — PMO & Master Index"
type: vertical-kb
status: living
version: v1.6
last_updated: 2026-09-19
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG) — sole approver"
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod]
governs: "The complete document register for the V-Farm client engagement — every architecture doc, ADR, spec, and execution log that exists or is owed, tracked by stage. Single entry point for build status."
related:
  - "[[V-Farm-Initiative-Blueprint-v1.1]]"
  - "[[V-Farm-Engagement-Terms-v1.0]]"
  - "[[V-Farm-SRS-Ingest-Record-v1.0]]"
  - "[[D-2026-09-16-va5-investment-vfarm-engagement]]"
vault_path: "Quintuple-KB/07_Operations/Client-Operations/V-Farm/PMO/V-Farm-PMO-and-Master-Index-v1.0.md"
tags: [v-farm, pmo, master-index, register, engineering]
---

# V-Farm — PMO & Master Index

> Control surface for the V-Farm engineering build. Single register of every document
> this engagement contains or owes, and the mechanism that keeps actual work aligned
> to plan. If this index and a registered document disagree on status, the document's
> own frontmatter is authoritative and this index is corrected to match.

---

## §1 — Charter & Scope Boundary

**What this is:** V-Farm is a custom client-services engagement for VA5 Construction
Pvt Ltd — a Master Services Agreement (signed 2026-09-16, ₹15L, 45–60 day term,
web-browser MVP). **It is not a MindFleet platform vertical** and is not governed by
`Vertical-Activation-Framework-v1.0`. This distinction is stated explicitly here to
avoid the category-confusion Academy Platform's own PMO index had to flag re: Edu-OS
(`Academy-Platform-PMO-and-Master-Index-v1.0` §6.1) — same mistake, avoided in advance.

**What this index tracks:** Architecture, ADRs, data model, and build-execution status
for the software deliverable only. Commercial terms are governed by
`V-Farm-Engagement-Terms-v1.0`; strategic rationale by `V-Farm-Initiative-Blueprint-v1.1`;
neither is duplicated here.

**Document count discipline:** This engagement is scoped to 9 documents total — right-sized
for a solo, 45–60 day, single-client build, deliberately smaller than the Distributor-OS/
Edu-OS/Academy corpora, which are platform-vertical-scale. No per-component specs,
observability docs, or runbooks are authored at this stage. If `iaags-core` (see §3, ADR-001)
gains a second real consumer, that is the trigger to backfill platform-scale documentation —
not before.

**Out of scope:** Investment/cap-table terms tied to this engagement — Strategy & Capital's lane.

---

## §2 — Definition of Terms

`Stage` ∈ `planned | draft | living | locked` — mirrors each document's own frontmatter
`status:` field, which is authoritative. A document is **build-ready** when it carries:
(1) a stated scope, (2) explicit decisions (not placeholders), (3) `living` or `locked`
status, (4) no open decision blocking downstream build.

---

## §3 — Master Register

| ID | Title | Track | Stage | Ref |
|---|---|---|---|---|
| VF-01 | PMO & Master Index (this doc) | PMO | living | this doc |
| VF-02 | ADR-001: Core Reuse Strategy | Architecture | living | [[V-Farm-ADR-001-Core-Reuse-Strategy-v1.0]] |
| VF-03 | IP Boundary Spec | Architecture | living | [[V-Farm-IP-Boundary-Spec-v1.0]] |
| VF-04 | Data Model | Architecture | living | [[V-Farm-Data-Model-v1.0]] |
| VF-05 | System Architecture | Architecture | living | [[V-Farm-System-Architecture-v1.0]] |
| VF-06a | Module Specs — Core Domain | Module-Specs | living | [[V-Farm-Module-Specs-Core-Domain-v1.0]] |
| VF-06b | Module Specs — Persona Surface & Integration | Module-Specs | living | [[V-Farm-Module-Specs-Persona-Surface-v1.0]] |
| VF-07 | Execution Register | PMO | living | [[V-Farm-Execution-Register-v1.0]] |
| VF-08 | Vendor & External Service Decisions | Vendors | living | [[V-Farm-Vendor-Decisions-v1.0]] |

**Dependency chain:** VF-03 and VF-04 depend on VF-02. VF-05 depends on VF-02–VF-04.
VF-06a (Core Domain) and VF-06b (Persona Surface & Integration) depend on VF-05 and the
existing `V-Farm-Engagement-Terms-v1.0` Schedule A (62 Full / 15 Partial / 35 Deferred
across 12 modules — not re-litigated, only extended where Schedule A doesn't already
specify build-level detail). VF-06b also reads the derived Item-Level Register in
`V-Farm-SRS-Ingest-Record-v1.0` for its per-item dispositions. VF-07 depends on VF-06a/VF-06b
and is the only document updated continuously once build starts. VF-08 (Vendor Decisions)
records the external-service choices behind VF-06b §7/§8 (VF-INT-001–008) and is referenced
by VF-06b's integration specs.

This sequence implements Phase 0 (Baseline & Freeze) and part of Phase 1 (Security Spine)
of `Vertical-Build-Methodology-v1.0` — no code is written until VF-02 through VF-05 lock.

---

## §4 — Open Items

None as of this index's authoring. VF-02 (ADR-001) is authored in this same packet.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-18 | Initial index. 7-document register established, right-sized against platform-vertical precedent. Scope boundary vs. platform-vertical status stated explicitly. | masterpod, Founder-approved |
| v1.1 | 2026-09-18 | VF-03, VF-04 stage bumped planned→living. Related: V-Farm-Initiative-Blueprint-v1.0 → v1.1 (renamed, Filter-4 corrected). | masterpod |
| v1.2 | 2026-09-18 | VF-06 split into VF-06a (Core Domain, authored) + VF-06b (Persona Surface & Integration, pending). VF-05 stage corrected planned→living (register self-correction per §1 — doc frontmatter authoritative). Document count 7→8 reflects split. Frontmatter-only bump, filename unchanged. | masterpod |
| v1.3 | 2026-09-18 | VF-06b stage bumped planned→living — all 8 design docs now living except VF-07 (Execution Register). Frontmatter-only bump, filename unchanged. | masterpod |
| v1.4 | 2026-09-18 | VF-06a §0 (Database disposition) and VF-06b §1 (Customer App Partial naming) build-blockers resolved by Founder decision, logged as S5 signals in `V-Farm-SRS-Ingest-Record v1.2` §Item-Level Register. Both spec docs bumped to v1.1 in the same authoring packet. Only remaining open item: Orders pricing-sequencing (VF-06a §3/§5 item 2). Frontmatter-only bump, filename unchanged. | masterpod |
| v1.5 | 2026-09-18 | Orders pricing-sequencing (last remaining open item) resolved by Founder decision — VF-06a/VF-06b bumped to v1.2. All 8 design documents (VF-01–VF-06b) now fully build-ready with zero open blockers. VF-07 (Execution Register) remains the only planned document, to be seeded on build start. Frontmatter-only bump, filename unchanged. | masterpod |
| v1.6 | 2026-09-18 | Added VF-08 — Vendor & External Service Decisions ([[V-Farm-Vendor-Decisions-v1.0]]) under 04_Vendors/. Records vendor choices behind VF-INT-001–008: Tier 1 pending consent (Supabase, Fly.io); Tier 2/Tier 3 decided (MSG91, Razorpay, WATI, Firebase, OSRM, Cloudflare R2); VF-INT-007 client-dependent. Added to dependency chain; document count 8→9. Frontmatter-only bump, filename unchanged. | masterpod || v1.6 | 2026-09-19 | VF-07 row flipped planned→living — V-Farm Execution Register ([[V-Farm-Execution-Register-v1.0]]) seeded, mirroring the Founders' signed SRS disposition table (112 items: 62 Full + 15 Partial + 35 Deferred; 77 in scope; ~74 Done; 3 not-started hw-gated; 5 open items w/ logged Founder dispositions). Build-phase **substantially complete** pending staging deploy (operational blocker, not an SRS item). Frontmatter-only bump (last_updated), version stays v1.6, filename unchanged. | masterpod |
