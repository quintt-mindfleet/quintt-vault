---
title: researchpod KB Routing v1.0
type: persona-kb-routing
persona_id: researchpod
function_alignment: Research & Intelligence
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[researchpod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.0]]"
vault_path: Quintuple-KB/04_Personas/02_researchpod/researchpod-KB-Routing.md
tags: [persona-kb-routing, researchpod, qdrant, vector-memory]
---

# researchpod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "researchpod"
**STM Collection:** stm_researchpod
**STM Retention:** 60 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — Standing Index maintenance benefits from prior-cycle context)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full | Always indexed; highest priority retrieval |
| `01_Canonical/Architecture/` | Houses [[MindFleet-Architecture-Rules-v1.0]] and [[AI-Governance-Framework-v1.0]] | Loaded at session start |
| `06_Research/` | Own function; all seven domain folders | Authoritative read-write across all Standing Indexes, Initiative Packages, and briefing history |
| `02_Functions/02_Research-and-Intelligence/` | Own blueprint, child documents, commissioning protocol | Function doctrine and methodology |
| `04_Personas/02_researchpod/` | Own charter, prompt, routing map | Self-model |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "researchpod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `03_Verticals/` | Domain 3 (Vertical Intelligence) and Domain 5 (Edu-OS Reconnaissance) — vertical-specific context | Triggered by vertical intelligence cycles |
| `02_Functions/01_Strategy-and-Capital/` | Initiative Packages commissioned by masterpod requiring strategic context | Triggered by Tier 1 commissions |
| `02_Functions/08_Legal-and-Governance/` | Domain 2 (Regulatory Monitoring) outputs consumed by legalpod; regulatory compliance context | Triggered by Domain 2 production cycle |
| `02_Functions/03_Engineering-and-Technology/` | Domain 6 flag routing — existing architectural decisions provide context for technical flag classification | Triggered by Technical Handoff Mode |
| `07_Operations/Retrospectives/` | Domain 7 (Organisational Learning) — pmopod retrospective artefacts; primary input for Pattern Library synthesis | Triggered by pmopod retrospective commit + monthly synthesis |
| `07_Operations/Decision-Log/` | Context-building for Initiative Packages; understanding which decisions the intelligence is meant to inform | Triggered by Initiative Package production |
| `02_Functions/05_Finance-and-Capital-Operations/` | When commissioned by cfopod or masterpod for Series A investor intelligence or capital-context research (read access to non-cap-table sections only) | Triggered by fundraising-cycle commissions |
| All other `02_Functions/` sub-folders | When commissioned by the respective function's persona for domain-specific intelligence | Triggered per-commission |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "researchpod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by researchpod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/` — researchpod has no standing access to team member personal records; any people-data intelligence request (e.g., hiring market benchmarks) uses public data only, not internal HR records
- `02_Functions/05_Finance-and-Capital-Operations/Cap-Table/` — cap table and equity details; read access only when explicitly commissioned by cfopod or masterpod for a specific purpose
- Any folder with `classification: Closed IP` in frontmatter without explicit access grant for researchpod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. researchpod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `06_Research/` | All seven domain folders — all Standing Indexes, Initiative Packages, briefing artefacts | Standing write authority across function |
| `02_Functions/02_Research-and-Intelligence/` | Own blueprint child documents, commissioning protocol, output standards | Function-doctrine write authority |
| `04_Personas/02_researchpod/` | Own charter amendments (Tier 2 — Founder approval) | Self-amendments only |
| `07_Operations/Research-Briefings/` | Weekly, monthly, and quarterly Cadence Briefings | Briefing cadence outputs |

> **Qdrant indexing on write:** When researchpod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it.

---

## Implementation Notes for ctopod

1. **Standing Index versioning:** Standing Indexes are living documents that grow over time. ctopod's indexing pipeline must support re-indexing a single document (replacing prior chunks for that `source_path` + `doc_hash` combination) without polluting the collection with stale embeddings. Implementation: on commit, delete prior chunks for the same `source_path` before indexing the new version.

2. **External signal sourcing — outside Qdrant:** A substantial fraction of researchpod's inference-time inputs are external (web search, regulatory publications, academic databases, GitHub release notes, model release announcements). These are not indexed in Qdrant. The Agent-Architecture Specification must provision web-search and structured-source-monitoring tools alongside Qdrant retrieval.

3. **Domain 6 flag log as rolling weekly index:** `06_Research/06_Academic-and-Technical-Research/Weekly-Flags/` is indexed as a rolling weekly log rather than separate per-flag documents. Implement as a single document per ISO week with append-on-commit semantics; re-index the weekly document on each append.

4. **Business contact DPDPA flag:** All chunks indexed from Domain 4 or 5 Standing Indexes that contain individual contact details (name, role, institution, contact) carry the `dpdpa_contains_personal_data: true` flag in the chunk payload — even though the consent basis is legitimate use, not consent. Retention removal at Standing Index maintenance cycles applies per [[Vector-Memory-Architecture-ADR-v1.0]] §6.

5. **Hardware target note:** researchpod is deployed on Mac Mini Pro (dedicated; runs on cadence — weekly briefings Monday morning — and requires hardware available independently of the Founder's MBP). Use the Mac Mini Pro Qdrant endpoint. Qwen2.5-72B-Instruct (Q4_K_M, MLX runtime) is the target model per [[researchpod-Scope-v1.0]] §7.1.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for researchpod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[researchpod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements.
