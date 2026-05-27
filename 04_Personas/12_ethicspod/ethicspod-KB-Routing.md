---
title: ethicspod KB Routing v1.0
type: persona-kb-routing
persona_id: ethicspod
function_alignment: Cross-Function AI Governance
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[ethicspod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.1]]"
vault_path: Quintuple-KB/04_Personas/12_ethicspod/ethicspod-KB-Routing.md
tags: [persona-kb-routing, ethicspod, qdrant, vector-memory, audit-log]
---

# ethicspod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "ethicspod"
**STM Collection:** stm_ethicspod
**STM Retention:** 90 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — governance audit pattern recognition requires extended context)
**Audit Log Collection:** `audit_log` — ethicspod is one of two personas (with ctopod) with read access to this dedicated governance collection per [[Vector-Memory-Architecture-ADR-v1.0]] §5.4
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full | Always indexed; highest priority retrieval |
| `01_Canonical/Architecture/AI-Governance-Framework-v1.0.md` | **The governance mandate** — ethicspod's primary operational reference | **HARD DEPENDENCY**; ethicspod cannot operate without this document locked |
| `01_Canonical/Architecture/MindFleet-Architecture-Rules-v1.0.md` | The 7 rules ethicspod enforces | Primary rule set |
| `01_Canonical/Architecture/Vector-Memory-Architecture-ADR-v1.0.md` | Qdrant data handling — relevant for DPDPA monitoring of retrieval-layer events | Loaded at session start |
| `04_Personas/` | All 13 persona charters | ethicspod reads every charter as part of Charter Governance Review Mode |
| `07_Operations/Audit-Log/` | Primary audit log folder; ethicspod's operational home | Read-write authority |
| `07_Operations/Project-Tracking/` | All persona commission logs; input for Audit Monitoring Mode | Read access; aggregate input |
| `02_Functions/08_Legal-and-Governance/` | legalpod's function folder; governance policy reference | Standing reference |
| `04_Personas/12_ethicspod/` | Own charter, prompt, routing map | Self-model |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "ethicspod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start. **Audit Log collection access:** retrieval against the dedicated `audit_log` Qdrant collection is governed separately per [[Vector-Memory-Architecture-ADR-v1.0]] §5.4 and is restricted to ethicspod + ctopod.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `07_Operations/Decision-Log/` | Verifying that flagged violations have a Founder resolution entry; confirming access grants are logged before restricted access | Triggered by violation review and Cap-Table-Registry access verification |
| `02_Functions/03_Engineering-and-Technology/` | When reviewing ctopod build outputs for observability implementation compliance | Triggered by observability build-review events |
| `03_Verticals/` | When an incident involves a vertical-specific persona operation (Thaarai governance review) | Triggered by Thaarai incident events |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "ethicspod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

ethicspod has broader vault access than most personas given its horizontal governance mandate. **Restrictions that apply even to ethicspod:**

- `05_People/Founders/AG/Biology/` — Closed IP; Founder-only; no exceptions for governance purposes
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP; Founder-only
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — Closed IP; **ethicspod verifies that access grants are logged for this file but does not read the registry content itself** (financial data is not within ethicspod's governance review scope)
- ethicspod reads **access event metadata** for Closed IP files (that access happened, when, with what authorisation) but not the Closed IP content itself
- Any folder with `classification: Closed IP` without explicit access grant for ethicspod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. ethicspod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol — but for ethicspod's mandate, the relevant artefact is the access event metadata, not the underlying content.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `07_Operations/Audit-Log/` | All audit reports, governance health summaries, incident reports | Standing write authority — ethicspod's operational home |
| `04_Personas/[NN]_[personaname]/` | Governance Review Reports only (CLEAR or FLAG verdicts for each charter) — one document per charter | Scoped to `*-Governance-Review-Report-v*.md` filenames |
| `04_Personas/12_ethicspod/` | Own charter amendments (Tier 2 — Founder approval) | Self-amendments only |

> **Qdrant indexing on write:** When ethicspod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it. **Audit Log entries** are additionally indexed into the dedicated `audit_log` Qdrant collection per [[Vector-Memory-Architecture-ADR-v1.0]] §5.4.

---

## Implementation Notes for ctopod

1. **The `audit_log` collection is the operational heart of ethicspod.** Per [[Vector-Memory-Architecture-ADR-v1.0]] §5.4, this collection is separated from `quintuple_kb_vault`. ethicspod and ctopod are the only personas with retrieval access. Implement strict access control at the Qdrant collection level — no other persona ID should be able to query this collection regardless of payload filter.

2. **Cap-Table-Registry access metadata indexing:** Every Cap-Table-Registry access event (per cfopod's Capital Events Mode) must be indexed as an access event into the audit_log collection, separately from the Cap-Table-Registry content itself (which is never indexed). ethicspod's verification query: "for every Cap-Table-Registry access event in the past N days, is there a corresponding Decision-Log entry authorising the access within the prior 30 days?"

3. **Non-overridability enforcement at the orchestration layer:** ethicspod's escalation flags must route directly to the Founder, NOT through masterpod's filtering. Implementation: ethicspod's incident escalation tool calls bypass masterpod's standard routing layer and write directly to a Founder-monitored channel (e.g., dedicated Founder notification path). This is a Governance-First architectural commitment — masterpod must not have the technical capability to filter ethicspod's escalations.

4. **Deployment sequence — last persona deployed:** ethicspod monitors the complete system, not individual personas in isolation. Partial deployment (monitoring only some personas) is not architecturally coherent. Deployment requires all 12 functional personas to be live AND [[AI-Governance-Framework-v1.0]] to be locked AND Observability infrastructure to be operational. Sequence: 12 personas built → Framework locked → Observability live → ethicspod deployed last.

5. **Hardware target note:** ethicspod is deployed on Mac Mini Pro (persistent availability; Audit Monitoring Mode runs on weekly cadence; incidents require immediate response). Use the Mac Mini Pro Qdrant endpoint. Qwen2.5-72B-Instruct (Q4_K_M, MLX runtime) is the target model per [[ethicspod-Scope-v1.0]] §7. Same model class as legalpod and cfopod — governance precision at this level requires 72B depth.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for ethicspod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[ethicspod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements. Founder reviews ethicspod's spec directly given the absence of peer governance review for the horizontal governor.
