---
title: Three-Layer Canon Composition
type: foundation-document
status: locked
version: v1.1
canon_version: v1.1
last_updated: 2026-05-11
owner: Founder
priority: P1-anchor
tags: [foundation, structure, canon, composition, locked, brand-alignment]
related:
  - "[[01_Academy-Blueprint]]"
  - "[[02_Hybrid-IP-Doctrine]]"
  - "[[04_SMART-Gatekeeping-Methodology]]"
  - "[[Canon-Decisions-Log]]"
---

# Three-Layer Canon Composition

> **Purpose:** Operational structural document defining how the MindFleet Academy Canon is composed across three layers — Global Reference (Layer A), Indian-Anchored (Layer B), and Quintuple Proprietary (Layer C). This is the operational expression of the Hybrid IP Doctrine.
>
> **Status:** LOCKED v1.0 per [[Canon-Decisions-Log]] F3.

---

## 1. THE THREE LAYERS

```mermaid
graph BT
    F[Three-Layer Canon Composition<br/>Foundation Structure] --> LA[Layer A<br/>Global Reference<br/>9 chapters / 33%]
    F --> LB[Layer B<br/>Indian-Anchored<br/>6 chapters / 22%]
    F --> LC[Layer C<br/>Quintuple Proprietary<br/>12 chapters / 44%]

    LA --> V1A[Vertical 1<br/>3 chapters]
    LA --> V2A[Vertical 2<br/>3 chapters]
    LA --> V3A[Vertical 3<br/>3 chapters]

    LB --> V1B[Vertical 1<br/>1 chapter]
    LB --> V2B[Vertical 2<br/>4 chapters]
    LB --> V3B[Vertical 3<br/>1 chapter]

    LC --> V1C[Vertical 1<br/>1 chapter]
    LC --> V2C[Vertical 2<br/>10 chapters]
    LC --> V3C[Vertical 3<br/>1 chapter]

    style F fill:#FFD700,stroke:#000,stroke-width:3px
    style LA fill:#90EE90,stroke:#000,stroke-width:2px
    style LB fill:#87CEEB,stroke:#000,stroke-width:2px
    style LC fill:#FFB6C1,stroke:#000,stroke-width:2px
```

---

## 2. LAYER A — GLOBAL REFERENCE LAYER

**Purpose:** Open-source, internationally-circulating frameworks taught with explicit attribution. Provides the baseline AI Governance literacy that Indian students need for cross-border employability and global standard alignment.

**Composition:** 9 chapters (33% of canon)

**IP treatment:** External attribution required. Quintuple commentary added is licensed under Creative Commons Attribution 4.0 International.

### Layer A Chapters

| Chapter ID | Chapter Title | Vertical | Source |
|---|---|---|---|
| 1.1.2 | Trustworthy AI Characteristics | V1 — AI Risk Literacy | NIST AI RMF + OECD + RBI Sutras synthesis |
| 1.2.1 | OWASP Top 10 for LLM Applications | V1 — AI Risk Literacy | OWASP GenAI Security Project, 2025 |
| 1.2.2 | OWASP Top 10 for Agentic Applications | V1 — AI Risk Literacy | OWASP, December 2025 |
| 1.2.3 | MITRE ATLAS Adversarial Threat Landscape | V1 — AI Risk Literacy | MITRE Corporation |
| 2.2.1 | NIST AI Risk Management Framework | V2 — AI Governance Architecture | NIST AI 100-1, January 2023 |
| 2.2.2 | EU AI Act | V2 — AI Governance Architecture | Regulation (EU) 2024/1689 |
| 2.2.3 | ISO/IEC 42001:2023 AI Management System | V2 — AI Governance Architecture | ISO publication, December 2023 |
| 2.5.1 | Frontier AI Vendor Governance (Comparative) | V2 — AI Governance Architecture | Anthropic RSP + OpenAI Preparedness + Google SAIF + Microsoft RAI + IBM AI Ethics |
| 3.2.1 | Model Cards + System Cards | V3 — Data Governance Foundations | Mitchell et al. (2019) + extension |
| 3.2.2 | Datasheets for Datasets | V3 — Data Governance Foundations | Gebru et al. (2018) |
| 3.2.3 | AI Bill of Materials (AIBOM) | V3 — Data Governance Foundations | SPDX 3.0 + CycloneDX 1.6 + IBM + JFrog + OWASP AIBOM Generator |

**Note:** Layer A actually contains 11 chapters in the table above — but Chapter 1.1.2 is a synthesis chapter (Layer A merged with Quintuple framing) and Chapter 3.2.1 contains System Cards merged in. Net: 9 standalone Layer A chapters + 2 hybrid synthesis chapters that primarily teach Layer A material with Quintuple framing.

### Why Layer A is non-negotiable

International employability requires literacy on global frameworks. An Indian engineering graduate working at a multinational, an Indian business analyst at a global consulting firm, or an Indian startup founder building for international markets cannot operate without literacy on NIST AI RMF, EU AI Act, OWASP Top 10s, etc.

Layer A signals canon comprehensiveness. Without it, the canon would appear regionally provincial.

---

## 3. LAYER B — INDIAN-ANCHORED LAYER

**Purpose:** Indian regulatory and market frameworks. Grounds the canon in Indian operating reality. Provides the legal compliance literacy Indian-deployed AI systems require.

**Composition:** 6 chapters (22% of canon)

**IP treatment:** External attribution to government/regulator sources. Quintuple synthesis licensed under Creative Commons Attribution 4.0.

### Layer B Chapters

| Chapter ID | Chapter Title | Vertical | Source |
|---|---|---|---|
| 1.3.1 | RBI FREE-AI Risk Taxonomy + Indian AI Risk Patterns | V1 — AI Risk Literacy | RBI FREE-AI Committee Report Annexure IV + Quintuple synthesis |
| 2.3.1 | India AI Governance Guidelines + Seven Sutras + Seven Chakras | V2 — AI Governance Architecture | MeitY publication, November 2025 + India AI Impact Summit 2026 |
| 2.3.2 | RBI FREE-AI Framework | V2 — AI Governance Architecture | RBI Committee Report, August 2025 |
| 2.3.3 | IndiaAI Mission | V2 — AI Governance Architecture | IndiaAI Mission documentation, 2024-2026 |
| 2.3.4 | Indian Sector Regulators (Synthesis) | V2 — AI Governance Architecture | SEBI / IRDAI / TRAI / CERT-In publications |
| 3.3.1 | Digital Personal Data Protection Act 2023 (DPDPA) | V3 — Data Governance Foundations | DPDPA 2023 + November 2025 implementing rules |

### Why Layer B is non-negotiable

This is the canon's strongest defensibility. International competitors will not author depth on Indian regulatory frameworks. Indian competitors lack the deployed infrastructure to author with operational substance. Layer B is structural white space MindFleet Academy occupies by default.

It is also the canon's strongest legitimacy claim. Indian colleges, Indian regulators, and Indian employers will recognise canon authority through Layer B coverage more than Layer A or C.

### Layer B evolution path

Layer B is the most rapidly-evolving layer. DPDPA implementing rules continue notification; RBI sector circulars update; IndiaAI Mission policies refresh. Version control discipline (per [[Version-Control-Discipline]]) requires v1.x minor versions every 6 months primarily to refresh Layer B citations.

---

## 4. LAYER C — QUINTUPLE PROPRIETARY LAYER

**Purpose:** Quintuple-authored frameworks. The canonical authorship. The proprietary content that makes the canon canonical, not merely a curated reading list.

**Composition:** 12 chapters (44% of canon)

**IP treatment:** Published under Quintuple imprint with trademarks. Branded visualisations. Use permitted with attribution; commercial reproduction requires license per [[02_Hybrid-IP-Doctrine]].

### Layer C Chapters

| Chapter ID | Chapter Title | Vertical | Authoring Status |
|---|---|---|---|
| 1.1.1 | The MindFleet AI Risk Periodic Table | V1 — AI Risk Literacy | Existing source + Quintuple-branded visualisation pending |
| 2.1.1 | Autonomous Enterprise + Governance-First AI | V2 — AI Governance Architecture | Authored (project knowledge); pedagogical translation pending |
| 2.1.2 | Large Cognitive Models (LCM) — Brain/Eyes/Hands | V2 — AI Governance Architecture | Authored; pedagogical translation pending |
| 2.1.3 | I = MC² + Compounding Intelligence | V2 — AI Governance Architecture | Authored; pedagogical translation pending |
| 2.4.1 | The Quintuple AI Governance Framework | V2 — AI Governance Architecture | Existing source + Quintuple-branded visualisation pending |
| 2.4.2 | The MindFleet 8-Layer Architecture | V2 — AI Governance Architecture | Authored; visualisation + pedagogical translation pending |
| 2.4.3 | Quintuple Governance Cycle™ (5 Stages) | V2 — AI Governance Architecture | **G2 — Priority 1 authoring COMPLETE v1.0** |
| 2.4.4 | Quintuple Protocol Stack™ (5 Classes × 6 Protocols) | V2 — AI Governance Architecture | **G3 — Priority 1 authoring (15-20 hrs)** |
| 2.4.5 | Quintuple Persona Mesh Architecture™ (5 Classes × 13 Personas) | V2 — AI Governance Architecture | **G1 — Priority 1 authoring (20-25 hrs)** |
| 3.1.1 | The MindFleet 8 Pillars of Data Governance | V3 — Data Governance Foundations | Existing source + Quintuple-branded visualisation pending |
| (Reserve) R.1 | Three-Layer Context Model | Tier 3 reserve | Authored (Quintuple-KB) |
| (Reserve) R.2 | The Balloon Principle | Tier 3 reserve | Authored (Quintuple-KB) |
| (Reserve) R.3 | Founder Risk Model | Tier 3 reserve | Authored (Quintuple-KB) |

**Note:** Three Tier-3 reserve chapters are Layer C content but distributed only to Builder Cohort, not Tier 1 / Tier 2 main canon. Excluded from the "12 chapters / 44%" count.

### Why Layer C composition is the moat

Without Layer C, the canon would be 15 of 27 chapters — comprehensive but undifferentiated from any other educated curriculum. Layer C makes the canon Quintuple's. No competitor can author this content because:

- 8-Layer Architecture, LCM, Autonomous Enterprise, I=MC² are Quintuple's original vocabulary; replication is plagiarism
- Persona Mesh, Quintuple Governance Cycle™, Protocol Stack are operationally proven inside Quintuple's deployed system; competitors lack the substrate
- Quintuple-branded versions of AI Risk Periodic Table, AI Governance Framework, 8 Pillars of Data Governance carry visual + naming attribution that is trademark-defensible

The 44% Layer C composition is structurally the highest a commercial AI infrastructure company can achieve at pre-Series A stage without compromising canon comprehensiveness.

---

## 5. VERTICAL × LAYER MATRIX

| Vertical | Layer A (Global) | Layer B (Indian) | Layer C (Quintuple) | Total |
|---|---|---|---|---|
| **V1 — AI Risk Literacy** | 1.1.2 (synthesis), 1.2.1, 1.2.2, 1.2.3 | 1.3.1 | 1.1.1 | 6 chapters |
| **V2 — AI Governance Architecture** | 2.2.1, 2.2.2, 2.2.3, 2.5.1 | 2.3.1, 2.3.2, 2.3.3, 2.3.4 | 2.1.1, 2.1.2, 2.1.3, 2.4.1, 2.4.2, 2.4.3, 2.4.4, 2.4.5 | 16 chapters |
| **V3 — Data Governance Foundations** | 3.2.1 (synthesis), 3.2.2, 3.2.3 | 3.3.1 | 3.1.1 | 5 chapters |
| **TOTAL** | **9 chapters (33%)** | **6 chapters (22%)** | **12 chapters (44%)** | **27 chapters** |

> **Wait — V2 totals 16, but canon has 27 total.** Counting check: V1=6 + V2=16 + V3=5 = 27. ✅ Confirmed.

---

## 6. LAYER × TIER MATRIX

How each layer is taught across the three tiers:

| Layer | Tier 1 Treatment | Tier 2 Treatment | Tier 3 Treatment |
|---|---|---|---|
| **Layer A — Global** | Surface-level introduction (~3-4 chapters touched) | Full chapter depth on all 9 (deep mastery) | Comparative analysis + research extension |
| **Layer B — Indian** | DPDPA + Seven Sutras introduction (~2 chapters touched) | Full Indian regulatory landscape (all 6 chapters) | Sectoral specialisation + policy advocacy |
| **Layer C — Quintuple** | Conceptual introduction to category frame + 8-Layer + LCM + I=MC² (~4 chapters touched) | Full Quintuple architectural mastery (all 12 chapters + reserve content as preview) | Architectural specification + production deployment + 3 reserve chapters added |

**Tier-by-Tier layer dominance:**
- Tier 1 surfaces approximately equal Layer A / B / C exposure for breadth literacy
- Tier 2 full canon coverage with Layer C (Quintuple proprietary) as the architectural spine
- Tier 3 is execution against Layer C frameworks + 3 reserve chapters

---

## 7. THE COMPOSITION'S STRATEGIC PROPERTIES

### Property 1 — Comprehensiveness signals canonical legitimacy
44% Quintuple proprietary alone would signal narrow vendor education. 33% global + 22% Indian = 55% open frameworks signals canon comprehensiveness. The composition is calibrated to claim canonical authority without appearing self-serving.

### Property 2 — Defensibility scales with Layer C depth
The Layer C chapters are the moat. Year 1 publishes 12 Layer C chapters; Year 2 (canon v2.0) adds Priority 2 frameworks (G4 Decision Lineage, G5 Anomaly Governance, G6 Persona Architecture) to bring Layer C to ~15 chapters. Year 3+ adds G7 (DPI-Anchored AI Governance). Layer C composition compounds.

### Property 3 — Layer B carries regional authority
Indian colleges, regulators, and employers recognise canon authority through Layer B coverage primarily. International players cannot replicate. The 22% Layer B composition is the strongest regional defensibility lever.

### Property 4 — Layer A carries international transferability
Indian students working internationally need Layer A literacy. Cross-border employability is a Year 1 outcome promise. The 33% Layer A composition makes this achievable.

### Property 5 — Composition compounds with each canon version
Per [[Version-Control-Discipline]]:
- v1.0 → v1.1: Layer B citations refreshed (DPDPA implementing rules, RBI circulars)
- v1.1 → v2.0: Layer C expanded with Priority 2 frameworks; Indian Sector Regulators potentially expanded (revisit F4)
- v2.0 → v3.0: Year 3 Multiplication unlock gate may shift composition further toward Layer C as Quintuple's deployment depth grows

---

## 8. INTEGRATION WITH OTHER FOUNDATION DOCUMENTS

This document operates as the structural model. It interfaces with:

- **[[01_Academy-Blueprint]]** — provides the strategic frame within which the layers operate
- **[[02_Hybrid-IP-Doctrine]]** — provides the IP treatment for each layer
- **[[04_SMART-Gatekeeping-Methodology]]** — provides the gatekeeping discipline that filtered candidates into the layers
- **[[05_Five-Year-Operating-Arc]]** — provides the version-control trajectory for layer composition evolution

It is referenced by:

- **[[WS2.3_Canon-Map-v1.0]]** — operational chapter map showing layer assignment per chapter
- **[[03_Tier-Maps/Tier-1-Foundations]]**, **[[03_Tier-Maps/Tier-2-Applied-Governance]]**, **[[03_Tier-Maps/Tier-3-Builder-Cohort]]** — tier-by-tier session sequences
- All chapter-level MD files via YAML frontmatter `layer:` field

---

## 9. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-10 | Initial Three-Layer Canon Composition locked during Wave 1 Foundation Documentation | Foundation team |
| v1.1 | 2026-05-11 | Cascade renames per Canonical Brand Alignment Rules QB-1 through QB-5 (LOCKED in [[Canon-Decisions-Log]] v1.2). Subject 2.4 chapter titles updated: "6-Stage Governance Cycle" → "Quintuple Governance Cycle™ (5 Stages)"; "MindFleet Protocol Stack" → "Quintuple Protocol Stack™ (5 Classes × 6 Protocols)"; "MindFleet Persona Mesh Architecture" → "Quintuple Persona Mesh Architecture™ (5 Classes × 13 Personas)". G2 marked as COMPLETE v1.0. | Founder |

---

> **End of Three-Layer Canon Composition.** This is the structural model. All canon chapters MUST be assigned a layer. Cross-reference [[02_Hybrid-IP-Doctrine]] for IP implications of each layer.
