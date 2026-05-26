---
title: chropod KB Routing v1.0
type: persona-kb-routing
persona_id: chropod
function_alignment: People & Education
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[chropod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.0]]"
vault_path: Quintuple-KB/04_Personas/04_chropod/chropod-KB-Routing.md
tags: [persona-kb-routing, chropod, qdrant, vector-memory]
---

# chropod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "chropod"
**STM Collection:** stm_chropod
**STM Retention:** 30 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — monthly payroll and HR cycle)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full | Always indexed; highest priority retrieval |
| `01_Canonical/Architecture/` | Houses [[MindFleet-Architecture-Rules-v1.0]] and [[AI-Governance-Framework-v1.0]] | Loaded at session start |
| `02_Functions/04_People-and-Education/` | Own function; authoritative read-write for all sub-domains | Primary function corpus |
| `03_Verticals/02_MindFleet-Academy/` | Academy vertical | chropod is the operational owner of this vertical folder |
| `04_Personas/04_chropod/` | Own charter, prompt, routing map | Self-model |
| `05_People/` | All team member records | chropod is the primary consumer of this folder |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "chropod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `02_Functions/08_Legal-and-Governance/Employment-Law/` | When operating on employment instruments, POSH policy, contractor agreements | Triggered by Talent & Capability Mode and onboarding events |
| `02_Functions/08_Legal-and-Governance/Data-Privacy/` | When processing student or employee personal data; DPDPA consent verification | Triggered by any personal-data operation |
| `02_Functions/03_Engineering-and-Technology/` | When operating on Engineering Capability Framework (co-authored with ctopod) | Triggered by ctopod co-authoring or engineering-track gate events |
| `06_Research/05_Edu-OS-Reconnaissance/` | When Academy market intelligence from researchpod Domain 5 is relevant to delivery planning or college pipeline | Triggered by Academy operational planning |
| `06_Research/07_Organisational-Learning/` | When producing capability development assessments; feeds researchpod Domain 7 | Triggered by Talent & Capability Mode and L&D events |
| `07_Operations/Founder-1-1s/` | When preparing context for Founder 1:1 discussions on people matters | Triggered by 1:1 prep |
| `07_Operations/Decision-Log/` | When referencing prior decisions on compensation, hiring, or structure | Triggered by hiring or compensation events |
| `04_Personas/` | When onboarding a new team member to their persona track context | Triggered by onboarding |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "chropod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by chropod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/*/Compensation/` — Salary and compensation records accessible only for payroll data preparation and compensation review events; not for general query or reporting aggregation beyond anonymised metrics
- `02_Functions/05_Finance-and-Capital-Operations/Cap-Table/` — Cap table and equity details are cfopod territory; chropod accesses equity information only when preparing ESOP documentation with explicit Founder authorisation
- `02_Functions/04_People-and-Education/POSH/Complaint-Case-Files/` — POSH complaint records are ICC-held only; outside chropod AI inference scope entirely
- Any folder with `classification: Closed IP` in frontmatter without explicit access grant for chropod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. chropod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `02_Functions/04_People-and-Education/` | All sub-domain documents authored by chropod | Standing write authority across People function |
| `03_Verticals/02_MindFleet-Academy/Cohort-Records/` | All Academy delivery records — attendance, completion, certificates | Per-cohort write scope |
| `05_People/` | Team member records — role charter, KRA, performance records, L&D completion, compliance status | Per-employee write scope; compensation files excluded |
| `04_Personas/04_chropod/` | Own charter amendments (Tier 2 — Sharmila + Founder approval) | Self-amendments only |
| `07_Operations/People-Reports/` | Monthly, quarterly, and annual people reports | Reporting cadence outputs |
| `07_Operations/Project-Tracking/People-Briefings/` | Weekly People Operations Briefings | Weekly operations output |

> **Qdrant indexing on write:** When chropod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it.

---

## Implementation Notes for ctopod

1. **Compensation file exclusion at write layer:** chropod has write access to `05_People/` for team member records, but `05_People/*/Compensation/` is excluded from chropod's write scope. Implement a write filter that rejects any chropod write to filenames or subpaths matching `*/Compensation/*`.

2. **POSH complaint case-file blockade:** `02_Functions/04_People-and-Education/POSH/Complaint-Case-Files/` is excluded from chropod indexing AND retrieval at the pipeline layer. Even if a vault document under this path has `chropod` listed in `persona_routing`, the indexing pipeline must skip it. This is an architectural boundary, not a routing one.

3. **Compensation review event-based access:** When the Founder authorises a compensation review event (recorded in `07_Operations/Decision-Log/`), ctopod must implement a time-bounded retrieval grant for chropod against `05_People/*/Compensation/` for the duration of that event. Implementation: conditional direct-file-read with audit log entry; not a Qdrant query expansion.

4. **Academy cohort data DPDPA flag:** All chunks indexed from `03_Verticals/02_MindFleet-Academy/Cohort-Records/` containing student personal data must carry the `dpdpa_contains_personal_data: true` flag in the chunk payload. This flag governs retention and erasure handling per [[Vector-Memory-Architecture-ADR-v1.0]] §6.

5. **Hardware target note:** chropod is deployed on M5/M4 MacBook Pro (Sharmila's primary working device). Use the MBP-local Qdrant endpoint, not the Mac Mini Pro server endpoint. Qwen2.5-14B-Instruct (Q4_K_M, MLX runtime) is the target model per [[chropod-Scope-v1.0]] §7.1.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for chropod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[chropod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements.
