---
title: Canon ID Crosswalk v1.0
type: reconnaissance
status: draft
version: v1.0.1
last_updated: 2026-05-30
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
related:
  - "[[Canon-Cross-Reference-Map-v1.5]]"
  - "[[Three-Layer-Canon-Composition-v1.1]]"
  - "[[Academy-Vault-Completion-Register-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/_system/Canon-ID-Crosswalk-v1.0.md
tags: [reconnaissance, canon, crosswalk, chapter-id, drift, living]
---

# Canon ID Crosswalk v1.0

> **Purpose:** Resolve the chapter-ID drift between the vault's internal V-ID scheme (used in Canon-Cross-Reference-Map v1.5 and all chapter frontmatter) and the Three-Layer Canon Composition v1.1's canonical chapter numbering (1.x.x / 2.x.x / 3.x.x). Read-only output. Produces: (1) a row-per-file crosswalk table, (2) explicit resolutions for flags F1, F3, and F4 from the Completion Register, (3) the authoritative list of chapters with no vault backing.

---

## BACKGROUND — TWO NUMBERING SYSTEMS IN PARALLEL

The vault's curriculum chapters carry a **Vault V-ID** assigned when each chapter was authored (e.g., V2.4.1, V3.2.1). The Three-Layer Canon Composition v1.1 subsequently established a **canonical chapter-ID** scheme (e.g., 2.1.1, 3.3.1) for the 27-chapter plan. These two schemes mostly align but diverge in four places — the source of all flagged ambiguities in the Completion Register.

| V-ID in vault | Three-Layer canonical ID | Alignment |
|---|---|---|
| Matches Three-Layer ID directly | Same | 18 of 29 files — clean |
| V3.2.x (Layer B sector chapters) | 2.3.4 / 3.3.1 sector content | V3-space in vault; placed in V2 / V3 in Three-Layer — vertical drift |
| V2.4.1 (Autonomous Enterprise) | Three-Layer 2.1.1 | Chapter ID reassigned in Three-Layer Comp v1.1; vault file predates renumbering |
| G1 / G2 / G3 | Three-Layer 2.4.5 / 2.4.3 / 2.4.4 | Shorthand IDs; unambiguous content match |

---

## CROSSWALK TABLE — ALL 29 EXISTING CURRICULUM FILES

> One row per vault curriculum file (Layers A, B, C — Tier-1 + Tier-2 expansions).
> **Match confidence:** `exact` = content AND ID fully align · `exact-content/ID-drift` = content unambiguous, vault V-ID ≠ Three-Layer ID · `likely` = content aligns directionally, some uncertainty · `none` = no Three-Layer chapter corresponds

| Vault filename | Vault V-ID | Detected content (≤12 words) | Matching Three-Layer chapter-ID | Match confidence | Note |
|---|---|---|---|---|---|
| **Layer A — `02_Canon-Layer-A/`** | | | | | |
| V1.2.1_OWASP-Top-10-LLM.md | V1.2.1 | OWASP Top 10 security risks for LLM applications | 1.2.1 | exact | V-ID and Three-Layer ID identical |
| V2.2.1_NIST-AI-Risk-Management-Framework.md | V2.2.1 | NIST AI RMF Govern/Map/Measure/Manage functions | 2.2.1 | exact | V-ID and Three-Layer ID identical |
| V2.2.2_EU-AI-Act.md | V2.2.2 | EU AI Act Regulation 2024/1689 risk-based tiers | 2.2.2 | exact | V-ID and Three-Layer ID identical |
| **Layer B — `03_Canon-Layer-B/`** | | | | | |
| V2.3.1_Indian-AI-Governance-Policy-Framework.md | V2.3.1 | India AI governance guidelines Seven Sutras Seven Chakras | 2.3.1 | exact | V-ID and Three-Layer ID identical |
| V3.2.1_DPDPA-2023.md | V3.2.1 | Digital Personal Data Protection Act 2023 India | 3.3.1 | exact-content / ID-drift | Content = unambiguously DPDPA; vault uses V3.2.1 (Layer-B V3 internal numbering); Three-Layer places DPDPA at 3.3.1 |
| V3.2.2_RBI-Master-Direction.md | V3.2.2 | RBI Master Direction IT governance risk banking compliance | 2.3.4 (source material) | likely | Sector source chapter contributing to Three-Layer 2.3.4 synthesis; vault V3.2.x scheme ≠ Three-Layer 3.2.x Layer-A IDs — distinct content entirely |
| V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines.md | V3.2.3 | IRDAI 2023 cyber security guidelines insurance sector | 2.3.4 (source material) | likely | Same — Indian sector source for 2.3.4; NOT Three-Layer 3.2.3 (AIBOM) |
| V3.2.4_SEBI-AI-Governance.md | V3.2.4 | SEBI circulars AI algorithmic governance securities sector | 2.3.4 (source material) | likely | Sector source for 2.3.4; no dedicated Three-Layer ID |
| V3.2.5_Companies-Act-AI-Governance.md | V3.2.5 | Companies Act 2013 director AI risk accountability governance | 2.3.4 (source material) | likely | Sector source for 2.3.4; no dedicated Three-Layer ID |
| V3.2.6_Indian-Regulatory-Sector-Summary.md | V3.2.6 | Indian regulatory AI governance sector summary integration map | 2.3.4 | likely | Canon-XRef: "Synthesis chapter — all Layer B chapters." Content = 2.3.4 equivalent. But vault places it in V3-space; Three-Layer places 2.3.4 in Vertical 2. V-ID drift + vertical placement drift. |
| **Layer C / Foundational — `04_Canon-Layer-C/Foundational-Frameworks/`** | | | | | |
| V1.1.1_AI-Risk-Periodic-Table.md | V1.1.1 | Quintuple AI Risk Periodic Table eight-category taxonomy | 1.1.1 | exact | V-ID and Three-Layer ID identical |
| V2.4.1_Autonomous-Enterprise-Category.md | V2.4.1 | Autonomous Enterprise category market definition framing | **2.1.1** | exact-content / ID-drift | **SEE F1 RESOLUTION BELOW.** Frontmatter `chapter_id: "2.4.1"` is the old vault numbering. Content = unambiguously Autonomous Enterprise. Three-Layer reassigned Autonomous Enterprise to 2.1.1 and reserved 2.4.1 for Quintuple AI Governance Framework. |
| V3.1.1_Eight-Pillars-of-Data-Governance.md | V3.1.1 | Quintuple Eight Pillars Data Governance framework | 3.1.1 | exact | V-ID and Three-Layer ID identical |
| **Layer C / Priority-1 — `04_Canon-Layer-C/Priority-1-Frameworks/`** | | | | | |
| G1_Quintuple-Persona-Mesh-Architecture.md | G1 | Quintuple Persona Mesh Architecture five classes thirteen personas | 2.4.5 | exact | G1 = vault shorthand for Three-Layer 2.4.5 |
| G2_Quintuple-Governance-Cycle.md | G2 | Quintuple Governance Cycle five stages operations | 2.4.3 | exact | G2 = vault shorthand for Three-Layer 2.4.3 |
| G3_Quintuple-Protocol-Stack.md | G3 | Quintuple Protocol Stack five classes six protocols | 2.4.4 | exact | G3 = vault shorthand for Three-Layer 2.4.4 |
| **Layer C / Tier-2 Expansions — `04_Canon-Layer-C/Tier-2-Expansions/`** | | | | | |
| T2.G1_Quintuple-Persona-Mesh_Tier-2.md | T2.G1 | T2: Persona authority mesh coordination operational evolution | T2 of 2.4.5 | exact | T2 expansion of G1 / Three-Layer 2.4.5 |
| T2.G2_Quintuple-Governance-Cycle_Tier-2.md | T2.G2 | T2: Governance Cycle stage-by-stage mastery cross-stage integration | T2 of 2.4.3 | exact | T2 expansion of G2 / Three-Layer 2.4.3 |
| T2.G3_Quintuple-Protocol-Stack_Tier-2.md | T2.G3 | T2: Protocol Stack selection composition operational deployment | T2 of 2.4.4 | exact | T2 expansion of G3 / Three-Layer 2.4.4 |
| T2.V1.1.1_AI-Risk-Periodic-Table_Tier-2.md | T2.V1.1.1 | T2: Risk Periodic Table mentored case studies capstone development | T2 of 1.1.1 | exact | T2 expansion of V1.1.1 / Three-Layer 1.1.1 |
| T2.V1.2.1_OWASP-Top-10-LLM_Tier-2.md | T2.V1.2.1 | T2: OWASP LLM Top 10 expanded security context | T2 of 1.2.1 | exact | T2 expansion of V1.2.1 / Three-Layer 1.2.1 |
| T2.V2.2.1_NIST-AI-Risk-Management-Framework_Tier-2.md | T2.V2.2.1 | T2: NIST AI RMF framework-operational depth | T2 of 2.2.1 | exact | T2 expansion of V2.2.1 / Three-Layer 2.2.1 |
| T2.V2.2.2_EU-AI-Act_Tier-2.md | T2.V2.2.2 | T2: EU AI Act expanded compliance depth | T2 of 2.2.2 | exact | T2 expansion of V2.2.2 / Three-Layer 2.2.2 |
| T2.V2.3.1_Indian-AI-Governance-Policy_Tier-2.md | T2.V2.3.1 | T2: India AI governance policy expanded depth | T2 of 2.3.1 | exact | T2 expansion of V2.3.1 / Three-Layer 2.3.1 |
| T2.V2.4.1_Autonomous-Enterprise_Tier-2.md | T2.V2.4.1 | T2: Autonomous Enterprise strategic positioning founder decisions | T2 of **2.1.1** | exact-content / ID-drift | T2 expansion of vault V2.4.1 which = Three-Layer 2.1.1. ID drift carries through from T1 source file. |
| T2.V3.1.1_Eight-Pillars_Tier-2.md | T2.V3.1.1 | T2: Eight Pillars implementation architecture decisions | T2 of 3.1.1 | exact | T2 expansion of V3.1.1 / Three-Layer 3.1.1 |
| T2.V3.2.1_DPDPA-2023_Tier-2.md | T2.V3.2.1 | T2: DPDPA operational compliance DPO decision-making | T2 of **3.3.1** | exact-content / ID-drift | T2 expansion of vault V3.2.1 = Three-Layer 3.3.1. ID drift carries through. |
| T2.V3.2.2_RBI-Master-Direction_Tier-2.md | T2.V3.2.2 | T2: RBI IT governance critical banking systems architecture | T2 of 2.3.4 source (V3.2.2) | likely | T2 expansion of vault RBI sector chapter. **NOT** a T2 of Three-Layer 3.2.2 (Datasheets for Datasets) — completely different content. |
| T2.V3.2.3_IRDAI-Guidelines_Tier-2.md | T2.V3.2.3 | T2: IRDAI risk classification insurance AI compliance | T2 of 2.3.4 source (V3.2.3) | likely | T2 expansion of vault IRDAI sector chapter. **NOT** a T2 of Three-Layer 3.2.3 (AIBOM) — completely different content. |

---

## FLAG RESOLUTIONS

### F1 — What does V2.4.1_Autonomous-Enterprise-Category.md actually contain?

**Finding:** The file `V2.4.1_Autonomous-Enterprise-Category.md` (in `04_Canon-Layer-C/Foundational-Frameworks/`) contains the **Autonomous Enterprise Category** chapter — market category framing, category vocabulary problem, and why Quintuple authored a new category. The file's own frontmatter declares `chapter_id: "2.4.1"`, which is the **vault's original chapter ID assigned at time of authoring, prior to Three-Layer Canon Composition v1.1 being finalised.**

**The drift:** When Three-Layer Canon Composition v1.1 was produced, it renumbered the curriculum:
- Autonomous Enterprise → canonical chapter ID **2.1.1** (moved to Subject 2.1 "Proprietary Foundations")
- Chapter ID **2.4.1** was reassigned to a new chapter: **The Quintuple AI Governance Framework**

The vault chapter was authored first and retains the old ID. The T2 expansion (`T2.V2.4.1_Autonomous-Enterprise_Tier-2.md`) carries the same drift.

**Resolution — F1 is now closed:**

| Question | Answer |
|---|---|
| What does V2.4.1_Autonomous-Enterprise-Category.md contain? | The Autonomous Enterprise Category chapter — Three-Layer chapter **2.1.1** |
| What is the correct Three-Layer chapter-ID for this file? | **2.1.1** |
| Does Three-Layer chapter 2.4.1 (Quintuple AI Governance Framework) have a vault backing file? | **NO. It has no backing file. It is a genuinely missing chapter.** |
| Is T2.V2.4.1_Autonomous-Enterprise_Tier-2.md the T2 expansion for 2.1.1? | **Yes.** |

**Required follow-up actions (not executed here — read-only run):**
1. Structural fix: rename vault `chapter_id` in V2.4.1 frontmatter from `"2.4.1"` → `"2.1.1"` (Cowork, targeted edit, no filename change — filename change requires Founder per A6).
2. Obsidian rename of vault file from `V2.4.1_Autonomous-Enterprise-Category.md` → `V2.1.1_Autonomous-Enterprise-Category.md` requires Founder execution (A6 — Obsidian rename of a file with inbound wikilinks).
3. Chapter 2.4.1 (Quintuple AI Governance Framework) must be authored as a net-new vault file. Added to the true missing set below.

---

### F3 — Are V3.2.2–V3.2.6 source material for chapter 2.3.4, or standalone chapters?

**Finding:** They are **both** — they are standalone authored chapters in the vault AND collectively constitute the content of Three-Layer chapter 2.3.4 (Indian Sector Regulators Synthesis).

Specifically:
- **V3.2.2–V3.2.5** are four standalone sector-specific regulatory chapters (RBI IT Governance, IRDAI Cyber Security, SEBI AI Governance, Companies Act). The Canon-Cross-Reference-Map v1.5 lists each as a Tier-1 chapter with its own session references and T2 expansion (V3.2.2, V3.2.3) or inline coverage within other T2s (V3.2.4, V3.2.5).
- **V3.2.6** is the synthesis chapter — the Canon-XRef explicitly describes it as "Synthesis chapter — all Layer B chapters" with prerequisites V3.2.1 + V3.2.2 + V3.2.3 + V3.2.4 + V3.2.5. Its title confirms: "Indian Regulatory AI Governance: Sector Summary and Integration Map."

**V3.2.6 = vault equivalent of Three-Layer 2.3.4.** The content match is clear. The drift is that:
- The vault places these chapters in **V3-space** (V3.2.x) — Vertical 3 (Data Governance)
- Three-Layer places 2.3.4 in **Vertical 2** (AI Governance Architecture)
- The vault's V-ID scheme numbers them V3.2.x to group them with DPDPA (V3.2.1) and the Eight Pillars (V3.1.1) under a broader "Indian Regulatory & Data Governance" V3 cluster

**Conclusion:** Three-Layer 2.3.4 has a vault equivalent (V3.2.6) but with ID drift and a vertical placement mismatch. V3.2.2–V3.2.5 are standalone authored chapters providing the source layer for V3.2.6. No authoring gap for 2.3.4 — V3.2.6 exists. **What is required is a chapter-ID alignment fix** (V3.2.6 → canonical 2.3.4), which is a Founder-level Obsidian rename.

---

### F4 — Are T2.V3.2.2 / T2.V3.2.3 accidentally numbered to collide with Three-Layer Layer-A IDs 3.2.2 / 3.2.3?

**Finding: Yes — this is a numbering collision with no content ambiguity.**

| Vault file | Vault content | Three-Layer 3.2.2 / 3.2.3 content |
|---|---|---|
| T2.V3.2.2_RBI-Master-Direction_Tier-2.md | T2 expansion: RBI IT governance critical banking compliance | Three-Layer 3.2.2 = **Datasheets for Datasets** (Gebru et al. 2018) |
| T2.V3.2.3_IRDAI-Guidelines_Tier-2.md | T2 expansion: IRDAI insurance AI cyber security compliance | Three-Layer 3.2.3 = **AI Bill of Materials (AIBOM)** (SPDX 3.0 / CycloneDX) |

The collision is purely cosmetic — the digit sequences happen to match because the vault uses V3.2.x for its Layer-B chapter IDs in Vertical 3, while Three-Layer uses 3.2.x for Layer-A (Globally Referenced) chapters in Vertical 3. **No content confusion is possible;** these are entirely different subject matters. Three-Layer chapters 3.2.2 and 3.2.3 have **no vault backing files** — they are in the true missing set.

**F3 / F4 are now closed.**

---

## TRUE MISSING SET — Three-Layer Chapters with No Vault Backing

> These 15 chapters appear in Three-Layer Canon Composition v1.1 as planned but have NO existing vault file. They constitute the complete content-authoring backlog.

| Three-Layer ID | Title | Layer | Vertical | Notes |
|---|---|---|---|---|
| **1.1.2** | Trustworthy AI Characteristics | A | V1 | Layer A synthesis with Quintuple framing |
| **1.2.2** | OWASP Top 10 for Agentic Applications | A | V1 | — |
| **1.2.3** | MITRE ATLAS Adversarial Threat Landscape | A | V1 | — |
| **1.3.1** | RBI FREE-AI Risk Taxonomy + Indian AI Risk Patterns | B | V1 | Sources: RBI FREE-AI Committee Report Annexure IV |
| **2.1.2** | Large Cognitive Models (LCM) — Brain/Eyes/Hands | C | V2 | Authored in project knowledge; pedagogical translation pending |
| **2.1.3** | I = MC² + Compounding Intelligence | C | V2 | Authored; pedagogical translation pending |
| **2.2.3** | ISO/IEC 42001:2023 AI Management System | A | V2 | — |
| **2.3.2** | RBI FREE-AI Framework | B | V2 | Source: RBI Committee Report Aug 2025; **distinct from vault V3.2.2** (RBI IT Master Direction) — different documents entirely |
| **2.3.3** | IndiaAI Mission | B | V2 | Source: IndiaAI Mission documentation 2024–2026 |
| **2.4.1** | The Quintuple AI Governance Framework | C | V2 | ⚠️ F1 RESOLUTION: vault V2.4.1 file = Autonomous Enterprise (Three-Layer 2.1.1), NOT this chapter. 2.4.1 is genuinely absent. |
| **2.4.2** | The MindFleet 8-Layer Architecture | C | V2 | Authored; visualisation + pedagogical translation pending |
| **2.5.1** | Frontier AI Vendor Governance (Comparative) | A | V2 | Sources: Anthropic RSP, OpenAI Preparedness, Google SAIF, Microsoft RAI, IBM AI Ethics |
| **3.2.1** | Model Cards + System Cards | A | V3 | Sources: Mitchell et al. (2019) |
| **3.2.2** | Datasheets for Datasets | A | V3 | Source: Gebru et al. (2018); **NOT the same as vault V3.2.2 (RBI chapter)** |
| **3.2.3** | AI Bill of Materials (AIBOM) | A | V3 | Sources: SPDX 3.0 / CycloneDX 1.6; **NOT the same as vault T2.V3.2.3 (IRDAI chapter)** |

**Total missing: 15 chapters.** Three-Layer plan = 27 chapters. Vault backing exists for **12 chapters** (exact or exact-content/ID-drift confidence). V3.2.6 provides likely coverage for **2.3.4** (13th chapter with backing, pending rename). The 3 reserve chapters (R.1–R.3) are gated and excluded from this count.

---

## VAULT V-ID → THREE-LAYER ID LOOKUP (Quick Reference)

| Vault V-ID | Three-Layer chapter-ID | Drift? |
|---|---|---|
| V1.1.1 | 1.1.1 | None |
| V1.2.1 | 1.2.1 | None |
| V2.2.1 | 2.2.1 | None |
| V2.2.2 | 2.2.2 | None |
| V2.3.1 | 2.3.1 | None |
| V2.4.1 | **2.1.1** | ⚠️ ID drift — vault uses old numbering |
| V3.1.1 | 3.1.1 | None |
| V3.2.1 | **3.3.1** | ⚠️ ID drift |
| V3.2.2 | 2.3.4 source | Vault V3-space; Three-Layer V2-space |
| V3.2.3 | 2.3.4 source | Vault V3-space; Three-Layer V2-space |
| V3.2.4 | 2.3.4 source | Vault V3-space; Three-Layer V2-space |
| V3.2.5 | 2.3.4 source | Vault V3-space; Three-Layer V2-space |
| V3.2.6 | **2.3.4** | ⚠️ ID drift + vertical drift (V3 → V2) |
| G1 | 2.4.5 | Shorthand only |
| G2 | 2.4.3 | Shorthand only |
| G3 | 2.4.4 | Shorthand only |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-30 | Initial crosswalk. Read-only recon. Sources: all 29 curriculum chapter titles read directly from vault files; Canon-Cross-Reference-Map-v1.5 full; Three-Layer-Canon-Composition-v1.1 (in context); V2.4.1 file body read in full for F1 resolution. Resolves flags F1, F3, F4 from Completion Register. | Founder via Cowork |
| v1.0.1 | 2026-05-30 | Task 4 complete — All 29 chapter frontmatter edits applied. Chapter-ID drift corrections confirmed in all affected files (V2.4.1→2.1.1, V3.2.1→3.3.1, V3.2.x→2.3.4, G-series→2.4.x). Register updated: CC-001/003/010/011/013/019/020/021/023/027 + SUP-001–005 → ✅ Done. CC-016 corrected: 2.3.4 backed by V3.2.6. | Founder via Cowork |
