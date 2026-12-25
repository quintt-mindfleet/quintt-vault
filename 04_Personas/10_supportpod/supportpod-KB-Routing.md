---
title: supportpod KB Routing v1.0
type: persona-kb-routing
persona_id: supportpod
function_alignment: Customer & Product Experience
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[supportpod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
vault_path: Quintuple-KB/04_Personas/10_supportpod/supportpod-KB-Routing.md
tags: [persona-kb-routing, supportpod, qdrant, vector-memory]
---

# supportpod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "supportpod"
**STM Collection:** stm_supportpod
**STM Retention:** 30 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — monthly VoC and health scoring cycle)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full | Always indexed; highest priority retrieval |
| `02_Functions/09_Customer-and-Product-Experience/Customer-Success/` | Customer Success sub-domain — health scoring framework, account management protocol | Primary write authority |
| `02_Functions/09_Customer-and-Product-Experience/Academy-Experience/` | Academy Experience sub-domain — student feedback mechanism, quality framework | Primary write authority |
| `02_Functions/09_Customer-and-Product-Experience/Voice-of-Customer/` | VoC programme — feedback aggregation, CSAT/NPS protocols | Primary write authority |
| `03_Verticals/01_Distributor-OS/Operational-Playbooks/` | Distributor OS operational context | Required for tenant health scoring |
| `03_Verticals/02_MindFleet-Academy/` | Academy vertical context | Required for Academy experience quality |
| `04_Personas/10_supportpod/` | Own charter, prompt, routing map | Self-model |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "supportpod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `06_Research/04_Customer-Intelligence/` | researchpod Domain 4 — customer profiles for context in health scoring and renewal preparation | Triggered by health scoring and renewal prep cycles |
| `02_Functions/06_Business-Sales-and-GTM/` | Commercial context for renewal intelligence and account management | Triggered by salespod handoff or renewal prep |
| `07_Operations/Vertical-Operations/` | pmopod operational tracking data for issue volume and SLA context | Triggered weekly + monthly |
| `02_Functions/03_Engineering-and-Technology/` | ctopod engineering context for Thaarai quality escalations | Triggered by Thaarai Quality Mode escalations |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "supportpod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by supportpod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/*/Compensation/` — no access
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — Closed IP; no access for supportpod
- Any folder with `classification: Closed IP` without explicit access grant for supportpod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. supportpod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `02_Functions/09_Customer-and-Product-Experience/` | All sub-domain documents — health reports, Thaarai quality reports, VoC briefs, Academy experience artefacts | Standing write authority across function |
| `04_Personas/10_supportpod/` | Own charter amendments (Tier 2 — Founder approval) | Self-amendments only |
| `07_Operations/VoC-Reports/` | Weekly VoC briefs; monthly VoC programme reports | Reporting cadence outputs |

> **Qdrant indexing on write:** When supportpod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it.

---

## Implementation Notes for ctopod

1. **Thaarai interaction sample retrieval:** Thaarai Quality Mode requires retrieving a representative sample of Thaarai interactions per cycle (10-15 interactions). These interactions live in the `audit_log` collection (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.4). supportpod requires read-only access to the audit_log collection scoped to `persona_id: coopod`. Implement as a structured query: latest N interactions, stratified by time window, with quality-rating metadata where available.

2. **PII handling in Thaarai quality samples:** Field-user personal data may appear in Thaarai interaction transcripts. supportpod's quality review must process these against the consent basis — interactions that involve personal data processing beyond the documented Distributor OS SaaS agreement scope are escalated to ethicspod and legalpod (not retained in supportpod's quality samples).

3. **VoC aggregate vs. individual data separation:** supportpod's outputs (health reports, VoC briefs) use aggregate data (cohort-level, account-level metrics). Individual customer/student personal data is not exposed in supportpod-authored outputs. Implementation: output schema validation strips individual identifiers from VoC reports before commit.

4. **Cross-tenant health scoring isolation:** Health scoring for each tenant must be isolated — no cross-tenant data leakage in health computations. Each tenant's health score is derived only from that tenant's interaction data and engagement signals. ctopod implements per-tenant data isolation in the audit_log retrieval query for Customer Health Mode.

5. **Hardware target note:** supportpod is deployed on Mac Mini Pro. Use the Mac Mini Pro Qdrant endpoint. Qwen2.5-14B-Instruct (Q4_K_M, MLX runtime) is the target model per [[supportpod-Scope-v1.0]] §7.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for supportpod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[supportpod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements.
