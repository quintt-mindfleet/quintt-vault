---
title: salespod KB Routing v1.0
type: persona-kb-routing
persona_id: salespod
function_alignment: Business / Sales / GTM
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[salespod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
vault_path: Quintuple-KB/04_Personas/06_salespod/salespod-KB-Routing.md
tags: [persona-kb-routing, salespod, qdrant, vector-memory]
---

# salespod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "salespod"
**STM Collection:** stm_salespod
**STM Retention:** 30 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — pipeline cycle context)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full | Always indexed; highest priority retrieval |
| `02_Functions/06_Business-Sales-and-GTM/` | Own function; authoritative read-write | Primary function corpus — sub-domains 1–5 |
| `03_Verticals/01_Distributor-OS/Commercial-Reference/` | Distributor OS commercial pack — plans, ROI calculator, demo framework, objection library | Required for Distributor OS sales motion |
| `03_Verticals/02_MindFleet-Academy/College-Partnerships/` | Academy B2B commercial pack — MoU template, decision-maker mapping, proposal framework | Required for Academy B2B sales motion |
| `04_Personas/06_salespod/` | Own charter, prompt, routing map | Self-model |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "salespod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `06_Research/04_Customer-Intelligence/` | Domain 4 — college and distributor prospect profiles; standing read for pipeline qualification | Triggered weekly during active sales cycle |
| `06_Research/05_Edu-OS-Reconnaissance/` | Academy competitor intelligence; state-level education landscape | Triggered by Academy B2B opportunity preparation |
| `02_Functions/05_Finance-and-Capital-Operations/` | Unit economics, pricing parameters, payback period data for commercial negotiation | Triggered by commercial negotiation preparation |
| `02_Functions/07_Operations-and-PMO/` | Onboarding handoff playbooks for Closed Won transitions | Triggered by Closed Won events |
| `04_Personas/07_cmopod/` | Proof assets, content, brand-approved messaging | Triggered by outreach drafting |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "salespod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by salespod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/` individual records — no standing access; salespod uses public team context only
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — Closed IP; no access for salespod
- Any folder with `classification: Closed IP` without explicit access grant for salespod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. salespod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `02_Functions/06_Business-Sales-and-GTM/` | All sub-domain documents — pipeline records, demo framework, objection library, proposal templates | Standing write authority across function |
| `04_Personas/06_salespod/` | Own charter amendments (Tier 2 — Founder (interim) + Founder approval) | Self-amendments only |
| `06_Research/04_Customer-Intelligence/` | Pipeline-feedback annotations on prospect profiles (e.g., decision-maker confirmed, deal lost reason) | Co-write scope with researchpod; salespod writes feedback, researchpod owns the canonical profile |

> **Qdrant indexing on write:** When salespod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it.

---

## Implementation Notes for ctopod

1. **CRM integration:** salespod's primary commercial truth lives in an external CRM (selection per [[CRM-Selection-and-Setup-v1.0]] — P0). The Agent-Architecture Specification must provision a CRM read/write tool alongside Qdrant retrieval. salespod's pipeline-state retrievals should be CRM-live, not vault-cached.

2. **Co-located deployment with cmopod:** salespod and cmopod both run on the Founder (interim)'s M5/M4 MBP. Implement model loading/unloading to avoid simultaneous 14B model VRAM contention. Sequenced inference (one persona active at a time) is acceptable for v1.0 cadence; concurrent inference may require the lower-VRAM alternative (Llama-3.1-8B) for one of the two.

3. **B2B vs. B2C consent enforcement:** Academy B2C enrollment pipeline must enforce the consent instrument gate. Implementation: salespod's `confirm_enrollment` tool checks for either (a) signed [[Academy-Enrollment-Agreement-v1.0]] OR (b) interim written confirmation in the consent log, before allowing CRM stage advancement to Payment Received. Refusal triggers escalation per the prompt's escalation protocol.

4. **Researchpod feedback writeback:** salespod's annotations on prospect profiles (`06_Research/04_Customer-Intelligence/`) feed back into researchpod's Standing Index maintenance cycle. Implement as commit-with-author-tag so researchpod can identify salespod-sourced feedback during weekly Index updates.

5. **Hardware target note:** salespod is deployed on M5/M4 MacBook Pro (the Founder (interim)'s device; salespod and cmopod co-located on same hardware). Use the MBP-local Qdrant endpoint. Qwen2.5-14B-Instruct (Q4_K_M, MLX runtime) is the target model per [[salespod-Scope-v1.0]] §7.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for salespod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[salespod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements.
