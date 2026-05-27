---
title: Vector Memory Architecture ADR v1.0
type: architectural-decision-record
status: locked
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
co_author: Manoprathaban S (Engineering Architect)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
  - ethicspod
related:
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[LCM-Architecture]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
vault_path: Quintuple-KB/01_Canonical/Architecture/Vector-Memory-Architecture-ADR-v1.0.md
tags: [adr, vector-database, qdrant, memory-architecture, persona-pod, ltm, stm, embedding, dpdpa]
---

# Vector Memory Architecture — ADR v1.0

> **Architectural Decision Record: Qdrant as the Vector Memory Substrate for MindFleet for Quintuple**
>
> v1.0 DRAFT · 2026-05-22
>
> This ADR locks the vector database selection (Qdrant), the memory tier architecture
> (LTM / STM / Working Memory), the Qdrant collection schema and metadata conventions,
> the embedding model selection, the hardware deployment target, the DPDPA data
> handling rules (specifically: Closed IP never indexed, per [[AI-Governance-Framework-v1.0]]
> Rule 7), and the retention and versioning protocol.
>
> **Authoring authority:** Founder + Mano (co-author). ADR locked by Founder.
> Mano implements against this ADR. ctopod enforces schema discipline at build time.
>
> **Build gate:** No persona pod enters the AI/ML Infrastructure build phase
> (per [[Engineering-and-Technology-Blueprint-v1.0]] §5.2 Build-to-Blueprint Discipline)
> until this ADR is locked. This ADR is the implementation specification that
> ctopod translates into the Qdrant deployment.

---

## ADR STRUCTURE

This document follows the canonical ADR format:
1. Context — why is this decision being made?
2. Decision — what was decided?
3. Rationale — why this, not the alternatives?
4. Alternatives Considered — what was evaluated and rejected?
5. Memory Architecture — the schema and tier design
6. DPDPA Compliance Architecture — data handling within Qdrant
7. Retention and Versioning Protocol
8. Implementation Guidance for ctopod
9. Consequences and Trade-offs
10. Amendment Protocol

---

## §1 — CONTEXT

### 1.1 The Problem Being Solved

MindFleet for Quintuple deploys 13 AI personas, each requiring persistent memory to function as an institutional knowledge layer rather than a stateless chatbot. The C in I = MC² — the Context that compounds — must be stored, structured, and retrieved in a way that:

1. Gives each persona retrieval access to the vault documents within its chartered KB Routing scope
2. Persists operational context between sessions (what a persona has produced, received, and referenced recently)
3. Excludes Closed IP from automated retrieval (per [[AI-Governance-Framework-v1.0]] Rule 7)
4. Is DPDPA-compliant for any personal data that enters the memory layer
5. Runs locally on the target hardware (M5/M4 MBP + Mac Mini Pro) without cloud dependency for core inference
6. Scales to support 13 concurrent persona pods at production load
7. Supports versioned document updates (when a vault document is amended, its chunks are updated; the prior version is not retrieved)

The memory layer is not a nice-to-have — it is the technical implementation of the C layer. Without it, every persona session starts from zero and the compound mechanism does not activate.

### 1.2 What Was Already Decided Before This ADR

Per [[Engineering-and-Technology-Blueprint-v1.0]] §2.4 (Tooling State at Lock Date):

> Vector database: Qdrant ✅ Selected per [[Vector-Memory-Architecture-ADR-v1.0]]. Not yet deployed.

The vector database selection (Qdrant) was a pre-ADR decision made by the Founder and Mano before the blueprint was authored. This ADR does not re-litigate that selection — it locks the rationale and specifies the implementation schema.

### 1.3 The Memory Requirements for 13 Personas

Each persona has different memory requirements based on its operating modes:

| Persona | Memory complexity | Primary LTM corpus | STM requirement |
|---|---|---|---|
| masterpod | High — cross-function synthesis requires broad retrieval across all 12 persona outputs | All vault folders (broad routing) | High — recent outputs from 12 personas; Decision-Log entries |
| researchpod | High — 7 Standing Indexes, Initiative Packages, briefing history | `06_Research/` (all domains) | Medium — recent briefings, active commissions |
| legalpod | Medium-High — legal instruments, compliance calendar, all persona charters | `02_Functions/08_Legal/`, all persona charters | Low-Medium — compliance calendar, recent charter reviews |
| cfopod | Medium — financial models, compliance calendar | `02_Functions/05_Finance/` | Low — weekly briefings, commission log |
| ctopod | High — ADRs, standards, all persona charters + Agent-Architecture Specs | `01_Canonical/Architecture/`, `02_Functions/03_Engineering/`, all charters | Medium — active build streams, recent ADRs |
| chropod | Medium — HR corpus, Academy delivery records, team records | `02_Functions/04_People/`, `03_Verticals/02_Academy/`, `05_People/` (public records) | Low — recent briefings, payroll cycle context |
| pmopod | Medium — all function blueprints, project tracking | `07_Operations/`, all `02_Functions/` | Medium — active project states, P0 register |
| salespod | Low-Medium — CRM context, sales playbooks, customer intelligence | `02_Functions/06_GTM/Sales/`, `03_Verticals/` (commercial sections) | Low — active deals, recent pipeline state |
| cmopod | Low — brand system, content calendar, competitive intelligence | `02_Functions/06_GTM/Marketing/` | Low — current content calendar, recent outputs |
| supportpod | Low — quality frameworks, health scoring data | `02_Functions/09_CX/Customer-Success/`, `03_Verticals/` (operational playbooks) | Low — recent health scores, VoC data |
| designpod | Low — design system, AI output format specs | `02_Functions/09_CX/Design/`, all persona charters (for AI output specs) | Low — active design specs |
| ethicspod | Medium — all persona charters, Architecture Rules, AI Governance Framework | `01_Canonical/Architecture/`, all persona charters, `07_Operations/Audit-Log/` | Medium — recent audit events, incident log |
| coopod/Thaarai | Low (internal) — tenant operational context is NOT in Quintuple-KB Qdrant | Minimal internal vault (`01_Canonical/Architecture/` rules only, `03_Verticals/01_Distributor-OS/`) | High — but in tenant-specific operational data store, not Quintuple-KB Qdrant |

---

## §2 — DECISION

**Qdrant is selected as the vector database for MindFleet for Quintuple.**

**The memory architecture implements three tiers:**
1. **Long-Term Memory (LTM):** Quintuple-KB vault documents indexed in Qdrant. Persistent. The primary C layer.
2. **Short-Term Memory (STM):** Persona operational context from recent sessions. Time-bounded. Persona-specific collections.
3. **Working Memory:** In-context window of the inference model during active session. Not stored in Qdrant — managed by the inference runtime.

**The collection architecture is:**
- One shared **primary vault collection** (`quintuple_kb_vault`) for all non-Closed-IP vault documents, filtered at retrieval time by persona KB Routing scope
- One **per-persona STM collection** (`stm_{persona_id}`) for operational context, retained per the persona's STM retention window
- **No Qdrant indexing for Closed IP documents** — Rule 7 of [[AI-Governance-Framework-v1.0]] is implemented at the indexing pipeline layer (not at retrieval filtering)
- One **audit log collection** (`audit_log`) for ethicspod's governance monitoring

**The embedding model is:** `nomic-embed-text` (v1.5, 768 dimensions) for primary vault indexing, running locally on Mac Mini Pro.

**The hardware deployment is:** Mac Mini Pro as primary Qdrant host (persistent, always-on). Enterprise server rack when scale requires it.

---

## §3 — RATIONALE

### 3.1 Why Qdrant

Qdrant is selected over the alternatives evaluated (ChromaDB, Weaviate, Pinecone, pgvector — see §4) for five reasons:

**1. Production-grade filtered search.** Qdrant's native payload filtering allows retrieval to be scoped by metadata at query time — specifically, by `persona_routing` metadata. A masterpod query retrieves from the full vault. A legalpod query retrieves from its chartered scope. A single collection with filtering is more efficient than 13 separate collections, and Qdrant's filtering is fast enough to not introduce unacceptable latency for persona inference.

**2. Local deployment without cloud dependency.** Qdrant runs as a self-hosted service on Apple Silicon hardware. The local inference architecture requirement (no cloud dependency for core persona operations) is non-negotiable for data governance reasons. Qdrant's Docker image runs cleanly on Mac Mini Pro with minimal overhead.

**3. Access control at payload level.** Qdrant's payload filtering can enforce the KB Routing scope at retrieval time — a persona cannot retrieve documents outside its chartered scope through Qdrant, even if the documents are in the same collection. This is the technical enforcement of [[AI-Governance-Framework-v1.0]] Rule 3 (chartered scope) at the memory layer.

**4. Rust-based performance for local hardware.** Qdrant is written in Rust, making it memory-efficient and fast on Apple Silicon — the target hardware. The performance profile is well-suited to a 13-persona deployment on Mac Mini Pro + M5/M4 MBP without requiring server-rack infrastructure in v1.0.

**5. Named collection architecture.** Qdrant's named collection model maps cleanly to the per-persona STM design. Each persona has a dedicated STM collection with its own retention and schema. This separation is both technically clean and governance-meaningful — each persona's operational context is isolated from others' operational context.

### 3.2 Why the Three-Tier Memory Architecture

The LTM / STM / Working Memory three-tier architecture reflects the different temporal and functional properties of persona memory:

**LTM (vault documents)** is the institutional knowledge layer. It is the C that compounds with every new document committed to the vault. It is authoritative, version-controlled, and shared (filtered by scope) across personas. It is updated when vault documents are updated, not during inference.

**STM (operational context)** is the persona's recent operational history. It enables a persona to retrieve what it produced last week, what commissions it received recently, and what briefings it has contributed to. Without STM, every session requires the Founder to re-establish operational context. With STM, the persona remembers.

**Working Memory (in-context window)** is what the model holds during active inference. It is not stored — it is ephemeral. At the end of a session, working memory is gone. The in-context window size is determined by the model (32K-128K tokens depending on the persona's model selection). Working memory is managed by the inference runtime, not by Qdrant.

The three tiers map directly to the LCM architecture (per [[LCM-Architecture]]): LTM and STM are the Memory component of the Brain; Working Memory is the active reasoning layer.

---

## §4 — ALTERNATIVES CONSIDERED

### 4.1 ChromaDB — Evaluated and Rejected

**Why evaluated:** ChromaDB is the most widely used lightweight vector database for RAG applications. Simple API, Python-native, easy to embed.

**Why rejected:**
- No production-grade access control at the collection level — filtered search is available but less mature than Qdrant's payload filtering
- No built-in persistence guarantees at the reliability level required for a production AI OS (data loss on crash is a governance failure under Rule 1)
- Performance degrades at moderate scale without careful tuning — 13 personas with frequent retrieval operations exceeds ChromaDB's comfortable operating envelope on laptop hardware
- The community has shifted toward Qdrant and Weaviate for production deployments; ChromaDB is better positioned for prototyping

**Conclusion:** Acceptable for prototype. Rejected for production deployment.

### 4.2 Weaviate — Evaluated and Partially Assessed

**Why evaluated:** Weaviate is production-grade, supports GraphQL querying, has strong multi-tenancy, and has been referenced in earlier Quintuple architecture discussions (per AG-Cognitive-Performance-OS-Context-Extract §7.2 — "Weaviate vs. ChromaDB" open question).

**Why rejected for v1.0:**
- Significantly heavier infrastructure footprint than Qdrant — requires more memory and CPU headroom on Mac Mini Pro, competing with inference model VRAM
- The multi-tenancy model (which is Weaviate's strength) is over-engineered for a 13-persona internal deployment; Qdrant's simpler collection model is more appropriate at this scale
- GraphQL API adds complexity for what are essentially similarity search operations with payload filtering
- The open-source version has fewer guarantees than Qdrant's production-ready local mode

**Conclusion:** Weaviate is the right choice if MindFleet scales to a multi-tenant cloud deployment serving many external tenants simultaneously. For v1.0 MindFleet for Quintuple (internal, 13 personas, local hardware), Qdrant is the correct architecture.

**Note:** If/when MindFleet for Quintuple is productised for external commercial deployment at scale, this ADR should be revisited. The Weaviate vs Qdrant decision should be re-evaluated at the point of external multi-tenant deployment architecture.

### 4.3 Pinecone — Rejected Immediately

**Why rejected:** Pinecone is cloud-only. The local inference architecture requirement (no cloud dependency for core persona operations) eliminates Pinecone from consideration without further evaluation. Data governance requirements (particularly DPDPA for personal data and Closed IP protection for vault content) make cloud-hosted vector databases non-compliant with the governance architecture.

**Conclusion:** Categorically rejected. Cloud-only vector databases are incompatible with MindFleet for Quintuple's architecture.

### 4.4 PostgreSQL with pgvector — Evaluated and Rejected

**Why evaluated:** Quintuple already uses PostgreSQL for the Distributor OS (22 DB tables, 71 RLS policies). Adding pgvector would consolidate the vector search capability into an existing infrastructure component.

**Why rejected:**
- Performance: pgvector's ANN (Approximate Nearest Neighbour) performance is significantly below purpose-built vector databases at retrieval scale; as the vault grows to 1,000+ documents (realistic at Phase 3-5 of vault authoring), query latency becomes a bottleneck in persona inference
- Separation of concerns: the operational database (Distributor OS PostgreSQL) should not double as the AI memory layer. A compromise in either direction creates governance complexity (Closed IP exclusion logic mixed with operational data RLS policies)
- Qdrant's purpose-built vector architecture is more appropriate for this use case than adapting a relational database

**Conclusion:** Consolidation advantage does not outweigh performance and separation-of-concerns trade-offs.

---

## §5 — MEMORY ARCHITECTURE

### 5.1 Collection Architecture

```
Qdrant Instance (Mac Mini Pro)
│
├── quintuple_kb_vault          [PRIMARY LTM COLLECTION]
│   All non-Closed-IP vault documents, chunked and embedded
│   Filtered at retrieval by persona_routing metadata
│   Updated on vault document commit
│
├── stm_masterpod               [STM — masterpod]
├── stm_researchpod             [STM — researchpod]
├── stm_legalpod                [STM — legalpod]
├── stm_cfopod                  [STM — cfopod]
├── stm_ctopod                  [STM — ctopod]
├── stm_chropod                 [STM — chropod]
├── stm_pmopod                  [STM — pmopod]
├── stm_salespod                [STM — salespod]
├── stm_cmopod                  [STM — cmopod]
├── stm_supportpod              [STM — supportpod]
├── stm_designpod               [STM — designpod]
├── stm_ethicspod               [STM — ethicspod]
│   (coopod/Thaarai has no LTM in quintuple_kb_vault beyond minimal
│    canonical rules; its STM is in the Distributor OS operational
│    data layer, not in Quintuple-KB Qdrant)
│
└── audit_log                   [GOVERNANCE COLLECTION]
    All persona action log entries per Rule 1
    ethicspod read access only (plus ctopod for maintenance)
```

### 5.2 Primary Vault Collection Schema (quintuple_kb_vault)

**Vector configuration:**
- Embedding model: `nomic-embed-text` v1.5
- Vector dimensions: 768
- Distance metric: Cosine similarity

**Payload schema per chunk (mandatory fields):**

```json
{
  "source_path": "Quintuple-KB/02_Functions/08_Legal-and-Governance/...",
  "doc_title": "Legal and Governance Blueprint v1.0",
  "doc_type": "function-blueprint",
  "classification": "Hybrid IP",
  "persona_routing": ["legalpod", "masterpod", "ethicspod"],
  "last_updated": "2026-05-21",
  "canon_version": "v1.0",
  "chunk_index": 3,
  "chunk_total": 47,
  "section_header": "§3A — Seven Legal Sub-Domains",
  "doc_hash": "sha256_of_full_document",
  "indexed_at": "2026-05-22T14:30:00Z",
  "dpdpa_contains_personal_data": false
}
```

**Payload schema — optional fields:**

```json
{
  "vertical_scope": ["Distributor-OS", "MindFleet-Academy"],
  "author": "Anand Ganesan",
  "related_docs": ["[[Vault-Master-Architecture-v1.1]]", "[[DPDPA-Compliance-Framework-v1.0]]"],
  "access_tier": "full-read-all-team"
}
```

**Critical payload fields:**

`persona_routing` — the array of persona IDs that have retrieval access to this chunk. Populated from the document's YAML frontmatter `persona_routing` field. At retrieval time, a filter `persona_routing CONTAINS {requesting_persona_id}` is applied. This is the technical enforcement of KB Routing scopes.

`dpdpa_contains_personal_data` — boolean flag. If `true`, this chunk contains personal data and is subject to DPDPA retention obligations. Default `false`. This field is set by ctopod during indexing based on the document's DPDPA classification.

`classification` — must be `Open IP` or `Hybrid IP`. **Closed IP documents are not indexed** — this field will never contain `Closed IP` in the Qdrant collection because Closed IP documents are excluded at the indexing pipeline stage before they reach Qdrant.

### 5.3 STM Collection Schema (stm_{persona_id})

Each STM collection holds the persona's operational context:

**Vector configuration:** Same as vault collection (nomic-embed-text, 768 dimensions, Cosine).

**Payload schema:**

```json
{
  "entry_type": "output|commission|briefing|synthesis",
  "persona_id": "legalpod",
  "content_summary": "Weekly compliance briefing produced — 3 obligations due in 14 days",
  "commission_source": "masterpod|founder_direct|event_triggered",
  "mode_invoked": "compliance_monitoring",
  "output_vault_path": "07_Operations/Financial-Briefings/2026-05-22-compliance.md",
  "created_at": "2026-05-22T09:00:00Z",
  "expires_at": "2026-06-22T09:00:00Z",
  "quality_assessment": "approved|revision_requested|pending"
}
```

STM entries are the operational memory that prevents personas from starting every session from zero. The persona can retrieve what it produced recently, what was approved, what was sent back for revision, and what commissions are in flight.

**STM retention windows per persona:**

| Persona | STM retention | Rationale |
|---|---|---|
| masterpod | 90 days | Cross-persona synthesis requires longer operational context to identify patterns |
| researchpod | 60 days | Standing Index maintenance benefits from prior-cycle context |
| legalpod | 60 days | Compliance calendar tracking requires month-over-month context |
| cfopod | 60 days | Monthly financial cycle tracking |
| ctopod | 60 days | Build stream tracking across sprint cycles |
| chropod | 30 days | Monthly payroll and HR cycle |
| pmopod | 90 days | Portfolio tracking requires extended operational context |
| salespod | 30 days | Pipeline cycle context |
| cmopod | 30 days | Content calendar cycle |
| supportpod | 30 days | Monthly VoC and health scoring cycle |
| designpod | 30 days | Design sprint context |
| ethicspod | 90 days | Governance audit pattern recognition requires extended context |

### 5.4 Audit Log Collection Schema (audit_log)

The `audit_log` collection is the technical implementation of [[AI-Governance-Framework-v1.0]] Rule 1 at the Qdrant layer. Every persona action log entry (from `07_Operations/Project-Tracking/`) is also indexed here for ethicspod's Audit Monitoring Mode.

**Why a separate collection:** The audit log is ethicspod's domain. It is the most governance-sensitive collection in the Qdrant deployment. Separating it from the vault collection and persona STM collections ensures that access control can be enforced cleanly (ethicspod + ctopod for maintenance; no other persona has write access or broad read access to the audit log collection).

**Payload schema:**

```json
{
  "persona_id": "cfopod",
  "action_type": "financial_state_briefing_committed",
  "commission_source": "masterpod",
  "pre_execution_log_exists": true,
  "hitl_tier": 2,
  "reviewer_name": "Anand Ganesan",
  "reviewer_approved": true,
  "timestamp": "2026-05-22T10:15:00Z",
  "output_vault_path": "07_Operations/Financial-Briefings/2026-05-22-financial-state.md",
  "rule_1_compliant": true,
  "rule_2_compliant": true,
  "rule_7_access_event": false
}
```

**Rule 7 access events** (Closed IP access) are flagged specifically in the audit log. Any entry with `rule_7_access_event: true` triggers ethicspod's immediate review to verify a prior Decision-Log authorisation entry exists.

### 5.5 Chunking Strategy

**Vault document chunking:**

| Parameter | Value | Rationale |
|---|---|---|
| Chunk size | 512 tokens | Large enough to carry semantic meaning; small enough for precise retrieval |
| Overlap | 50 tokens | Prevents loss of context at chunk boundaries |
| Chunking method | Semantic (by section) | Vault documents are structured with headers; chunk at section boundaries rather than arbitrary token count |
| Minimum chunk size | 100 tokens | Avoid indexing trivially small sections |
| Header inclusion | Yes — include the nearest ancestor header in each chunk | Ensures retrieved chunks have context about where they appear in the document |

**Section-aware chunking implementation:**

```
Document: Legal-and-Governance-Blueprint-v1.0.md
├── §1 Foundational Premise → Chunk(s) with header "§1 — Foundational Premise"
├── §2 Operating Reality → Chunk(s) with header "§2 — Operating Reality at Lock Date"
├── §3 Function Architecture
│   ├── §3A L1 Corporate Legal → Chunk(s) with header "§3A — L1 Corporate Legal"
│   ├── §3A L2 Commercial Contracts → Chunk(s) with header "§3A — L2 Commercial Contracts"
│   ...
```

Each section becomes its own chunk (or set of chunks if the section exceeds 512 tokens). The chunk inherits the document-level metadata plus the section header.

### 5.6 Embedding Model

**Primary:** `nomic-embed-text` v1.5
- Dimensions: 768
- Context window: 8192 tokens (handles section-sized chunks easily)
- Language: English-primary with decent multilingual handling
- Deployment: Local inference on Mac Mini Pro (Python sentence-transformers library or Ollama embedding endpoint)
- Performance on technical text: Strong — outperforms OpenAI ada-002 on domain-specific retrieval benchmarks for technical documentation

**Why not OpenAI ada-002 or text-embedding-3:**
Cloud dependency violates the local inference architecture requirement. Data governance for vault content (including Hybrid IP documents) does not permit sending vault content to cloud embedding APIs.

**Why not multilingual-e5-large:**
Tamil content in the vault is minimal at lock date. The performance gain for multilingual handling does not justify the compute overhead at v1.0 scale. **Amendment trigger:** If Academy content or Thaarai interaction logs generate significant Tamil-language corpus, this decision is revisited.

**Alternative for future evaluation:** `mxbai-embed-large` (1024 dimensions) — higher quality, moderate overhead increase. Evaluate at hardware acquisition for M5/M4 where VRAM headroom may permit larger embedding models.

---

## §6 — DPDPA COMPLIANCE ARCHITECTURE

### 6.1 The Closed IP Exclusion Pipeline

[[AI-Governance-Framework-v1.0]] Rule 7 states that Closed IP documents are not indexed in Qdrant. This is implemented at the indexing pipeline layer — not at query filtering.

**The indexing pipeline:**

```
Vault document committed to Obsidian
        ↓
Git commit triggers indexing pipeline (when Git is activated)
        ↓
Pipeline reads YAML frontmatter → extracts `classification` field
        ↓
If classification == "Closed IP":
    STOP — document is not sent to Qdrant embedding pipeline
    Access path: direct vault retrieval only (under Founder authorisation)
Else (Open IP or Hybrid IP):
    Continue to embedding and indexing
        ↓
Extract text → chunk by section → embed with nomic-embed-text
        ↓
Index into quintuple_kb_vault with full payload metadata
```

The exclusion is at the source — before the document reaches the embedding model. This means Closed IP content never touches the embedding model and never enters Qdrant storage. A retrieval query against the vault collection cannot return Closed IP content because Closed IP content was never indexed.

**Documents classified Closed IP at lock date (excluded from all Qdrant collections):**
- `Cap-Table-Registry-v1.0.md`
- `Investor-Talking-Points-Golden-Dolphin-v1.0.md`
- `05_People/Founders/AG/Biology/` (all)
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md`
- Individual compensation records in `05_People/*/Compensation/`
- Individual performance records in `05_People/*/Performance/`

### 6.2 Personal Data in Qdrant

DPDPA imposes data retention and erasure obligations on personal data indexed in Qdrant. The `dpdpa_contains_personal_data` flag in the chunk payload identifies chunks containing personal data.

**Personal data that may appear in vault documents (and therefore in Qdrant):**

| Data type | Document examples | `dpdpa_contains_personal_data` | Retention action |
|---|---|---|---|
| Employee names in team manifest | HR Blueprint §6, `05_People/` (public records only) | `true` | Erasure request from employee → ctopod removes chunks containing personal data from Qdrant within 30 days |
| Student names in cohort records | `03_Verticals/02_Academy/Cohort-Records/` | `true` | 3-year retention; erasure request → remove within 30 days |
| Contact details in research indexes | `06_Research/04_Customer-Intelligence/` (SPOC profiles) | `true` | 18-month retention; automatic purge at expiry |
| Shareholder names in legal instruments | (Non-Closed-IP legal doc references only) | `true` | Statutory retention; erasure assessed by legalpod |

**Compensation, salary, and individual performance records are Closed IP → never indexed.** The `dpdpa_contains_personal_data` flag is relevant only for the subset of personal data that appears in non-Closed-IP vault documents.

### 6.3 Data Subject Erasure in Qdrant

When a data subject exercises their erasure right:

1. chropod or legalpod identifies the erasure request and surfaces it to the Founder
2. legalpod assesses whether statutory retention requirements override the erasure right
3. If erasable: Founder authorises ctopod to execute the erasure
4. ctopod identifies all chunks in `quintuple_kb_vault` and relevant STM collections with `dpdpa_contains_personal_data: true` that contain the specific individual's data
5. ctopod deletes the identified chunks from Qdrant
6. ctopod commits the erasure to the audit log collection with timestamp and authorisation reference
7. The vault document itself (in Obsidian) is assessed separately — erasure from Qdrant does not automatically delete the vault document

### 6.4 Audit Log Retention

The `audit_log` collection has a 7-year retention period (per [[AI-Governance-Framework-v1.0]] §6.4). Audit log entries are not subject to DPDPA erasure requests — they are governance records that may have statutory relevance. legalpod assesses any audit log erasure request case by case.

---

## §7 — RETENTION AND VERSIONING PROTOCOL

### 7.1 Vault Document Versioning in Qdrant

When a vault document is amended (new version committed to Git):

```
Document version N+1 committed to vault
        ↓
Indexing pipeline detects document hash change
(doc_hash in payload differs from current indexed hash)
        ↓
OLD chunks (version N) are deleted from quintuple_kb_vault
        ↓
NEW chunks (version N+1) are embedded and indexed
        ↓
Audit log entry committed:
  "Document updated: [source_path] from v[N] to v[N+1].
   [X] old chunks deleted. [Y] new chunks indexed."
```

**Why delete old chunks rather than version them:** Qdrant is not the version control system — Git is. If a retrieval query returns chunks from a superseded document version alongside chunks from the current version, the persona will reason against stale context. The vault document's version history lives in Git; Qdrant holds only the current version.

**Exception:** When a document is archived to `09_Archive/`, its Qdrant chunks are deleted, not updated. The archived document is not indexed — it is accessible only through direct vault retrieval by a Founder-authorised query.

### 7.2 STM Retention and Purge

STM collections implement time-bounded retention per §5.3. The implementation:

- Each STM entry has an `expires_at` field set at indexing time (created_at + persona retention window)
- ctopod runs a nightly maintenance job that deletes STM entries where `expires_at < now()`
- The nightly purge is logged to the audit log collection
- STM entries for personal data (e.g., commission logs that reference an employee by name) are purged on the same schedule or earlier if a data erasure request is received

### 7.3 Audit Log Retention and Archiving

The `audit_log` collection retains entries for 7 years. After 7 years, entries are:
1. Exported to a cold storage archive (format: JSONL, stored in `09_Archive/Audit-Archive/`)
2. Deleted from the active Qdrant `audit_log` collection

The cold storage export is maintained for regulatory compliance purposes (DPDPA breach reporting timeline obligations, potential legal proceedings). ctopod performs the export; Founder authorises the deletion from active Qdrant.

---

## §8 — IMPLEMENTATION GUIDANCE FOR ctopod

### 8.1 Deployment Sequence

ctopod implements this ADR in the following sequence when hardware arrives:

```
Step 1: Hardware readiness confirmed (Mac Mini Pro operational)
Step 2: Qdrant installation
  - Docker image: qdrant/qdrant:latest (pin to current stable at hardware acquisition)
  - Persistent storage: mounted volume on Mac Mini Pro SSD
  - Port: 6333 (REST API), 6334 (gRPC)
  - Service: configured to start on boot

Step 3: Collection creation
  - Create quintuple_kb_vault with vector config
  - Create stm_{persona_id} for all 13 personas
  - Create audit_log collection
  - Verify all collections with health check

Step 4: Embedding model deployment
  - Install nomic-embed-text v1.5 via Ollama or sentence-transformers
  - Validate embedding output dimensions (768)
  - Benchmark embedding speed on Mac Mini Pro

Step 5: Indexing pipeline development
  - Implement Closed IP exclusion filter (read YAML frontmatter classification)
  - Implement section-aware chunking (512 tokens, 50 token overlap, header inclusion)
  - Implement payload population from frontmatter
  - Implement doc_hash generation (SHA-256 of full document content)
  - Test with 3-5 vault documents before full vault indexing

Step 6: Full vault indexing
  - Run indexing pipeline on entire Quintuple-KB (excluding Closed IP)
  - Log indexing statistics: documents indexed, chunks created, errors
  - Verify retrieval with sample queries per persona KB Routing scope

Step 7: Retrieval API integration
  - Build persona-scoped retrieval function:
    query(persona_id, query_text, top_k=5) →
      filters by persona_routing CONTAINS {persona_id}
      returns top_k chunks sorted by cosine similarity
  - Validate retrieval with test queries per persona

Step 8: STM write and read operations
  - Implement STM entry creation (after each persona Tier 2 or Tier 3 action)
  - Implement STM retrieval (at session start for relevant recent context)
  - Implement nightly STM purge (delete entries where expires_at < now())

Step 9: Audit log pipeline
  - Implement audit log entry creation (triggered by Rule 1 compliance in persona inference)
  - Verify ethicspod read access to audit_log collection
  - Test Rule 7 access event flagging

Step 10: Integration testing
  - End-to-end test with masterpod (broadest routing scope — validates full pipeline)
  - End-to-end test with legalpod (validates persona-scoped filtering)
  - Governance test: attempt to retrieve Closed IP document → should fail at pipeline
```

### 8.2 Persona-Scoped Retrieval Implementation

The retrieval function enforces KB Routing scope at query time:

```python
def retrieve_for_persona(
    persona_id: str,
    query_text: str,
    top_k: int = 5,
    collection: str = "quintuple_kb_vault"
) -> list[dict]:
    """
    Retrieve vault chunks relevant to query_text, filtered by persona's
    KB Routing scope. Returns top_k results sorted by cosine similarity.
    """
    query_embedding = embed(query_text)  # nomic-embed-text

    results = qdrant_client.search(
        collection_name=collection,
        query_vector=query_embedding,
        query_filter=Filter(
            must=[
                FieldCondition(
                    key="persona_routing",
                    match=MatchAny(any=[persona_id])
                )
            ]
        ),
        limit=top_k,
        with_payload=True
    )

    return [
        {
            "text": result.payload.get("chunk_text"),
            "source": result.payload.get("source_path"),
            "section": result.payload.get("section_header"),
            "score": result.score,
            "last_updated": result.payload.get("last_updated")
        }
        for result in results
    ]
```

**Note:** The `persona_routing` filter uses `MatchAny` — a chunk with `persona_routing: ["legalpod", "masterpod", "ethicspod"]` is returned for any of those three persona IDs.

### 8.3 Schema Validation at Indexing Time

ctopod validates the following before indexing any chunk:

```
✅ classification != "Closed IP" (reject immediately if Closed IP)
✅ source_path is a valid vault path (reject if path does not exist in vault)
✅ persona_routing is non-empty array (reject if empty)
✅ last_updated is a valid ISO date (reject if malformed)
✅ chunk_text length is between 100 and 600 tokens (reject edge cases)
✅ doc_hash is present (reject if missing)
```

Any chunk that fails validation is logged to a rejected-chunks log (not to Qdrant) for ctopod review. Validation failures are surfaced to Mano within 24 hours.

---

## §9 — CONSEQUENCES AND TRADE-OFFS

### 9.1 Accepted Trade-offs

**Single embedding model for all content types:** nomic-embed-text is a general-purpose English embedding model. Legal documents, financial models, research briefings, and HR policies will all be embedded with the same model. Domain-specific embedding models (legal-specific, financial-specific) may produce better retrieval quality for their domains. The trade-off: operational simplicity at v1.0 with the option to evaluate domain-specific embeddings at v2.0.

**Single collection for all personas (filtered):** Rather than 13 separate LTM collections, a single `quintuple_kb_vault` collection with payload filtering is used. The trade-off: slightly more complex retrieval queries vs. significantly simpler collection management. At 13 personas and a few thousand vault documents, the performance difference is negligible.

**768-dimension embeddings:** nomic-embed-text produces 768-dimension vectors. Higher-dimension models (1536 for OpenAI text-embedding-3, 1024 for mxbai-embed-large) may produce better retrieval quality on some tasks. The trade-off: storage and compute overhead vs. marginal quality improvement. 768 dimensions is adequate for the Quintuple-KB vault's document types and scale.

### 9.2 Known Risks

**Risk:** As the vault grows (161 P0/P1/P2 documents → hundreds more), retrieval latency may increase.
**Mitigation:** Qdrant's HNSW index is designed for sub-millisecond retrieval even at large vector sets. Monitor latency at 500, 1,000, and 5,000 indexed documents; evaluate sharding or server-rack deployment if needed.

**Risk:** Chunking at section boundaries may produce very large or very small chunks for certain document types.
**Mitigation:** The validation step at indexing time rejects chunks outside the 100-600 token range. Large sections are re-chunked at sentence boundaries within the 512-token target.

**Risk:** nomic-embed-text may underperform on Tamil content (Academy materials, some Thaarai operational context).
**Mitigation:** At v1.0, Tamil content in the vault is minimal. Monitor retrieval quality on Tamil-language content; evaluate multilingual-e5-large at v2.0 if Tamil corpus grows substantially.

---

## §10 — AMENDMENT PROTOCOL

### 10.1 Amendment Authority

**Founder + Mano (co-authors).** Both must agree on any amendment. The Founder holds final authority if there is disagreement.

### 10.2 Amendment Triggers

**Minor (v1.x):** Embedding model version update (nomic-embed-text v1.5 → v1.6); chunking parameter adjustment based on retrieval performance data; STM retention window adjustment based on operational experience; new Closed IP document added to exclusion list.

**Major (v2.0+):** Embedding model changed (nomic-embed-text → different model); collection architecture changed (e.g., per-persona LTM collections instead of shared filtered collection); Qdrant replaced with a different vector database; significant schema change affecting existing indexed chunks.

**Foundational (v3.0+):** Memory architecture fundamentally restructured (e.g., multi-tier LTM with different collections for different document types); scale migration to Weaviate for multi-tenant external deployment.

### 10.3 Cascade Effect of Schema Changes

Any Major or Foundational amendment that changes the chunk payload schema requires:
1. Full re-indexing of the `quintuple_kb_vault` collection against the new schema
2. Review of all persona-scoped retrieval functions for payload field name changes
3. Review of ethicspod's audit log queries for any payload field changes in the `audit_log` collection
4. Update to the `AI-ML-Infrastructure-Architecture-v1.0` document which references this ADR's schema

Re-indexing is a significant operation — plan for 4-8 hours for the full vault at mature vault size. Schedule during a low-activity period.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; locked-file patch). | Founder |
| v1.0 | 2026-05-22 | Initial ADR authored. Locks Qdrant as vector database for MindFleet for Quintuple. Establishes three-tier memory architecture (LTM — quintuple_kb_vault collection; STM — per-persona stm_{persona_id} collections; Working Memory — in-context inference, not stored in Qdrant). Defines full collection schema: quintuple_kb_vault with mandatory payload fields (source_path, doc_title, doc_type, classification, persona_routing, last_updated, canon_version, chunk_index, chunk_total, section_header, doc_hash, indexed_at, dpdpa_contains_personal_data); STM schema with expires_at retention enforcement; audit_log schema for ethicspod's Rule 1 governance monitoring. Selects nomic-embed-text v1.5 (768 dimensions, local inference) as primary embedding model. Documents alternatives evaluated and rejected: ChromaDB (prototype-grade only), Weaviate (over-engineered for v1.0 scale, revisit at multi-tenant external deployment), Pinecone (cloud-only, categorically rejected), pgvector (performance and separation-of-concerns). Implements [[AI-Governance-Framework-v1.0]] Rule 7 (Closed IP exclusion from Qdrant) at indexing pipeline layer — not retrieval filter. DPDPA compliance: dpdpa_contains_personal_data flag per chunk; erasure protocol via ctopod chunk deletion; audit_log 7-year retention. Per-persona STM retention windows: masterpod/pmopod/ethicspod 90 days; researchpod/legalpod/cfopod/ctopod 60 days; chropod/salespod/cmopod/supportpod/designpod 30 days. Section-aware chunking: 512 tokens, 50 token overlap, header inclusion per chunk. 10-step deployment sequence for ctopod. Persona-scoped retrieval function implementation guide with MatchAny payload filter on persona_routing field. Hardware target: Mac Mini Pro for Qdrant host (persistent, always-on). | Founder (Anand Ganesan) + Mano (Engineering Architect, co-author) |

---

*This ADR is the specification ctopod implements to activate the C layer of I = MC².*
*Every vault document indexed is a unit of compounding institutional intelligence.*
*Every persona retrieval is intelligence operating against accumulated context.*
*The vault precedes the build. This ADR enables the build.*
