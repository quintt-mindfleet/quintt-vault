---
title: "Edu OS — PMO & Master Index"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-06-20
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod]
related:
  - "[[Edu-OS-Vault-Authoring-Protocol-v0.1]]"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/00_PMO/Edu-OS-PMO-and-Master-Index-v0.1.md
tags: [edu-os, pmo, index, register, vault-creation, governance]
---

# Edu OS — PMO & Master Index

> Control surface for Edu OS vault creation. The single register of every document the
> Edu OS vault must contain to be development-ready, and the mechanism that keeps actual
> work aligned to plan. If this index and a registered document disagree on status, the
> document's own frontmatter is authoritative and this index is corrected to match.

## §1 — Charter & Scope Boundary

**In scope (this project):** Author and lock the **complete** Edu OS vault to a
development-ready state — every domain fully specified so engineering can build with no
missing design.

**Out of scope (handled in a separate project):** Runway, the minister demo, GTM,
pricing, and commercial sequencing. These do not set priority or scope here.

**Single-source-of-truth rule:** The Edu OS vault is **self-contained**. A developer,
auditor, or due-diligence reviewer opens this one vertical and finds the whole technical
design. The MindFleet Academy Platform folder (`03_Verticals/03_MindFleet-Academy-Platform/`)
is **historical reference only**; its built design is **absorbed** into Edu OS documents
(restated, tagged `BUILT`), never cross-referenced to explain the go-forward system.

**Build-status discipline:** Academy is Phase-1-complete and is Edu OS **Persona 1's
substrate** — nothing more. Every Edu OS requirement is tagged: `BUILT` (exists in the
`academy-*` repos → refactor target) or `FRESH` (MVP requirement → build). Some Persona-1
requirements are themselves `FRESH` (Academy Phase 1 never built them).

**Sequencing principle:** Authoring order is **dependency-driven**, not runway-driven.
Completeness governs.

## §2 — Definition of Development-Ready

A domain is development-ready when it carries: (1) a functional spec, (2) a technical
design, (3) a data model + RLS design, (4) its contracts, (5) governing ADR(s) at
`locked`, (6) explicit `BUILT`/`FRESH` tagging, and (7) no open decision or unresolved
cross-reference blocking build.

The **vault** is development-ready when every MVP-scope register item is at `living` or
`locked`, the Drift Register (§7) is closed, and the Refactor Plan + Fresh-Build Guides
exist.

## §3 — Documentation Architecture (target tracks)

Tracks are the target structure for **new** documents and the logical classification for
existing ones. Existing documents are **not** relocated by this index; any migration is a
separate, deliberate, sequenced item (and locked documents are not moved without an
explicit decision).

| Track | Holds | "Complete" means |
|---|---|---|
| 00_PMO | This index, sequence, drift register | Control surface live |
| 01_Vision-and-Scope | Product definition, MVP Scope & Build-Status Map (5+1), forcing functions, glossary | The *what* is bounded |
| 02_Architecture | System architecture, 8-layer mapping, tenancy/role/authz, AI/RAG/tutor, data, governance | The *how* is coherent |
| 03_Specifications | Per-domain functional + technical specs (Persona 1 first; then 2–5 + Orchestrator) | Every behaviour specified |
| 04_Data-Model | Consolidated schema/ERD, RLS design, migration & live-DB drift-reconciliation plan | Buildable schema |
| 05_Contracts | API / service / governance contracts | Interfaces pinned |
| 06_Governance-and-Compliance | Data governance & fiduciary, DPDP/consent/guardian, audit & observability | Audit/DD-grade |
| 07_ADR | Architectural decision records | Decisions traceable |
| 08_Build-Guides | Refactor plan (BUILT→scope), fresh-build guides, env/config/deploy, build sequencing | Dev can start |

## §4 — Master Register

`Status` ∈ `planned | drafting | draft | living | locked`. `Coverage` = whether the doc
addresses `BUILT`, `FRESH`, or `BOTH`. `Ref` = canonical doc stem where it exists.

| ID | Title | Track | Coverage | Status | Ref / Location |
|---|---|---|---|---|---|
| R01 | PMO & Master Index | 00_PMO | — | living | this doc |
| R02 | Product Definition & Vision | 01 | — | planned | absorb intelligence-brief |
| R03 | MVP Scope & Build-Status Map (5+1) | 01 | BOTH | planned | — |
| R04 | Glossary / Canonical Terminology | 01 | — | planned | — |
| R05 | System Architecture | 02 | BOTH | planned | absorb Academy System-Arch |
| R06 | 8-Layer Architecture Mapping | 02 | — | planned | consolidate from brief §8 |
| R07 | Tenancy, Role & Authorization Model | 02 | BOTH | living | Edu-OS-ADR-P002 (in 03_ADR) |
| R08 | AI / RAG / Tutor Architecture | 02 | BOTH | planned | absorb Academy Tutor-Arch + ADR-P003 |
| R09 | Data Architecture | 02 | BOTH | planned | — |
| R10 | Governance Architecture (5-stage cycle) | 02 | BOTH | planned | absorb Academy |
| R11 | P1 — Assessment & Remediation | 03 | BOTH | draft | Edu-OS-SPEC-P001 (in 02_Specs) |
| R12 | P1 — Tutor / Retrieval / Corpus | 03 | BOTH | drafting | A4 (paused) |
| R13 | P1 — Learning Experience / Progression | 03 | BOTH | planned | — |
| R14 | P1 — Gamification / Viva / Capstone / Anti-piracy | 03 | BOTH | planned | — |
| R15 | P1 — Parent–Teacher Alerts | 03 | BOTH | planned | — |
| R16 | P2 — Faculty Operations Intelligence | 03 | FRESH | planned | — |
| R17 | P3 — Institutional Compliance Intelligence | 03 | FRESH | planned | — |
| R18 | P4 — Management Decision Intelligence | 03 | FRESH | planned | — |
| R19 | P5 — Admissions & Student Lifecycle | 03 | FRESH | planned | — |
| R20 | Master Orchestrator | 03 | FRESH | planned | — |
| R21 | Consolidated Schema & ERD | 04 | BOTH | planned | — |
| R22 | RLS Policy Design | 04 | BOTH | planned | — |
| R23 | Migration & Live-DB Drift-Reconciliation Plan | 04 | BUILT | planned | — |
| R24 | Contract Registry (Edu OS) | 05 | BOTH | planned | absorb Academy Contract-Registry |
| R25 | Data Governance & Fiduciary | 06 | BOTH | locked | Edu-OS-ADR-P001 (in 03_ADR) |
| R26 | DPDP / Consent / Minor-Guardian Design | 06 | FRESH | planned | — |
| R27 | Audit & Observability Design | 06 | BOTH | planned | — |
| R28 | Refactor Plan (BUILT inventory → scope) | 08 | BUILT | planned | from cross-repo audit |
| R29 | Fresh-Build Guides | 08 | FRESH | planned | — |
| R30 | Environment / Config / Deployment | 08 | BUILT | planned | absorb Academy infra |
| R31 | Build Sequencing | 08 | — | planned | — |

## §5 — Authoring Sequence (dependency-ordered)

1. **R01** PMO (this) — done.
2. **Foundation:** R03 Scope & Build-Status Map, R04 Glossary. Everything hangs off scope.
3. **Architecture spine:** R05, R09, R08, R10, R06 (R07 already living).
4. **Data layer:** R21, R22, R23.
5. **Contracts:** R24.
6. **Persona 1 complete:** R11 → living, R12 (A4 resumes here), R13, R14, R15.
7. **Personas 2–5 + Orchestrator:** R16–R20.
8. **Governance/compliance detail:** R26, R27 (R25 locked).
9. **Build guides:** R28, R29, R30, R31.

Within a tier, order is flexible. The Refactor Plan (R28) may be pulled earlier if a
spec needs the BUILT inventory to tag accurately.

## §6 — Status & Monitoring Protocol

- Each document moves `planned → drafting → draft → living → locked`. This register is
  updated to match on every transition.
- Authoring obeys the gated Brain/Hands loop and [[Edu-OS-Vault-Authoring-Protocol-v0.1]]:
  one logical unit per cycle; verify the committed diff; never batch unverified changes.
- The register, not memory or session context, is the authority on "what is planned and
  where each item stands."

## §7 — Drift Register

| # | Drift | Resolution | Status |
|---|---|---|---|
| D1 | Intelligence brief's predictive student-modelling vs A1 no-behavioural-inference-on-minors | Reconcile when R02/R03 authored | open |
| D2 | Built code vs specs (cross-repo audit findings) | Feeds R28 Refactor Plan | open |
| D3 | Academy specs vs Edu OS consolidation (absorb-not-link) | Resolved per-doc as Edu OS docs absorb design | open |
| D4 | Frontmatter `type` enum lacks `pmo`/`spec`/`architecture` tokens | Settle in Authoring-Protocol v0.2 hygiene bundle | open |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial PMO & Master Index. Charter locks this project's scope (complete Edu OS vault to dev-ready; runway/GTM out of scope) and the single-source-of-truth rule. Defines development-ready bar, target documentation architecture (9 tracks), the 31-item Master Register, dependency-ordered authoring sequence, monitoring protocol, and Drift Register. | Founder (AG) — drafted with Chief Product Architect |
