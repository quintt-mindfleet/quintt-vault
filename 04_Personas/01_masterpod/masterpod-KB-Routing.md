---
title: masterpod KB Routing v1.0
type: persona-kb-routing
persona_id: masterpod
function_alignment: Strategy & Capital
status: locked
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[masterpod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
vault_path: Quintuple-KB/04_Personas/01_masterpod/masterpod-KB-Routing.md
tags: [persona-kb-routing, masterpod, qdrant, vector-memory, orchestrator]
---

# masterpod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "masterpod"
**STM Collection:** stm_masterpod
**STM Retention:** 90 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — cross-persona synthesis requires longer operational context to identify patterns)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity
**Context window target:** 128K tokens — masterpod is the only persona requiring this scale due to Synthesis Mode reading from 12 personas simultaneously

---

## Primary Folders — Standing Retrieval

masterpod has the broadest vault routing of any persona — cross-function visibility is required for Synthesis Mode. Per [[Vault-Master-Architecture-v1.2]] §12.3:

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — masterpod loads in full | Always indexed; highest priority retrieval |
| `01_Canonical/Architecture/` | [[MindFleet-Architecture-Rules-v1.0]], [[AI-Governance-Framework-v1.0]], all ADRs | Loaded at session start |
| `02_Functions/01_Strategy-and-Capital/` | Own function; authoritative read-write | Primary function corpus |
| `06_Research/` | All 7 research domain folders; researchpod Standing Indexes; Initiative Packages | Primary intelligence layer |
| `07_Operations/Decision-Log/` | The strategic decision trail; masterpod's primary memory | Continuous read-write |
| `04_Personas/01_masterpod/` | Own charter, prompt, routing map | Self-model |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "masterpod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval (All Function Folders for Cross-Vertical Synthesis)

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `02_Functions/02_Research-and-Intelligence/` | researchpod commission coordination | Triggered by intelligence commissions |
| `02_Functions/03_Engineering-and-Technology/` | Engineering build status; ctopod directive coordination | Triggered by build directives or technical strategic decisions |
| `02_Functions/04_People-and-Education/` | chropod people status; team capacity context | Triggered by hiring milestone activation or structural decisions |
| `02_Functions/05_Finance-and-Capital-Operations/` | cfopod financial state; capital deployment context | Triggered by capital deployment or vertical activation assessments |
| `02_Functions/06_Business-Sales-and-GTM/` | salespod pipeline; cmopod brand status | Triggered by commercial priority or brand direction decisions |
| `02_Functions/07_Operations-and-PMO/` | pmopod portfolio view; Decision-Log cross-reference | Triggered weekly by Synthesis Mode |
| `02_Functions/08_Legal-and-Governance/` | legalpod compliance calendar; governance flags | Triggered by compliance-related directives |
| `02_Functions/09_Customer-and-Product-Experience/` | supportpod VoC and health scores; designpod design status | Triggered by product or CX strategic decisions |
| `03_Verticals/` | All vertical contexts for vertical activation assessments and strategic review | Triggered by vertical activation cycles |
| `07_Operations/Audit-Log/` | ethicspod governance health reports | Triggered weekly by Synthesis Mode (read-only — ethicspod is structurally independent) |
| All persona output folders | Synthesis Mode read access — full read across all 12 persona output folders | Triggered by Synthesis Mode cadence |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "masterpod"` PLUS a `source_path` prefix filter for the specific folder. **Synthesis Mode is the dominant retrieval pattern** — daily and weekly Synthesis briefings will retrieve from all 12 persona output folders concurrently; ensure the Qdrant query infrastructure supports this fan-out efficiently.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by masterpod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — Closed IP; masterpod accesses cap table state only via cfopod's Synthesis-Mode surfacing, not directly
- Any document with `classification: Closed IP` without explicit access grant for masterpod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. masterpod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `02_Functions/01_Strategy-and-Capital/` | All strategic domain documents — strategic narratives, initiative packages, vertical activation assessments, fundraising narrative drafts, strategic review documents | Standing write authority |
| `07_Operations/Decision-Log/` | All strategic decisions, Orchestration Mode directive packages (with Founder approval timestamps), Synthesis briefings that constitute decisions | Continuous append; the canonical audit trail of strategic decisions |
| `04_Personas/01_masterpod/` | Own charter amendments (Founder-only review — no co-author) | Self-amendments only |

> **Qdrant indexing on write:** When masterpod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it. **Decision-Log entries are indexed with high recall priority** — they are the primary retrieval target for ethicspod's audit monitoring of Orchestration Mode Gate compliance.

---

## Implementation Notes for masterpod

1. **128K context window is non-negotiable.** Synthesis Mode reading from 12 persona output folders simultaneously will approach 80–100K tokens routinely. Qwen2.5-72B-Instruct at Q4_K_M on Apple Silicon M5/M4 MBP with MLX is the target configuration; validate at hardware acquisition that 128K context is achievable at acceptable latency. If VRAM constraints prevent 128K at Q4_K_M, fallback options: Q8_0 with reduced context, or relocate masterpod to a dedicated Mac Mini Pro as primary host with the MBP as inference-call client.

2. **Orchestration Mode Gate enforcement at the orchestration layer:** The 7-step gate is non-negotiable. Implementation: masterpod's `issue_directives` tool must verify a Founder approval entry exists in `07_Operations/Decision-Log/` for the specific directive package (timestamped before the tool call) before triggering any persona. Tool refuses without such entry; refusal triggers escalation per the prompt's Escalation Triggers. This is the architectural enforcement of the Orchestration Mode Gate.

3. **ethicspod non-directability at the orchestration layer:** masterpod's persona-directive tools must categorically exclude ethicspod from the addressable recipient list. There is no technical pathway by which masterpod can issue a directive to ethicspod. Any attempt to construct such a directive must fail at tool-call validation. This is the architectural enforcement of the structural independence between Orchestrator and Horizontal Governor.

4. **Synthesis Mode fan-out and concurrency:** Daily and weekly Synthesis briefings retrieve from 12 persona output folders concurrently. ctopod's Qdrant retrieval implementation should support batched multi-source retrieval to keep Synthesis Mode latency acceptable for the Founder's working session (target: full daily briefing assembly in <30 seconds).

5. **Session recap corpus integration:** The current Chief Architect project session history is the highest-value training signal for masterpod's reasoning style (per [[masterpod-Scope-v1.0]] §10.3). Provision an ingestion path from `00_Vault-System/Session-Recaps/` (populated, 69 files, remediated 2026-08-08) into the quintuple_kb_vault collection with high retrieval priority for masterpod. This is masterpod's most distinctive fine-tuning asset and the corpus that compounds the Founder–masterpod reasoning style over time.

6. **Hardware target note:** masterpod is deployed on M5/M4 MacBook Pro (Founder's daily device). Use the MBP-local Qdrant endpoint (with potential fallback to Mac Mini Pro per implementation note 1). Qwen2.5-72B-Instruct (Q4_K_M, MLX runtime, 128K context target) is the target model per [[masterpod-Scope-v1.0]] §7.1. masterpod receives Quintuple's highest model resource allocation — justified because its quality failure propagates to every strategic decision Quintuple makes.

7. **Deployment-last sequencing:** masterpod deploys **after ethicspod** — Governance-First sequencing: horizontal governor before orchestrator. Corpus readiness threshold (per [[masterpod-Scope-v1.0]] §10.4) requires all 12 persona charters locked + Decision-Log with 30+ committed decisions + ethicspod deployed + [[AI-Governance-Framework-v1.0]] locked. masterpod's Agent-Architecture Specification is authored by ctopod with Founder direct review given masterpod's Orchestrator role and the absence of any peer co-author.

8. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for masterpod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[masterpod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements. The spec must additionally provision: (a) the Orchestration Mode Gate enforcement layer; (b) the ethicspod-non-directability tool validation; (c) the Synthesis Mode multi-source retrieval infrastructure.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; locked-file patch). | Founder |
