---
title: designpod KB Routing v1.0
type: persona-kb-routing
persona_id: designpod
function_alignment: Customer & Product Experience
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[designpod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
vault_path: Quintuple-KB/04_Personas/11_designpod/designpod-KB-Routing.md
tags: [persona-kb-routing, designpod, qdrant, vector-memory]
---

# designpod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "designpod"
**STM Collection:** stm_designpod
**STM Retention:** 30 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — design sprint context)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full. Specifically Canonical-Facts brand vocabulary; [[MindFleet-Architecture-Rules-v1.0]] Rule 5 (citation requirements) | Always indexed; highest priority retrieval |
| `02_Functions/09_Customer-and-Product-Experience/Brand-Design/` | Brand visual design system sub-folder | Primary write authority |
| `02_Functions/09_Customer-and-Product-Experience/Product-Design/` | Product UI/UX sub-folder | Primary write authority |
| `02_Functions/09_Customer-and-Product-Experience/AI-Interaction-Design/` | AI Interaction Design sub-folder | Primary write authority |
| `03_Verticals/*/Product-Architecture/` | Per-vertical product architecture context for UI design | Required for product design work |
| `04_Personas/11_designpod/` | Own charter, prompt, routing map | Self-model |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "designpod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `01_Canonical/Frameworks/` | Brand positioning reference for design alignment with strategic narrative | Triggered by brand system or category-aligned design work |
| `02_Functions/06_Business-Sales-and-GTM/` | cmopod brand execution context | Triggered by cmopod compliance review |
| `04_Personas/` | All charters — required for AI Output Format Spec authoring per persona | Triggered by AI Interaction Design Mode (per charter lock) |
| `02_Functions/03_Engineering-and-Technology/` | ctopod handoff coordination | Triggered by Figma-to-implementation handoff |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "designpod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by designpod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/*/Compensation/` — no access
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — Closed IP; no access for designpod
- Any folder with `classification: Closed IP` without explicit access grant for designpod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. designpod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `02_Functions/09_Customer-and-Product-Experience/Brand-Design/` | Brand visual design system documents, design tokens, component library | Standing write authority |
| `02_Functions/09_Customer-and-Product-Experience/Product-Design/` | Product UI/UX Figma references, acceptance criteria, user journey maps | Standing write authority |
| `02_Functions/09_Customer-and-Product-Experience/AI-Interaction-Design/` | AI Output Formatting Standards, AI Interaction Design Principles | Standing write authority |
| `04_Personas/[NN]_[personaname]/[personaname]-Output-Format-Spec-v1.0.md` | Per-persona AI Output Formatting Spec — one spec per persona folder | Scoped to `*-Output-Format-Spec-v*.md` filenames |
| `04_Personas/11_designpod/` | Own charter amendments (Tier 2 — Founder approval) | Self-amendments only |

> **Qdrant indexing on write:** When designpod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it.

---

## Implementation Notes for ctopod

1. **Per-persona Output Format Spec co-location:** designpod's AI Output Format Specs are committed to the same folder as each persona's charter. Filename convention: `[persona_id]-Output-Format-Spec-v1.0.md`. Implement write filter scoped to this filename pattern when designpod writes into `04_Personas/[NN]_[personaname]/` — designpod has no other write scope inside other persona folders.

2. **Figma source-of-truth:** Visual design artefacts live in Figma; the vault holds the specifications and acceptance criteria that reference Figma URLs. designpod's Agent-Architecture Specification must provision a Figma read/write tool alongside Qdrant retrieval; Qdrant indexing is on the markdown specifications, not on the Figma files themselves.

3. **Governance-visibility validation hook:** AI Output Format Specs must pass an ethicspod governance-visibility check before lock. Implementation: a validation tool that confirms the spec includes prominent visual treatment for source citations, confidence levels, and HITL actions per [[MindFleet-Architecture-Rules-v1.0]] Rule 5. Specs missing any of these elements are returned for revision.

4. **AI Interaction Design corpus is reference for all persona builds:** When ctopod produces Agent-Architecture Specifications, the per-persona Output Format Spec from designpod is a required input. The sequence is: charter locked → designpod produces Output Format Spec → ctopod produces Agent-Architecture Spec referencing both → build commences.

5. **Hardware target note:** designpod is deployed on M5/M4 MacBook Pro (Founder's device). Design work is intermittent (project-by-project, not continuous cadence), making the Founder's MBP an appropriate hardware target. Use the MBP-local Qdrant endpoint. Qwen2.5-14B-Instruct (Q4_K_M, MLX runtime) is the target model per [[designpod-Scope-v1.0]] §7.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for designpod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[designpod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements.
