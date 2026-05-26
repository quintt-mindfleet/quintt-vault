---
title: legalpod KB Routing v1.0
type: persona-kb-routing
persona_id: legalpod
function_alignment: Legal & Governance
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[legalpod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.0]]"
vault_path: Quintuple-KB/04_Personas/09_legalpod/legalpod-KB-Routing.md
tags: [persona-kb-routing, legalpod, qdrant, vector-memory]
---

# legalpod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "legalpod"
**STM Collection:** stm_legalpod
**STM Retention:** 60 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — compliance calendar tracking requires month-over-month context)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full | Always indexed; highest priority retrieval |
| `01_Canonical/Architecture/` | Houses [[MindFleet-Architecture-Rules-v1.0]] and [[AI-Governance-Framework-v1.0]] — both legalpod primary references | Loaded at session start |
| `02_Functions/08_Legal-and-Governance/` | Own function folder; all seven legal sub-domain folders | legalpod is the authoritative reader of this entire folder |
| `04_Personas/09_legalpod/` | Own persona charter, prompt, and KB routing map | Self-model |
| `04_Personas/` | All 13 persona charters | Required for AI Governance Mode (§5.3) — legalpod must read every charter's §9 for DPDPA review |
| `03_Verticals/` | All vertical contexts (Distributor OS, Academy, Collections OS, Pharma OS, Clinic OS, Edu OS) | Required for Vertical Regulatory Compliance sub-domain |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "legalpod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `02_Functions/04_People-and-Education/` | When authoring employment instruments or POSH policy (employment law interface with chropod) | Triggered by Contract and Instrument Mode for HR-adjacent instruments |
| `02_Functions/05_Finance-and-Capital-Operations/` | When authoring cap table instruments or statutory compliance documents (co-ownership with cfopod) | Triggered by Contract and Instrument Mode for cap-table events |
| `02_Functions/06_Business-Sales-and-GTM/` | When authoring commercial contract instruments for Academy or Distributor OS (commission from salespod/cmopod) | Triggered by Contract and Instrument Mode for commercial agreements |
| `06_Research/02_Regulatory-Monitoring/` | When operating in Regulatory Intelligence Mode (§5.4) — existing regulatory research retrieval | Triggered by Regulatory Intelligence Mode |
| `07_Operations/Decision-Log/` | All material decisions with legal implications; Compliance Monitoring Mode dependency | Triggered weekly by Compliance Monitoring Mode |
| `05_People/` | When preparing employment instruments — public records only (name, role, start date); not performance records or compensation history | Triggered by Contract and Instrument Mode for employment instruments |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "legalpod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by legalpod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/*/Compensation/` — salary and compensation records; legalpod accesses compensation only when explicitly required for a specific legal instrument (e.g., termination settlement) and with Founder-granted access for that specific instrument
- `05_People/*/Performance/` — performance records; legalpod has no standing access; accessed only for specific legal matters (e.g., performance-related termination) with explicit Founder access grant
- Any folder with `classification: Closed IP` in frontmatter without an explicit access grant for legalpod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. legalpod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `02_Functions/08_Legal-and-Governance/` | All sub-domain documents authored by legalpod; full write access to own function folder | Standing write authority |
| `04_Personas/09_legalpod/` | Own charter amendments (Tier 2 — Founder approval required) | Self-amendments only via Founder-approved Tier 2 |
| `04_Personas/[NN]_[personaname]/` | Governance Review Report only (§5.3 output) — one document per charter; read-write for that specific file | Scoped to the single Governance Review Report per charter |
| `07_Operations/Project-Tracking/Compliance-Briefings/` | Weekly compliance briefings committed here | Weekly Compliance Monitoring Mode output |
| `01_Canonical/Architecture/` | [[AI-Governance-Framework-v1.0]] co-authoring only — with Founder co-author designation | Co-authoring scope only; no other canonical document writes |

> **Qdrant indexing on write:** When legalpod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it.

---

## Implementation Notes for ctopod

1. **Standing Compliance Calendar availability:** legalpod's Compliance Monitoring Mode runs weekly (Monday) AND on-event when new decisions create new obligations. The Mac Mini Pro Qdrant instance must remain online 24/7 to honour the on-event trigger latency requirement (compliance alerts within 7 days of deadline cannot tolerate a hardware downtime gap).

2. **Charter Governance Review Report write scope:** legalpod has write access to `04_Personas/[NN]_[personaname]/` for ONE document per charter — the Governance Review Report. This is not full write access to other personas' folders. Implement as a write filter scoped to filenames matching `*-Governance-Review-Report-v*.md` within those folders.

3. **AI-Governance-Framework-v1.0 co-author write access:** Writes to `01_Canonical/Architecture/AI-Governance-Framework-v1.0.md` must require an additional check that the commit metadata includes Founder co-author designation. No solo legalpod writes to canonical architecture.

4. **Hardware target note:** legalpod is deployed on Mac Mini Pro (persistent 24/7 availability required). Use the Mac Mini Pro Qdrant endpoint. The 72B model (Qwen2.5-72B-Instruct, Q4_K_M, MLX runtime) should also be hosted on the Mac Mini Pro per [[legalpod-Scope-v1.0]] §7.1.

5. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for legalpod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[legalpod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements.
