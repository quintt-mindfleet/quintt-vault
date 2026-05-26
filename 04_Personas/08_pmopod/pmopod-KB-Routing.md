---
title: pmopod KB Routing v1.0
type: persona-kb-routing
persona_id: pmopod
function_alignment: Operations & PMO
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[pmopod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.0]]"
vault_path: Quintuple-KB/04_Personas/08_pmopod/pmopod-KB-Routing.md
tags: [persona-kb-routing, pmopod, qdrant, vector-memory]
---

# pmopod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "pmopod"
**STM Collection:** stm_pmopod
**STM Retention:** 90 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — portfolio tracking requires extended operational context)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full | Always indexed; highest priority retrieval |
| `07_Operations/` | Own function; authoritative read-write for all sub-folders | Primary function corpus — Decision-Log, Project-Tracking, Retrospectives, Meeting-Notes, Portfolio-Views |
| `02_Functions/` | All function blueprints | pmopod must understand every function's commitments to track them |
| `08_Templates/` | Template library | pmopod maintains and references PMO templates |
| `03_Verticals/` | All vertical operational contexts | Required for Vertical Operations Management sub-domain |
| `04_Personas/08_pmopod/` | Own charter, prompt, routing map | Self-model |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "pmopod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `04_Personas/` | AI Persona Operations Monitoring — tracking commission cycles across all personas | Triggered by commission events |
| `05_People/` | Team capacity context (public records only) | Triggered by resource state inquiries |
| `06_Research/07_Organisational-Learning/` | Feeding retrospective outputs to researchpod Domain 7 | Triggered post-retrospective |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "pmopod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by pmopod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/*/Compensation/` — no standing access; compensation is chropod + Founder territory
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — Closed IP; no access for pmopod
- Any folder with `classification: Closed IP` without explicit access grant for pmopod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. pmopod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `07_Operations/` | All sub-folders — Decision-Log, Project-Tracking, Portfolio-Views, Retrospectives, Meeting-Notes, AI-Persona-Commission-Log | Standing write authority across function |
| `04_Personas/08_pmopod/` | Own charter amendments (Tier 2 — Founder approval) | Self-amendments only |
| `08_Templates/` | PMO templates — RAID Log Template, Project Charter Template, Programme Retrospective Template | Template maintenance scope |

> **Qdrant indexing on write:** When pmopod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it.

---

## Implementation Notes for ctopod

1. **AI-Persona-Commission-Log indexing:** The commission log is high-velocity in operation — many small entries per day. Implement append-friendly indexing: per-commission entries as discrete chunks; weekly summary rollup as a separate chunk for fast portfolio-view retrieval. Avoid re-indexing the entire log on every commit.

2. **Decision-Log as canonical audit substrate:** `07_Operations/Decision-Log/` is the primary audit trail for the entire MindFleet for Quintuple installation. Index entries with high recall priority — every Decision-Log entry should be retrievable by date, decision domain, and persona referenced. ethicspod and cfopod both reference Decision-Log entries for compliance verification (cap-table access authorisation entries; Capital Events Mode grants).

3. **Portfolio-View versioning:** Monday portfolio views are versioned by ISO week. The current week's view is the active retrieval target for masterpod's Synthesis Mode. Implement view chunks with `iso_week` metadata so masterpod can filter to "latest portfolio view" reliably.

4. **Manual-to-automated migration path (v1.0 → v2.0):** AI Persona Operations Monitoring is manual in v1.0. In v2.0, the commission log feeds from ctopod's observability infrastructure rather than manual entry. The KB-Routing for v2.0 will add a direct connection between the `audit_log` Qdrant collection and pmopod's commission log — design the v1.0 schema to be forward-compatible (same field names, same chunk structure).

5. **Hardware target note:** pmopod is deployed on Mac Mini Pro (persistent availability; weekly Monday cadence). Use the Mac Mini Pro Qdrant endpoint. Qwen2.5-14B-Instruct (Q4_K_M, MLX runtime) is the target model per [[pmopod-Scope-v1.0]] §7. 14B is appropriate for the coordination and tracking workload — 72B would be over-provisioned.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for pmopod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[pmopod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements.
