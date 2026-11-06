---
title: ctopod KB Routing v1.0
type: persona-kb-routing
persona_id: ctopod
function_alignment: Engineering & Technology
status: locked
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[ctopod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
vault_path: Quintuple-KB/04_Personas/03_ctopod/ctopod-KB-Routing.md
tags: [persona-kb-routing, ctopod, qdrant, vector-memory]
---

# ctopod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "ctopod"
**STM Collection:** stm_ctopod
**STM Retention:** 60 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — build stream tracking across sprint cycles)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full | Always indexed; highest priority retrieval |
| `01_Canonical/Architecture/` | **ctopod's highest-priority primary folder**: all ADRs, [[MindFleet-Architecture-Rules-v1.0]], [[AI-Governance-Framework-v1.0]], [[Vector-Memory-Architecture-ADR-v1.0]] | ctopod reads this folder before any architectural decision |
| `02_Functions/03_Engineering-and-Technology/` | Own function; authoritative read-write | Primary function corpus |
| `02_Functions/03_Engineering-and-Technology/00_Function-Overview/` | Blueprint, capability framework, folder taxonomy | Function-level governance documents |
| `02_Functions/03_Engineering-and-Technology/01_Standards/` | Technical standards, build discipline | Mandatory engineering practices |
| `02_Functions/03_Engineering-and-Technology/02_Architecture-Decisions/` | All ADRs | Architectural decision records |
| `02_Functions/03_Engineering-and-Technology/03_Design-Documents/` | System design docs | Living architecture documents |
| `02_Functions/03_Engineering-and-Technology/04_Infrastructure/` | Company-wide infrastructure | AWS, cloud, hosting decisions |
| `02_Functions/03_Engineering-and-Technology/05_Audits-and-Assessments/` | Audit results, findings | Evidence artifacts |
| `02_Functions/03_Engineering-and-Technology/07_Programme/` | Delivery programme docs | Roadmaps, status, linkage |
| `02_Functions/03_Engineering-and-Technology/08_Products/` | Product-specific technical docs | MindFleet Academy, AgriFly, Distributor OS, Edu-OS |
| `02_Functions/03_Engineering-and-Technology/10_Runbooks/` | Operational runbooks | Step-by-step procedures |
| `04_Personas/03_ctopod/` | Own charter, prompt, routing map | Self-model |
| `04_Personas/` | All persona charters | ctopod reads every charter for Agent Architecture Specification Mode |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "ctopod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `02_Functions/01_Strategy-and-Capital/` | When receiving masterpod Orchestration Mode directives requiring strategy context | Triggered by masterpod-routed build directives |
| `02_Functions/04_People-and-Education/` | Engineering Capability Framework co-authoring with chropod; engineering onboarding protocol | Triggered by capability framework events |
| `02_Functions/05_Finance-and-Capital-Operations/` | Capital requests for hardware/tooling; budget constraint context from cfopod | Triggered by hardware acquisition events |
| `02_Functions/08_Legal-and-Governance/` | Security framework co-authoring with legalpod; DPDPA data architecture constraints | Triggered by security framework or DPDPA review events |
| `03_Verticals/` | Per-vertical build requirements when configuring the shared core for a new vertical | Triggered by vertical activation builds |
| `06_Research/06_Academic-and-Technical-Research/` | Domain 6 technical flag responses from researchpod — technical landscape assessment | Triggered weekly by Technical Handoff Mode |
| `07_Operations/Decision-Log/` | Engineering decision history; prior ADR context for new architectural questions | Triggered by architectural questions or ADR authoring |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "ctopod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by ctopod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/*/Compensation/` — no standing access; compensation is chropod + Founder territory
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — Closed IP; no access for ctopod
- Any folder with `classification: Closed IP` without explicit access grant for ctopod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. ctopod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `01_Canonical/Architecture/` | ADRs that Mano co-authors with ctopod; Founder approves before commit for canonical ADRs | Tier 2 / 3 governance applies |
| `02_Functions/03_Engineering-and-Technology/` | All sub-domain documents — standards, build discipline, AI/ML infrastructure specs, capability framework | Standing write authority across function |
| `04_Personas/[NN]_[personaname]/` | Agent-Architecture Specifications for each persona (one spec per persona folder) | Scoped to `*-Agent-Architecture-Spec-v*.md` filenames |
| `04_Personas/03_ctopod/` | Own charter amendments (Tier 2 — Mano + Founder approval) | Self-amendments only |
| `07_Operations/Project-Tracking/Engineering-Build-Status/` | Weekly build status reports | Cadence output |

> **Qdrant indexing on write:** When ctopod commits a document to a folder within its write access, ctopod's own indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it. **Note:** ctopod is the operator of the indexing pipeline itself — a recursive responsibility per [[ctopod-Scope-v1.0]] §10.4.

---

## Implementation Notes for ctopod

1. **ctopod is the operator of its own retrieval infrastructure.** ctopod maintains the indexing pipeline, Qdrant collection schema, embedding model deployment, and audit log infrastructure that this KB-Routing file describes. The recursive relationship is explicit: ctopod's deployment readiness depends on the same infrastructure ctopod is responsible for building. Hardware Readiness Mode (§5.4 of Scope) is the activation gate.

2. **First-deployed-persona priority:** ctopod must be the first persona operationally deployed among the 13 — because ctopod builds all 12 others. Its deployment readiness determines the build timeline for the entire MindFleet for Quintuple installation. P0 child documents (Technical-Standards-and-Practices, Build-Discipline-Framework, AI-ML-Infrastructure-Architecture) plus the two peer canonical documents (MindFleet-Architecture-Rules, Vector-Memory-Architecture-ADR) are the build gates.

3. **Agent-Architecture Specification co-location:** Specs are committed to the same folder as the persona charter (`04_Personas/[NN]_[personaname]/`). Filename convention: `[persona_id]-Agent-Architecture-Spec-v1.0.md`. Frontmatter includes `charter_version: v1.0` to bind the spec to a specific charter version; if the charter is amended (Major), the spec must be re-authored against the new version before any build action proceeds.

4. **Audit log collection is structurally separate:** The `audit_log` Qdrant collection is ctopod-maintained but ethicspod-owned for retrieval. Per [[Vector-Memory-Architecture-ADR-v1.0]] §5.4, write access is restricted to ctopod + ethicspod; no other persona has broad read access. ADR governance requires Mano-reviewed schema changes for audit_log just as for quintuple_kb_vault.

5. **Hardware target note:** ctopod is deployed on Mac Mini Pro (dedicated; ctopod is Mano's daily working tool — available on his primary device alongside general inference). Use the Mac Mini Pro Qdrant endpoint. Qwen2.5-Coder-32B-Instruct (Q4_K_M, MLX runtime) is the target model per [[ctopod-Scope-v1.0]] §7.1. This is the code-specialised model selection — distinct from the general-purpose 72B models used by legalpod / cfopod / researchpod.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to ctopod's own Agent-Architecture Specification — authored by Mano (rather than ctopod authoring its own spec recursively). The spec translates this routing map plus [[ctopod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements. ctopod's own spec is reviewed by Founder before build — this is the only spec where the build-to-blueprint sequence is not entirely ctopod-internal.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; locked-file patch). | Founder |
