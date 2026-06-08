---
title: cfopod KB Routing v1.0
type: persona-kb-routing
persona_id: cfopod
function_alignment: Finance & Capital Operations
status: locked
version: v1.0
canon_version: v1.0
last_updated: 2026-06-08
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[cfopod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
vault_path: Quintuple-KB/04_Personas/05_cfopod/cfopod-KB-Routing.md
tags: [persona-kb-routing, cfopod, qdrant, vector-memory]
---

# cfopod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "cfopod"
**STM Collection:** stm_cfopod
**STM Retention:** 60 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — monthly financial cycle tracking)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full | Always indexed; highest priority retrieval |
| `01_Canonical/Architecture/` | Houses [[MindFleet-Architecture-Rules-v1.0]] and [[AI-Governance-Framework-v1.0]] | Loaded at session start |
| `02_Functions/05_Finance-and-Capital-Operations/` | Own function; authoritative read-write for all six sub-domains | Primary function corpus (note: Cap-Table-Registry under Investor-Relations is excluded from indexing per §6.3 / Closed IP) |
| `04_Personas/05_cfopod/` | Own charter, prompt, routing map | Self-model |
| `07_Operations/Decision-Log/` | Financial decision history | cfopod reads for context and writes financial decision entries |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "cfopod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `02_Functions/01_Strategy-and-Capital/` | Financial Intelligence Mode commissions from masterpod; strategic financial context | Triggered by masterpod commissions |
| `02_Functions/04_People-and-Education/` | Payroll interface with chropod; headcount plan for burn model | Triggered by payroll cycle (monthly) and headcount events |
| `02_Functions/03_Engineering-and-Technology/` | Engineering capex tracking; hardware acquisition cost registration | Triggered by capex events |
| `03_Verticals/` | Per-vertical P&L tracking; vertical activation cost modelling | Triggered by vertical activation cost modelling |
| `02_Functions/08_Legal-and-Governance/` | Capital event instrument coordination with legalpod; statutory compliance calendar handoff points | Triggered by capital events and compliance calendar reconciliation |
| `06_Research/01_Market-Intelligence/` | Investor landscape intelligence from researchpod; Series A preparation context | Triggered by Series A preparation cycle |
| `06_Research/03_Vertical-Intelligence/` | Vertical market sizing data for financial models | Triggered by vertical activation cost or Series A modelling |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "cfopod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by cfopod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/*/Compensation/` — salary and compensation data; cfopod accesses this only via the chropod payroll interface (structured input received from chropod); no standing direct access to individual compensation records
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — **Closed IP; Founder-only access by default. cfopod accesses ONLY when Founder has explicitly granted Capital Events Mode access for a specific event. This access grant must be committed to `07_Operations/Decision-Log/` before cfopod reads the file. Not indexed in Qdrant; direct vault retrieval only.**
- Any folder with `classification: Closed IP` without explicit access grant for cfopod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. cfopod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `02_Functions/05_Finance-and-Capital-Operations/` | All sub-domain documents — models, compliance calendar, invoicing records, payroll register | Standing write authority across the function (excluding Cap-Table-Registry which is governed separately) |
| `04_Personas/05_cfopod/` | Own charter amendments (Tier 2 — Founder approval) | Self-amendments only |
| `07_Operations/Decision-Log/` | Financial decision entries | Append-only financial decisions |
| `07_Operations/Financial-Briefings/` | Weekly state briefings, monthly statutory briefings, financial intelligence packages | Cadence outputs |
| `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` | Write access ONLY during Founder-authorised Capital Events Mode; access grant logged in Decision-Log before any read or write | Event-bounded; never standing |

> **Qdrant indexing on write:** When cfopod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it. **Exception:** Cap-Table-Registry commits are excluded from Qdrant indexing per §6.3 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1.

---

## Implementation Notes for ctopod

1. **Special access protocol for [[Cap-Table-Registry-v1.0]]:** cfopod may access this Closed IP document ONLY when the Founder has granted Capital Events Mode access via a Decision-Log entry. Access is via direct vault retrieval (not Qdrant). ctopod must implement this access as a conditional direct-file-read, not a Qdrant query. Implementation requirements:
   - Pre-read check: scan `07_Operations/Decision-Log/` for an active Capital Events Mode access grant authorising cfopod for the specific event; if not found, refuse the access and emit an escalation log entry
   - Per-access logging: every successful access is logged to `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Access-Log/` with timestamp, triggering event, and Decision-Log entry reference
   - No Qdrant indexing: the Cap-Table-Registry document and its access log are excluded from `quintuple_kb_vault` indexing at the pipeline layer
   - ethicspod alert: every access event is mirrored to the `audit_log` collection for ethicspod's Audit Monitoring Mode

2. **Compensation file access via chropod payroll interface only:** cfopod has no standing access to `05_People/*/Compensation/`. The payroll cycle delivers structured compensation inputs from chropod as a payload (not a vault retrieval). Implementation: cfopod's tools include a `receive_payroll_inputs` function callable only when chropod has committed a payroll-input package to the agreed handoff path; cfopod does not read `05_People/*/Compensation/` directly.

3. **Actuals-vs-projections labelling enforcement:** Financial briefings and Initiative Packages must enforce the actuals-vs-projections label rule at output time. Implementation suggestion: output schema validation that rejects any unlabelled numerical figure in the briefing body before commit. This is an architectural enforcement of Output Standard #1.

4. **Statutory filing log indexing:** `02_Functions/05_Finance-and-Capital-Operations/Statutory-Compliance/Filing-Log/` entries are the primary evidence for Series A due diligence. Index these with high recall — every filing entry should be retrievable by obligation type, period, and date. Suggest separate filter index on `dpdpa_contains_personal_data: false` for fast statutory-compliance retrieval without DPDPA scope considerations.

5. **Hardware target note:** cfopod is deployed on Mac Mini Pro (persistent availability; Statutory Monitoring Mode runs on monthly cadence; Financial State Mode must be available for any Founder query at any time). Use the Mac Mini Pro Qdrant endpoint. Qwen2.5-72B-Instruct (Q4_K_M, MLX runtime) is the target model per [[cfopod-Scope-v1.0]] §7.1.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for cfopod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[cfopod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements.
