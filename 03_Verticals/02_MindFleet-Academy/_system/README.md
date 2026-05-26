---
title: MindFleet Academy — Vault README
type: system-document
status: locked
version: v1.0
canon_version: v1.0
last_updated: 2026-05-10
owner: Founder (Anand Ganesan) + Education Lead (Sharmila)
tags: [system, navigation, README]
---

# MindFleet Academy — Vault README

> **Purpose of this vault:** This is the single source of truth for everything related to MindFleet Academy — the institutional AI Governance education vertical of Quintuple Technology Private Limited. Every decision, framework, chapter, learning outcome, capstone artefact, faculty development resource, and operational template lives here.
>
> **Operating principle:** When any external document conflicts with this vault, this vault wins. Updates flow inward (from operations to vault) and outward (from vault to delivery). The vault is the canon.

---

## 1. WHAT MINDFLEET ACADEMY IS

MindFleet Academy is a structured AI Governance education programme operated by Quintuple Technology Private Limited as an institutional partnership offering for Indian colleges. It is anchored on three principles:

1. **Every concept is taught from a live deployed Governance-First AI system** (MindFleet, in production at MYLK Factory and onboarding clients).
2. **Every session is delivered by practitioners** — Quintuple's own engineers, operators, and founders.
3. **Every student leaves with portfolio-grade work** — capstone artefacts plus co-branded certification.

The Academy operates on the **Practitioner-Led Canonical Authorship model** — a commercial education vertical that authors institutional-grade reference material drawn from a live deployed AI infrastructure system, scaled into the Indian college market through a faculty multiplier, with government scheme portability as a structural design constraint.

> **Naming note:** The operating model, the verticals, the canon corpus, and the trainer credential are currently using working English terminology. Tamil naming has been deferred until traction reveals what the names actually need to bear. See [[Naming-Conventions]] for the deferred naming tracker.

---

## 2. THE THREE VERTICALS

The canon is structured around three pillars, each drawn from frameworks Quintuple uses internally:

| Vertical | Purpose | Anchor framework |
|---|---|---|
| **Vertical 1 — AI Risk Literacy** | Students learn to identify, classify, and assess AI risks across the full enterprise lifecycle | The MindFleet AI Risk Periodic Table |
| **Vertical 2 — AI Governance Architecture** | Students learn how AI moves from idea to production inside organisations that take it seriously | The MindFleet 8-Layer Architecture |
| **Vertical 3 — Data Governance Foundations** | Students learn that no AI system is stronger than the governed data beneath it | The MindFleet 8 Pillars of Data Governance |

---

## 3. THE THREE TIERS

The canon is built once at full depth. The tiers are depth-cuts through the canon, not separate canons.

| Tier | Audience | Hours | Pricing | Outcome |
|---|---|---|---|---|
| **Tier 1 — AI Foundations & Risk Literacy** | All 1st year students, every stream | 30 hours / 10 sessions × 3 hours | ₹1,000 per student | Co-branded AI Foundations Certificate |
| **Tier 2 — Applied AI Governance** | All final year students, every department | 45 hours / 15 sessions × 3 hours (SIASC Year 1) → 54-60 hours from Year 2 | ₹2,500 (Year 1) → ₹3,000 (Year 2+) | Co-branded Applied AI Governance Certificate + Capstone Portfolio + Internship eligibility |
| **Tier 3 — Builder Cohort** | Top 10-15% of Tier 2, by selection | 10-12 weeks structured engagement | No fee | Builder Cohort Certificate + Paid internship pathway + Quintuple professional reference |

---

## 4. VAULT NAVIGATION

```
MindFleet-Academy/
│
├── _system/                          ← You are here
│   ├── README.md                     ← This file
│   ├── Canon-Decisions-Log.md        ← Every locked decision with rationale
│   ├── Open-Questions-Register.md    ← Unresolved items
│   ├── Naming-Conventions.md         ← Deferred Tamil naming tracker
│   ├── Version-Control-Discipline.md ← Canon v1.0 → v2.0 protocol
│   └── Authoring-Workload-Tracker.md ← G1/G2/G3 + Layer A commentary progress
│
├── 00_Foundation/                    ← Strategic foundations
│   ├── 01_Academy-Blueprint.md
│   ├── 02_Hybrid-IP-Doctrine.md
│   ├── 03_Three-Layer-Canon-Composition.md
│   ├── 04_SMART-Gatekeeping-Methodology.md
│   └── 05_Five-Year-Operating-Arc.md
│
├── 01_Workstreams/                   ← Research and design outputs
│   ├── WS1_Academy-Blueprint-Findings.md
│   ├── WS2.1_Source-Material-Inventory.md
│   ├── WS2.2_SMART-Gatekeeping-Application.md
│   ├── WS2.3_Canon-Map-v1.0.md
│   ├── WS2.4_Delivery-Model.md            (pending)
│   ├── WS2.5_Competitive-Landscape.md     (pending)
│   └── WS2.6_Platform-Hooks.md            (pending)
│
├── 02_Canon/                         ← The 27 confirmed chapters + 3 reserve
│   ├── _Canon-Index.md
│   ├── V1_AI-Risk-Literacy/
│   ├── V2_AI-Governance-Architecture/
│   └── V3_Data-Governance-Foundations/
│
├── 03_Tier-Maps/                     ← Tier-specific session sequences
│   ├── Tier-1-Foundations.md
│   ├── Tier-2-Applied-Governance.md
│   └── Tier-3-Builder-Cohort.md
│
├── 04_Capstone-Architecture/         ← Artefact specifications
│
├── 05_Authoring-Targets/             ← Priority 1 framework authoring containers
│   ├── G1_Persona-Mesh-Architecture/
│   ├── G2_6-Stage-Governance-Cycle/
│   ├── G3_MindFleet-Protocol-Stack/
│   └── Quintuple-Branded-Visualisations/
│
├── 06_Reserve-Chapters/              ← Tier 3 only content
│
└── 99_Archive/                       ← Deprecated/superseded versions
```

---

## 5. STATUS DASHBOARD (as of 2026-05-10)

```mermaid
graph BT
    A[Foundation Documentation] --> B[Workstreams 2.4-2.6]
    B --> C[G2/G3/G1 Authoring]
    C --> D[Chapter Content Production]
    D --> E[FDP Material]
    E --> F[Tier 1 SIASC Launch June 2026]

    style A fill:#90EE90,stroke:#000,stroke-width:2px
    style B fill:#FFE4B5,stroke:#000,stroke-width:2px
    style C fill:#FFE4B5,stroke:#000,stroke-width:2px
    style D fill:#FFB6C1,stroke:#000,stroke-width:2px
    style E fill:#FFB6C1,stroke:#000,stroke-width:2px
    style F fill:#FFB6C1,stroke:#000,stroke-width:2px
```

| Component | Status |
|---|---|
| Foundation documentation (Wave 1) | In progress (this batch) |
| Workstream 1 (Academy Blueprint research) | ✅ Complete |
| Workstream 2.1 (Source Material Inventory) | ✅ Complete |
| Workstream 2.2 (SMART Gatekeeping) | ✅ Complete |
| Workstream 2.3 (Canon Map v1.0) | ✅ Complete |
| Workstream 2.4 (Delivery Model) | ⏸ Pending |
| Workstream 2.5 (Competitive Landscape) | ⏸ Pending |
| Workstream 2.6 (Platform Hooks) | ⏸ Pending |
| G2 — 6-Stage Governance Cycle authoring | ⏸ Not started |
| G3 — MindFleet Protocol Stack authoring | ⏸ Not started |
| G1 — Persona Mesh Architecture authoring | ⏸ Not started |
| Quintuple-branded visualisations (Canva/Gamma) | ⏸ Not started |
| Chapter content (27 chapters + 3 reserve) | ⏸ Not started |
| Tier 1 / Tier 2 / Tier 3 session maps | ⏸ Not started |
| Capstone artefact specifications | ⏸ Not started |
| FDP curriculum | ⏸ Not started |

---

## 6. KEY PEOPLE

| Role | Person | Status |
|---|---|---|
| Founder & MD, Quintuple Technology | Anand Ganesan | Active |
| Education Lead | Sharmila | Onboarding (contractual structure pending) |
| SIASC Alumnus → Quintuple Engineer (Peer Mentor) | William A | Moving to full-time payroll |
| Anchor Institution Decision-Makers | SIASC Principal + Director + Management body | Pitch meeting pending |

---

## 7. WORKING TERMINOLOGY (until Tamil naming is finalised)

The Tamil naming for the operating model, verticals, canon corpus, and trainer credential is deferred. Working English terminology used throughout the vault:

| Component | Working term | Eventual Tamil naming |
|---|---|---|
| Operating Model | Practitioner-Led Canonical Authorship | Deferred (see [[Naming-Conventions]]) |
| Vertical 1 | AI Risk Literacy | Deferred |
| Vertical 2 | AI Governance Architecture | Deferred |
| Vertical 3 | Data Governance Foundations | Deferred |
| Canon corpus | The MindFleet Academy Canon | Deferred |
| Trainer credential | Quintuple Certified AI Governance Trainer | Deferred |

When Tamil naming is finalised, a one-pass rename across all vault files will be required. This is a planned operational tax, not a blocker.

---

## 8. CRITICAL CONSTRAINTS (NON-NEGOTIABLE)

These constraints govern every Academy decision. They are encoded throughout the vault and must not be violated without explicit founder decision.

1. **Founder time cap:** 8 hours/week on Academy post curriculum-build; 60-day intensive curriculum design phase upfront
2. **Curriculum quality non-negotiable:** Mediocre curriculum at scale damages brand, weakens future Naan Mudhalvan empanelment, undermines Edu OS reconnaissance
3. **Discovery function operationally separated:** Edu OS reconnaissance researcher distinct from delivery team
4. **Sub-vendor prohibition awareness:** TNSDC prohibits sub-vendors. All trainer expansion on direct payroll
5. **Brand confusion risk with TNSDC:** Never imply current empanelment, never use TNSDC branding without authorisation
6. **Pricing floor:** Tier 1 = ₹1,000, Tier 2 = ₹2,500 (Year 1) — do not erode without founder approval
7. **Co-branding in Year 1:** All certificates carry both college seal and Quintuple Technology mark
8. **Sharmila + William structural:** Both are non-negotiable structural commitments

---

## 9. DOCUMENT CROSS-REFERENCES

System documents:
- [[Canon-Decisions-Log]] — every locked decision with date and rationale
- [[Open-Questions-Register]] — unresolved items carried forward
- [[Naming-Conventions]] — deferred Tamil naming tracker
- [[Version-Control-Discipline]] — canon update protocol
- [[Authoring-Workload-Tracker]] — Priority 1 framework + Layer A commentary progress

Foundation documents:
- [[01_Academy-Blueprint]] — operating model, six pillars, five-year arc
- [[02_Hybrid-IP-Doctrine]] — Layer A/B/C composition + trademark discipline
- [[03_Three-Layer-Canon-Composition]] — structural model
- [[04_SMART-Gatekeeping-Methodology]] — chapter inclusion + learning outcome design
- [[05_Five-Year-Operating-Arc]] — unlock gates per year

---

## 10. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-10 | Initial vault README created during Wave 1 Foundation Documentation production | Foundation team |

---

> **End of README.** Next document to read: [[Canon-Decisions-Log]] for every locked decision, then [[01_Academy-Blueprint]] for the operating model and architectural foundation.
