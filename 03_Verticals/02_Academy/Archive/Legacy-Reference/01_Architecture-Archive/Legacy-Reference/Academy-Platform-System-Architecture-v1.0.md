---
title: "Academy Platform — System Architecture"
type: vertical-kb
status: living
version: v1.0.2
canon_version: v1.0
last_updated: 2026-06-02
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - ctopod
parent_document: "[[Academy-Platform-Master-KB-v1.0]]"
related:
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[8-Layer-Architecture]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md)"
  - "[[Observability-and-Audit-Infrastructure-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/01_Architecture-Archive/Legacy-Reference/Academy-Platform-System-Architecture-v1.0.md"
tags: [vertical-kb, academy-platform, system-architecture, topology, 8-layer, mermaid, living]
---

> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.
>
> **Known divergence.** §1 and §9 name **Cloudflare Workers** as the frontend runtime and edge compute layer, and §409 records **Fly.io** as the deployed reality. Neither is current: the programme targets **AWS, `ap-south-1` Mumbai** ([[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]). The nine-layer topology itself is unaffected — only the layer-1 labels.

---

## Intent

This document is the canonical entry point to the MindFleet Academy Platform system architecture. It composes the locked subsystem decisions from five governing docs — P-001, P-002, P-003, Corpus-Boundary, and Tutor-Architecture — into a single platform topology; maps every component to the [[8-Layer-Architecture]] canonical layering; and places not-yet-specified components as forward-referenced, pending-spec items.

**This document is an integrator, not a decision-maker.** Architectural decisions are ratified in the ADRs and subsystem specs cited throughout. Where a decision has not yet been made, this document records the component as a forward reference with a FLAG. It does not decide inline.

**Relationship to governing docs:**
- [[Academy-Platform-Tutor-Architecture-v1.0]] governs the Tutor subsystem (its §3.1–§6); this doc places the Tutor in platform context and cites it — it does not re-author the Tutor
- [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]], P-002, P-003, and Corpus-Boundary each govern a specific infrastructure decision; this doc maps them onto the topology
- [[MindFleet-Academy-Platform-Blueprint]] is the broader product vision; this doc is the architecture topology derived from and consistent with it

---

## Scope

**In scope:**
- Platform topology — all layers from frontend to data, including cross-cutting concerns
- System architecture diagram (mermaid): end-to-end component map
- Layer definitions: each layer's role and the governing doc that specifies it
- Component inventory and governance map: specified (locked/living) vs. forward-ref (spec pending)
- Request lifecycle: end-to-end student-query flow through the Governance Cycle stages
- Multi-tenancy topology: tenant_id + RLS Phase 1 seams
- 8-Layer Architecture mapping for the whole platform (extends Tutor-Architecture §3.2's Tutor-only mapping)
- Canon inheritance trace for all component-governance and 8-Layer mapping claims

**Not in scope:**
- Per-component specifications (Owner, Purpose, Interfaces, Dependencies, SLO/SLA) — these belong in component specs; the Component Inventory table (§4) references where those specs live or are pending
- Application database schema — forward-ref; governed in a future Data Model spec
- Engineering governance (CI/CD, test coverage, PR process) — forward-ref; governed in future Engineering-Governance spec

---

## System Architecture Diagram

```mermaid
flowchart TB
    STU["Students (B2C enrolled)"]
    ADM["Trainers / Admins\n(Phase 2 — FLAG-ADMIN)"]

    STU --> FE["Frontend\nReact 19 + TanStack Start / SSR\nCloudflare Workers"]
    ADM -.-> FE

    FE --> GW["API / Auth Gateway\nSupabase Auth · tenant_id context\nRLS · rate limits · plan enforcement\n(FLAG-GATEWAY: spec pending)"]

    GW --> SVC["Backend Services\nLearning Core · Progress · Mastery\nAssessments · Completion · Certificates\nEscalation Queue · Gamification events\n(FLAG-BACKEND: spec pending)"]

    GW --> LITELLM["LiteLLM Gateway\n(Layer 3 — Intelligence)\nModel routing · cost tracking\ncentral guardrails · model-swap seam"]

    LITELLM --> BRAIN["Brain — AWS Bedrock-Claude\n(Layer 5 — Reasoning)\nSonnet (complex) / Haiku (fast/cheap)\nMumbai ap-south-1 · no prompt logging"]

    BRAIN --> EYES["Eyes — C3 Hybrid Retrieval\n(Layer 4 — Perception)\npgvector HNSW cosine (dense)\n+ Postgres BM25 FTS (sparse)\nRRF fusion · nomic-embed-text v1.5"]

    BRAIN -->|"respond / abstain"| SVC
    BRAIN -->|"immutable audit log write\nAGF Rule 1 — Hands v1"| AUDIT["Audit Log\n(append-only · per-turn\nImmutable · AGF Rule 1)"]

    SVC --> ESC["Human Escalation Queue\nabstain / low-confidence → mentor\n(Blueprint D5)"]
    SVC --> GAM["Gamification\nTrophy.so · pseudonymous events\n(Phase 1 · no PII · Blueprint D4)"]
    SVC --> CERT["Certificate Engine\nPDF + unique verify URL\n(Phase 1)"]

    EYES --> PGVEC["C3 pgvector index\ncurriculum corpus only\nagent_scope: tutor · tenant_id + RLS"]
    SVC --> APPDB["Application tables\nenrollments · modules · progress\nassessments · completions · certs\ntenant_id + RLS on every table"]

    PGVEC -.-> DATALABEL["DATA LAYER\nSupabase Postgres · India region\nLayer 1 + 2"]
    AUDIT -.-> DATALABEL
    APPDB -.-> DATALABEL

    OBS["Observability\nLangfuse (LLM traces · evals)\nMetabase OSS (dashboards)\nRAPGAS CI gate\n(FLAG-OBS: spec pending)"] -.-> LITELLM
    OBS -.-> BRAIN
    OBS -.-> SVC
    OBS -.-> AUDIT

    GOV["Governance · Security · Compliance\n(Layer 8 — cross-cutting)\nGovernance Cycle per-turn · AGF Rules 1/5/6\nDPDPA · RLS · RAGAS CI gate\ncorpus boundary · Bedrock in-region"] -.-> GW
    GOV -.-> LITELLM
    GOV -.-> BRAIN
    GOV -.-> PGVEC
    GOV -.-> AUDIT
```

### How to read this diagram

Start at **Students** and follow the solid-line request path: Frontend → API/Auth Gateway → Backend Services (learning operations) or → LiteLLM Gateway (Tutor queries). The **Tutor subsystem** (LiteLLM → Brain → Eyes → C3 pgvector) is the primary AI inference path; the Quintuple Governance Cycle (5 stages) runs at single-query granularity within it. The three **Data Layer nodes** (C3 pgvector, Audit Log, Application tables) are all co-resident in Supabase Postgres, India region (Blueprint D9 — no second datastore in Phase 1). **Observability** and **Governance/Security** are cross-cutting: dotted lines indicate instrumentation and policy enforcement, not request flow. Components labelled **FLAG-**** are topology-placed with spec pending.

---

## Layer Definitions

Each layer below is described at topology level. Per-component specifications live in the governing doc cited — or are flagged as pending.

### Frontend Layer

Student-facing UI surfaces (web; mobile is Phase 2). Built on React 19 + TypeScript + TanStack Start (SSR), deployed on Cloudflare Workers. All user requests originate here and travel through the API/Auth Gateway; the Frontend never reaches the Database Layer directly.

**Governing reference:** [[MindFleet-Academy-Platform-Blueprint]] §3.1 (stack decisions).

> **FLAG-FRONTEND:** No Academy-specific Frontend spec yet authored. Component inventory, routing architecture, accessibility, style guide, and mobile path (Phase 2) are pending specification.

### API / Auth Gateway Layer

Single ingress point for all client requests. Responsibilities:
- Authentication and session management (Supabase Auth)
- Tenant context resolution: binding every request to its `tenant_id` (Blueprint D10; P-002 multi-tenancy)
- Row-Level Security enforcement at the database layer — every downstream read and write is tenant-scoped before it executes
- Rate limiting and plan enforcement (Phase 2 plan tiers)

Routes to either Backend Services (deterministic learning operations) or the LiteLLM Gateway (Tutor queries).

**Governing reference:** [[MindFleet-Academy-Platform-Blueprint]] §3.1, D10; [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] (RLS multi-tenancy pattern).

> **FLAG-GATEWAY:** No Academy-specific API Gateway spec yet authored. Authentication flows, session token lifecycle, DPDPA consent capture at enrollment, rate-limit configuration, and plan-enforcement logic are pending specification.

### Backend Services Layer

Deterministic business logic. Handles all non-Tutor student interactions:
- **Learning core:** module rendering and sequencing, lesson delivery (content as data), progress tracking, mastery-gated module unlocking
- **Assessment delivery:** drawing from the 810-question bank; immediate explanatory feedback; answer keys are delivered via a separate non-RAG path (Two-Consumer Split — see Corpus-Boundary)
- **Completion:** all-modules-complete + 95% mastery gate (Blueprint D7) → triggers certificate generation
- **Certificate engine:** PDF generation + unique verify URL + DB credential record (Phase 1); Open Badges 3.0 / W3C Verifiable Credentials (Phase 2, Blueprint §11)
- **Human escalation queue:** receives abstained / low-confidence Tutor queries; routes to mentor (Blueprint D5; escalation SLA is pending specification)
- **Gamification event emit:** pseudonymous ID + learning checkpoint events → Trophy.so (no PII; Blueprint D4)

**Governing reference:** [[MindFleet-Academy-Platform-Blueprint]] §5 (Learning Core), §6 (Gamification), §11 (Certificates), D5, D7.

> **FLAG-BACKEND:** No Academy-specific Backend Services spec yet authored. Application data model, API contracts, assessment engine delivery spec (the Two-Consumer Split non-RAG path per [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] §Two-Consumer Split), escalation queue SLA, and certificate schema are all pending specification.

### LiteLLM Gateway — Layer 3 (Intelligence)

AI gateway. All model calls route through LiteLLM — never directly to Bedrock from application code (P-001 D2 mandatory constraint). Responsibilities:
- Model routing: Sonnet for complex curriculum reasoning; Haiku for fast / cheap turns
- Cost tracking and budget enforcement
- Central guardrails (system-prompt governance scope)
- Model-swap seam: model backend is a configuration parameter, not a hardwired dependency (P-001 portability requirement)

**Governing reference:** [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] D2 (locked).

### Tutor Subsystem — Brain / Eyes / Hands (Layers 4, 5, 6 → 8)

The Tutor is a full LCM (Large Cognitive Model) instance: Brain + Eyes + Hands, all three instantiated, bounded by the read-only v1 constraint. Governed in full by [[Academy-Platform-Tutor-Architecture-v1.0]]. This document places the Tutor in platform context and cites it; it does not re-author the Tutor's architecture.

| LCM Component | Platform component | 8-Layer position |
|---|---|---|
| **Brain** | AWS Bedrock-Claude (Sonnet / Haiku, Mumbai ap-south-1) via LiteLLM | Layer 5 — Reasoning |
| **Eyes** | C3 hybrid retrieval: pgvector HNSW cosine (dense) + Postgres BM25 FTS (sparse), RRF fusion, nomic-embed-text v1.5 | Layer 4 — Perception |
| **Hands** | Audit log write ONLY (v1 deliberate constraint — AGF Rule 1 immutable per-turn record) | Layer 6 — Execution (bounded) |

**TAP constraint (v1):** The Tutor's Tool Abstraction Protocol profile is read-only. Only C3 retrieval and audit log writes are permitted. No additional tool actions in v1. Agentic capability requires a separate ADR before implementation.

**Full governing reference:** [[Academy-Platform-Tutor-Architecture-v1.0]] §3.1–§4.2; [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]; [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]; [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]; [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]].

### Data Layer — Supabase Postgres, India Region (Layers 1 + 2)

The single persistent data store for the entire platform. Supabase Postgres, India region. Three co-resident data domains (Blueprint D9 — "no second datastore in Phase 1"):

| Domain | Contents | Governing reference |
|---|---|---|
| **C3 pgvector index** | Curriculum corpus chunks; `agent_scope: tutor` documents only; HNSW index; tenant_id + RLS | [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]; [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] |
| **Application tables** | Enrollments, modules, lessons, progress, assessments, completions, certificates; tenant_id on every table; RLS enforced | Blueprint D10; **FLAG-DATA-MODEL: Data Model + RLS spec pending** |
| **Audit log** | Append-only per-turn Tutor interaction record; immutable (AGF Rule 1); serves as Langfuse analytics source | [[Academy-Platform-Tutor-Architecture-v1.0]] §6; [[AI-Governance-Framework-v1.0]] Rule 1; Blueprint §4.3 |

Layer 1 (Infrastructure) note: Supabase Postgres is the managed storage layer. Cloudflare Workers is the edge compute layer. AWS Bedrock (Mumbai ap-south-1) and Mac Mini Pro (nomic-embed-text v1.5 local inference) are the AI compute layers.

### Observability (Cross-cutting)

Logs, LLM traces, metrics, dashboards, and eval pipelines — applied across LiteLLM, Brain, Backend Services, and Data Layer. Dotted lines in the diagram indicate instrumentation, not request flow.

- **Langfuse** — LLM tracing, session grouping, cost/latency tracking, eval pipelines, abstention rate monitoring; self-hostable on Postgres (Blueprint §7)
- **Metabase OSS** — student progress dashboards, completion funnel, top-question analytics; self-hostable on Postgres (Blueprint §7)
- **RAGAS CI gate** — offline eval pipeline: faithfulness / answer relevance / context precision / context recall on golden Q&A set; Phase 1 release gate; blocks deployment on failure (Tutor-Architecture §6; P-003 D-d)

**Governing reference:** [[MindFleet-Academy-Platform-Blueprint]] §7; [[Academy-Platform-Tutor-Architecture-v1.0]] §6; [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] D-d.

> **FLAG-OBS:** No Academy-specific Observability spec yet authored. Langfuse self-hosting topology, Metabase dashboard design, RAGAS golden Q&A set authoring (hard dependency — see P-003 §Forward References), and Langfuse-to-Postgres schema are pending.

### Governance & Security (Cross-cutting — Layer 8)

Applied across API Gateway, LiteLLM Gateway, Brain, and Data Layer. Dotted lines in the diagram indicate policy enforcement, not request flow.

- **Quintuple Governance Cycle™** per-turn runtime (5 stages: Draft / Approve / Execute & Monitor / Audit / Learn) — [G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md) §2; Tutor-Architecture §3.3
- **AGF Rules 1 / 5 / 6** (immutable audit, source citation, confidence disclosure) — [[AI-Governance-Framework-v1.0]]
- **DPDPA compliance**: consent via Enrollment Agreement; in-region inference (Bedrock Mumbai, no prompt logging); Trophy.so pseudonymous events only; query_hash (not raw query) in audit log; data minimisation throughout
- **RLS**: tenant_id on all application and pgvector tables; Postgres RLS policies enforce isolation at the DB layer
- **RAGAS CI gate**: Phase 1 release gate; no deployment without RAGAS eval pass
- **Corpus boundary**: agent_scope: tutor fail-closed at index-build — enforced before embedding, not at query time

**Governing reference:** [[AI-Governance-Framework-v1.0]]; [G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md); [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]; [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]; Blueprint §12 (DPDPA compliance layer).

---

## Component Inventory & Governance Map

| Component | Status | Governing document(s) |
|---|---|---|
| Academy Tutor (full subsystem) | ✅ Specified — living | [[Academy-Platform-Tutor-Architecture-v1.0]] |
| Inference model + LiteLLM gateway | ✅ Specified — locked | [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] |
| pgvector vector store + HNSW + tenant_id + RLS | ✅ Specified — locked | [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] |
| RAG pipeline (chunking, hybrid retrieval, abstention thresholds) | ✅ Specified — locked | [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] |
| Corpus boundary + ingest contract | ✅ Specified — locked | [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] |
| C3 corpus (curriculum chunks in pgvector) | ✅ Specified — locked | [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]; [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] |
| Audit log (append-only per-turn schema) | ✅ Specified — living | [[Academy-Platform-Tutor-Architecture-v1.0]] §6; Blueprint §4.3 |
| Multi-tenancy seams (tenant_id + RLS) | ✅ Specified — locked | Blueprint D10; [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] |
| LiteLLM gateway (mandatory abstraction) | ✅ Specified — locked | [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] D2 |
| Frontend (React 19 + TanStack Start / Cloudflare Workers) | ⚑ Forward ref — spec pending | Blueprint §3.1 (stack only) — FLAG-FRONTEND |
| API / Auth Gateway (Supabase Auth + RLS) | ⚑ Forward ref — spec pending | Blueprint §3.1, D10 (intent only) — FLAG-GATEWAY |
| Learning core (modules, progress, mastery gate) | ⚑ Forward ref — spec pending | Blueprint §5 (intent only) — FLAG-BACKEND |
| Assessment engine (apparatus delivery — non-RAG path) | ⚑ Forward ref — spec pending | [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] §Two-Consumer Split (mandate only) |
| Certificate engine (PDF + verify URL) | ⚑ Forward ref — spec pending | Blueprint §11 (intent only) — FLAG-BACKEND |
| Human escalation queue (abstain → mentor) | ⚑ Forward ref — spec pending | Blueprint D5 (intent only) — FLAG-BACKEND |
| Gamification (Trophy.so Phase 1) | ⚑ Forward ref — spec pending | Blueprint D4, §6 (stack + data discipline only) |
| Application data model + RLS policies | ⚑ Forward ref — spec pending | Blueprint D10 (seams only) — FLAG-DATA-MODEL |
| Observability stack (Langfuse + Metabase OSS + RAGAS) | ⚑ Forward ref — spec pending | Blueprint §7; Tutor-Architecture §6; P-003 D-d — FLAG-OBS |
| Layer 7 Coordination (multi-agent) | ⚑ Forward ref — not yet architected | [[8-Layer-Architecture]] Layer 7 (canonical only) — FLAG-COORD |

**Key:** ✅ Specified = a locked or living doc formally governs this component and closes its architecture. ⚑ Forward ref = component is topology-placed and referenced in the Blueprint or Corpus-Boundary; a dedicated spec has not yet been authored. It is a committed build item with unspecified implementation — not a gap or an undecided choice.

---

## Request Lifecycle

End-to-end flow for the primary student use case: a question submitted to the Academy Tutor. This lifecycle ties together the per-turn Quintuple Governance Cycle™ (from [[Academy-Platform-Tutor-Architecture-v1.0]] §3.3) with the platform-layer request path.

Per [G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md) §5 fractal property: "A single tool call... flows through all 5 stages in milliseconds." The Tutor executes all 5 stages at single-query granularity.

```
[1] STUDENT → FRONTEND → API/AUTH GATEWAY
    React/TanStack UI → Supabase Auth session validation
    tenant_id bound to request → RLS enforced on all downstream DB operations

[2] BACKEND SERVICES → LITELLM GATEWAY        (Governance Cycle — Stage 1: Draft)
    Learning core routes Tutor query to LiteLLM Gateway
    System constructs a structured retrieval proposal, scoped to C3 only;
    defines the curriculum boundary for this turn

[3] EYES — C3 HYBRID RETRIEVAL               (Stage 1 → Stage 2 boundary)
    Dense path:  query embedded with nomic-embed-text v1.5
                 → pgvector HNSW cosine similarity → top-k dense candidates
    Sparse path: Postgres BM25 FTS (tsvector) → top-k sparse candidates
    RRF fusion → ranked result set

[4] APPROVE GATE                              (Governance Cycle — Stage 2: Approve)
    Grounding quality assessment against P-003-defined thresholds:
      similarity_score_floor = 0.70 (initial placeholder; RAGAS-calibrated)
      min_chunk_count = 2 (initial placeholder; RAGAS-calibrated)
    → APPROVED: sufficient grounding; proceed to reasoning (step 5)
    → ABSTAIN:  insufficient grounding; skip to step 7 (abstention path)

[5] BRAIN — REASONING + CITATION              (Stage 3: Execute & Monitor)
    LiteLLM → AWS Bedrock-Claude (Sonnet for complex, Haiku for fast turns)
    Reason over approved context only; no parametric-knowledge claims
    Generate response + inline citations (chapter_id + section_heading + source_path)
    Real-time grounding monitor: the system cannot reason without watching the grounding hold

[6] AUDIT LOG WRITE                           (Stage 4: Audit — Hands v1)
    Immutable per-turn log written BEFORE response is surfaced:
      session_id · turn_id · query_hash · retrieved_chunk_ids · similarity_scores
      model · latency_ms · decision (respond | abstain | error) · abstention_reason · timestamp
    AGF Rule 1 HARD STOP: if audit write fails → do not respond → escalate to error handling

[7] RESPOND or ABSTAIN
    → Respond:  styled grounded response + inline citations delivered to student UI
    → Abstain:  well-formed abstention message ("This is outside the curriculum I am
                authorised to teach") + trigger human escalation queue if D5 conditions met

[8] LANGFUSE TRACE + RAGAS EVAL              (Stage 5: Learn — observability)
    Per-turn trace logged to Langfuse: token cost, latency, abstention rate, model version
    RAGAS eval pipeline (offline CI gate) runs against golden Q&A set on each build:
      faithfulness · answer relevance · context precision · context recall
    Gate is pass/fail; build does not ship on failure
```

**Governance Cycle alignment:**

| Governance stage | Request lifecycle step | Governing reference |
|---|---|---|
| 1. Draft | [2] Retrieval proposal construction; C3 scope defined | Tutor-Architecture §3.3 Stage 1 |
| 2. Approve | [4] Grounding quality gate (P-003-defined thresholds) | Tutor-Architecture §3.3 Stage 2; P-003 D-d |
| 3. Execute & Monitor | [5] Brain reasoning + citation + real-time grounding watch | Tutor-Architecture §3.3 Stage 3 |
| 4. Audit | [6] Immutable per-turn log write (AGF Rule 1) | Tutor-Architecture §3.3 Stage 4; AGF Rule 1 |
| 5. Learn | [8] RAGAS CI gate (offline); Langfuse tracing | Tutor-Architecture §3.3 Stage 5; P-003 D-d |

**Note on "full vault" (GAP-04):** Blueprint D2 reads "Grounded RAG over the full vault." In architecture terms, "full vault" means the full *curriculum vault* (C3 corpus — documents carrying `agent_scope: tutor`). It does not mean the operational vault (HR, Finance, PMO, personas). This distinction is enforced architecturally by the Corpus Boundary. A wording remediation (GAP-04) is tracked in [[Academy-Platform-Tutor-Architecture-v1.0]] §Forward Refs.

---

## Multi-Tenancy

Multi-tenancy is a Phase 1 architectural seam (Blueprint D10): isolation architecture is built from day one; multi-tenant features are Phase 2.

**Architecture:**
- Every application table carries `tenant_id`
- Postgres RLS enforces tenant isolation at the database layer — no request can read or write data outside its `tenant_id` scope
- The C3 pgvector index carries `tenant_id` per chunk; RLS isolation applies to vector queries (P-002)
- The audit log carries `tenant_id` per record; compliance records are tenant-isolated

**Phase 1 (B2C MindFleet Academy):** Single tenant in operation; isolation seams in place. No per-college white-labeling, SSO, or college-admin dashboard.

**Phase 2 (multi-college deployment):** Per-college white-labeling, SSO, college-admin dashboards, per-institution content authoring. The Phase 1 `tenant_id + RLS` seam is the non-negotiable foundation for Phase 2 economics — retrofitting multi-tenancy is architecturally expensive (Blueprint §9 rationale).

**Governing reference:** [[MindFleet-Academy-Platform-Blueprint]] D10, §9; [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] D3 (multi-tenancy at vector layer).

---

## Relationship to the 8-Layer Architecture

This section maps the Academy Platform to the [[8-Layer-Architecture]] canonical framework. [[Academy-Platform-Tutor-Architecture-v1.0]] §3.2 maps the Tutor subsystem alone (Layers 2/4/5/8). This section extends that mapping to the whole platform.

> **Authority:** [[8-Layer-Architecture]] is a locked canonical document. Layer-role definitions are quoted verbatim in the table below. All Academy Platform instantiations must be consistent with — not contradictory to — the canonical layer definitions.

| Layer | Canonical role (verbatim) | Academy Platform instantiation |
|---|---|---|
| **Layer 1 — Infrastructure** | "Provides the physical and cloud foundation — compute, storage, networking, security." | Supabase Postgres (managed, India region); Cloudflare Workers (edge compute/SSR); AWS Bedrock (Mumbai ap-south-1, AI inference); Mac Mini Pro (local nomic-embed-text v1.5 inference, self-hosted) |
| **Layer 2 — Data** | "Ingests, structures, stores, and makes accessible all information the system needs to function. This is the memory layer." | Supabase Postgres: (1) C3 pgvector index (curriculum chunks); (2) Application tables (enrollments, modules, progress, assessments, completions, certificates); (3) Append-only audit log. All co-resident. All tenant_id-scoped with RLS. |
| **Layer 3 — Intelligence** | "Manages LLM selection, orchestration, prompt architecture, and model routing. Determines which model handles which cognitive task." | LiteLLM gateway: model routing (Sonnet for complex reasoning; Haiku for fast/cheap turns); cost tracking; central guardrails; model-swap seam (P-001 portability requirement) |
| **Layer 4 — Perception (Eyes)** | "Monitors the environment — operational state, external signals, anomalies, triggers. Converts raw signals into structured intelligence inputs." | C3 hybrid retrieval (pgvector HNSW cosine dense + Postgres BM25 FTS sparse, RRF fusion); Langfuse LLM trace monitoring (abstention rate, latency anomalies, cost signals); student progress signals (mastery state, completion threshold) |
| **Layer 5 — Reasoning (Brain)** | "The cognitive core. Receives structured inputs from Perception, applies domain-specific reasoning, produces decisions and plans." | AWS Bedrock-Claude (Sonnet for complex curriculum reasoning; Haiku for fast retrieval-confirmation turns); grounded reasoning over retrieved C3 context only; citation generation (chapter_id + section_heading + source_path); abstention decision |
| **Layer 6 — Execution (Hands)** | "Converts Reasoning outputs into actions — triggering workflows, integrating with external systems, generating documents, sending communications, updating records." | **Tutor v1: audit log write ONLY** (deliberate read-only constraint: "Hands that can act without constraint is a liability, not a capability"). Platform-level: styled response delivery to student UI; escalation queue trigger (abstained queries → mentor); Trophy.so pseudonymous event emit; certificate PDF generation. |
| **Layer 7 — Coordination** | "Manages multi-agent orchestration — ensuring that multiple AI personas operating simultaneously are coordinated, not conflicting." | **FLAG-COORD: Layer 7 is not yet architected for Academy v1.** Academy v1 is a single-agent system (the Tutor only); multi-agent coordination is not required. The human escalation queue (AI → human mentor for abstained queries) provides the sole v1 coordination mechanism — AI/human, not AI/AI. Phase 2 capability (multi-model routing, voice cascade via LiveKit/Pipecat) will require Layer 7 architecture; a separate ADR is required before Phase 2 build begins. |
| **Layer 8 — Governance** | "Oversight, compliance, audit trail, access control, decision logging, explainability." | Quintuple Governance Cycle™ per-turn (5 stages; Tutor-Architecture §3.3); AGF Rules 1/5/6 (audit, citation, confidence); DPDPA compliance (Enrollment Agreement consent; in-region Bedrock; no prompt logging; data minimisation); RLS (tenant_id; all tables); RAGAS CI gate (Phase 1 release gate); corpus boundary enforcement (agent_scope: tutor fail-closed at index-build) |

**Layer 6 note:** The 8-Layer canon states "Execution must be reversible, auditable, and bounded." The Tutor's v1 read-only Hands constraint is the direct implementation of this principle. The broader platform Execution surface (response delivery, event emit, certificate generation) is bounded by the same principle — all actions are audit-logged and tenant-scoped.

**Layer 7 note:** Academy v1 is single-agent. This is an intentional scoping decision for Phase 1, not an architectural gap. The escalation queue bridges AI and human — it is a coordination mechanism but not multi-agent AI coordination. The Flag-COORD trigger is Phase 2 multi-agent capability (voice cascade, multi-model routing), which requires a Layer 7 spec and ADR before implementation.

---

## Forward References

| Flag | Nature | Status |
|---|---|---|
| **FLAG-FRONTEND** | Academy Frontend spec (React 19 + TanStack Start / Cloudflare Workers): component inventory, routing, a11y, style guide, mobile path (Phase 2) | Pending — separate spec |
| **FLAG-GATEWAY** | API/Auth Gateway spec: Supabase Auth flows, session token lifecycle, DPDPA consent capture at enrollment, rate-limit configuration | Pending — separate spec |
| **FLAG-BACKEND** | Backend Services spec: learning core data model, API contracts, assessment engine (non-RAG delivery path; Two-Consumer Split), certificate schema, escalation queue SLA | Pending — separate spec; assessment engine is highest priority within this cluster (Corpus-Boundary mandate) |
| **FLAG-DATA-MODEL** | Application Data Model + RLS spec: table schema, RLS policy inventory, migration strategy | Pending — separate spec |
| **FLAG-OBS** | Observability spec: Langfuse self-hosting topology, Metabase dashboard design, RAGAS golden Q&A set authoring (hard dependency for P-003 D-d calibration + Phase 1 release gate) | Pending — RAGAS golden Q&A set is a Phase 1 launch-gate dependency (see P-003 §Forward References) |
| **FLAG-COORD** | Layer 7 Coordination spec: multi-agent orchestration for Phase 2 (voice cascade, multi-model routing); ADR required before Phase 2 build | Pending — Phase 2 trigger |
| **FLAG-ADMIN** | Trainer / Admin portal: role definition, permissions model, dashboard scope for Phase 2 multi-college | Pending — Phase 2 |
| **Master-KB** | [[Academy-Platform-Master-KB-v1.0]] — front door / map-of-content for this Tech KB | Living v1.0.1 — authored 2026-06-02 |

---

## Canon Inheritance

Every component-governance citation and 8-Layer mapping line must trace to a locked or living canonical source.

| Claim | Source | Trace status |
|---|---|---|
| Frontend: React 19 + TypeScript, TanStack Start (SSR), Cloudflare Workers | Blueprint §3.1 | ✅ VERIFIED — Blueprint §3.1 verbatim: "Frontend: React 19 + TypeScript, TanStack Start (SSR). Runtime/edge: Cloudflare Workers." |
| API Gateway: Supabase Auth; tenant_id context resolution; RLS | Blueprint §3.1, D10; P-002 | ✅ VERIFIED — Blueprint §3.1: "Data/auth/storage/realtime: Supabase." D10: "Multi-tenancy: Seams in Phase 1 (tenant_id + RLS)." P-002 D3: tenant_id + RLS at vector layer. |
| LiteLLM gateway: mandatory; all model calls through LiteLLM; never call Bedrock directly from app code | P-001 D2 (locked) | ✅ VERIFIED — P-001 D2: "LiteLLM Gateway — all Academy Tutor inference calls route through the LiteLLM gateway. Application code MUST NOT call Bedrock or any model API directly." |
| Brain: AWS Bedrock-Claude Sonnet (complex) + Haiku (fast); Mumbai ap-south-1; no prompt logging/training | P-001 D1 (locked) | ✅ VERIFIED — P-001 D1: "AWS Bedrock (Claude 3.5 Sonnet for complex… Claude 3 Haiku for simpler / fast-path turns) in Mumbai (ap-south-1) Region." Blueprint §3.1: "no prompt logging/training." |
| Eyes: pgvector HNSW cosine, 768-dim, nomic-embed-text v1.5 | P-002 (locked); P-001 NOTE-A | ✅ VERIFIED — P-002: "pgvector with HNSW index, cosine distance metric, 768 dimensions." P-001 NOTE-A: nomic-embed-text v1.5 adopted for Academy corpus by Founder commission. |
| Eyes: hybrid retrieval = dense pgvector + sparse Postgres BM25 FTS + RRF fusion | P-003 D-b (locked) | ✅ VERIFIED — P-003 D-b: "Dense path: pgvector HNSW cosine; Sparse path: Postgres full-text search (tsvector / BM25-style); Reciprocal Rank Fusion (RRF)." |
| Hands v1: audit log write ONLY; no tool actions; deliberate read-only constraint | Tutor-Architecture §3.2 (living) | ✅ VERIFIED — Tutor-Architecture §3.2: "Hands: AUDIT LOGGING ONLY… This is a deliberate v1 constraint, not a gap." |
| AGF Rule 1 hard stop: audit write failure → do not respond | Tutor-Architecture §4.2 + §6; AGF Rule 1 | ✅ VERIFIED — Tutor-Architecture §4.2: "Hard stop (AGF Rule 1). Do not respond to student. Escalate to system error handling." |
| Corpus gate: agent_scope: tutor fail-closed at index-build; physical exclusion (not query-time) | Corpus-Boundary (locked); VMA §8.2 | ✅ VERIFIED — Corpus-Boundary: "INDEX IF: agent_scope == 'tutor'; EXCLUDE IF: agent_scope is absent (fail-safe)." Physical exclusion before embedding. |
| Data Layer: pgvector inside Supabase Postgres; same instance; no second datastore Phase 1 | Blueprint D9; P-002 (locked) | ✅ VERIFIED — Blueprint D9: "Vectors: pgvector inside the same Supabase Postgres (no second datastore in Phase 1)." P-002: Supabase Postgres, India region. |
| Audit log schema: 10 required fields per turn | Tutor-Architecture §6 (living) | ✅ VERIFIED — Tutor-Architecture §6 per-turn log schema: session_id, turn_id, query_hash, retrieved_chunk_ids, similarity_scores, model, latency_ms, decision, abstention_reason, timestamp. |
| Multi-tenancy: tenant_id + RLS; Phase 1 seams, Phase 2 features | Blueprint D10, §9; P-002 D3 (locked) | ✅ VERIFIED — Blueprint D10: "Multi-tenancy: Seams in Phase 1 (tenant_id + RLS), features in Phase 2." P-002 D3: "Multi-tenancy: `tenant_id` column on the chunks table." |
| 95% mastery completion gate | Blueprint D7 | ✅ VERIFIED — Blueprint D7: "Completion threshold: 95% mastery on final assessment + all modules complete." |
| Human escalation queue: abstained / low-confidence → mentor; never leave student without an answer | Blueprint D5 | ✅ VERIFIED — Blueprint D5: "Doubt resolution: AI tutor + human-escalation queue for abstained/low-confidence queries (never leave a student without an answer)." |
| Gamification: Trophy.so; pseudonymous IDs + events only; no PII | Blueprint D4, §6 | ✅ VERIFIED — Blueprint D4: "Trophy.so SaaS — pseudonymous IDs + events only, no PII." |
| Observability: Langfuse (LLM tracing) + Metabase OSS (dashboards); both self-hostable | Blueprint §7 | ✅ VERIFIED — Blueprint §7: "basic dashboards via Langfuse (LLM traces, abstention rate, top questions, cost/latency) + Metabase (learners, progress, completion funnel)." |
| RAGAS CI gate: Phase 1 release gate; blocks deployment on failure | Tutor-Architecture §6 (living); P-003 D-d (locked) | ✅ VERIFIED — Tutor-Architecture §6: "Pass/fail gate on every build before deployment. Failure blocks release." P-003 D-d: RAGAS calibration drives abstention threshold finalisation. |
| Two-consumer split: Tutor (C3 RAG) vs. assessment engine (non-RAG delivery path) | Corpus-Boundary §Two-Consumer Split (locked) | ✅ VERIFIED — Corpus-Boundary: "Tutor (RAG agent): canon files only (pgvector index); Assessment engine: delivery/apparatus files (separate non-RAG path — direct vault read)." |
| Governance Cycle: 5 stages (Draft / Approve / Execute & Monitor / Audit / Learn); Möbius closure; fractal property | [G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md) §2, §5; Tutor-Architecture §3.3 | ✅ VERIFIED — G2 §2 verbatim: "five stages: Draft / Approve / Execute & Monitor / Audit / Learn." §5 fractal: "A single tool call flows through all 5 stages in milliseconds." |
| Layer 1 canonical role (verbatim) | [[8-Layer-Architecture]] Layer 1 | ✅ VERIFIED — verbatim: "Provides the physical and cloud foundation — compute, storage, networking, security." |
| Layer 2 canonical role (verbatim) | [[8-Layer-Architecture]] Layer 2 | ✅ VERIFIED — verbatim: "Ingests, structures, stores, and makes accessible all information the system needs to function. This is the memory layer." |
| Layer 3 canonical role (verbatim) | [[8-Layer-Architecture]] Layer 3 | ✅ VERIFIED — verbatim: "Manages LLM selection, orchestration, prompt architecture, and model routing." |
| Layer 4 canonical role (verbatim) | [[8-Layer-Architecture]] Layer 4 | ✅ VERIFIED — verbatim: "Monitors the environment — operational state, external signals, anomalies, triggers." |
| Layer 5 canonical role (verbatim) | [[8-Layer-Architecture]] Layer 5 | ✅ VERIFIED — verbatim: "The cognitive core. Receives structured inputs from Perception, applies domain-specific reasoning, produces decisions and plans." |
| Layer 6 canonical role + constraint (verbatim) | [[8-Layer-Architecture]] Layer 6 | ✅ VERIFIED — verbatim: "Converts Reasoning outputs into actions… Execution must be reversible, auditable, and bounded. Hands that can act without constraint is a liability, not a capability." |
| Layer 7 canonical role (verbatim) | [[8-Layer-Architecture]] Layer 7 | ✅ VERIFIED — verbatim: "Manages multi-agent orchestration — ensuring that multiple AI personas operating simultaneously are coordinated, not conflicting." FLAG-COORD: Academy v1 is single-agent; Layer 7 not yet architected. |
| Layer 8 canonical role (verbatim) | [[8-Layer-Architecture]] Layer 8 | ✅ VERIFIED — verbatim: "Oversight, compliance, audit trail, access control, decision logging, explainability." |
| LCM decomposition: Brain / Eyes / Hands; "An LLM is a component inside an LCM" | [[LCM-Architecture]] | ✅ VERIFIED — verbatim LCM component definitions; Tutor-Architecture §3.2 Canon Inheritance row 2–3. |
| Tutor is Layer A (B2C product); not one of the 13 MFQ Layer B persona pods | Tutor-Architecture §3.1 (living); [G1_Quintuple-Persona-Mesh-Architecture-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G1_Quintuple-Persona-Mesh-Architecture-Canon.md) | ✅ VERIFIED — Tutor-Architecture §3.1: "The Tutor is not one of the thirteen MFQ executive AI personas defined in G1. Those thirteen personas are all Layer B (internal MFQ)." |

---

## Live Production Reconciliation — AP-S12 (2026-08-20)

The topology remains the canonical design map, while the deployed Phase-1/early-commercial runtime profile is now recorded explicitly. The frontend and API are deployed on Fly.io; the frontend serves `https://learn.quintt.co.in`. The earlier Cloudflare Workers placement is a historical target assumption and requires a formal amendment before it is treated as current.

The deterministic learning path is live: frontend → API/Auth Gateway → backend learning services → Supabase Postgres. The lesson player consumes curriculum lesson metadata and renders the configured Hook, Block, Activity, and Session Closer sequence. Production request correlation and bounded frontend transport resilience are now cross-cutting operational controls governed by [[Production-Release-and-Observability-Baseline-v1.0]].

The Admin student-provisioning route exists in the deployed surface but currently has an open HTTP 500 incident at [[INC-001-admin-students-500]]. This operational exception does not change the learner topology or justify weakening RLS, auth, or frontend failure semantics.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.2 | 2026-06-02 | FLAG cleanup (Step 3.2.E): removed stale parent_document placeholder FLAG blockquote (header); updated Forward References Master-KB row from "Pending" to "Living v1.0.1 — authored 2026-06-02". Master-KB now exists. Frontmatter: version v1.0.1 → v1.0.2; last_updated 2026-06-02. | Founder via Cowork (build-governance engine) |
| v1.0.1 | 2026-06-02 | Advanced to living. Claude gate-review pass — topology composes P-001/P-002/P-003/Corpus-Boundary/Tutor-Architecture without contradiction; Governance Cycle (Stage-2 grounding gate) inherited correctly; 8-Layer mapping verbatim with honest Layer-7 FLAG-COORD; 19-component inventory (9 specified / 10 forward-ref) honestly flagged. Vendor specifics verified against Blueprint — Trophy.so (D4), Langfuse + Metabase (§7), Cloudflare Workers (§3.1), certificate PDF + verify URL + Open Badges 3.0 (§11) — all explicitly Blueprint-sourced; reclassified: none. FLAG-BACKEND noted as multi-spec cluster (assessment engine first per Corpus-Boundary Two-Consumer mandate). Founder solo-approved 2026-06-02; Mano co-review deferred. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-02 | Initial draft. Integrates P-001, P-002, P-003, Corpus-Boundary, and Tutor-Architecture into a single platform topology. Documents: §Intent (integrator mandate; no inline decisions); §Scope; §System Architecture Diagram (mermaid, all major components, cross-cutting concerns); §Layer Definitions (8 layers + 2 cross-cutting, governing docs cited, 5 FLAG items); §Component Inventory & Governance Map (19 components: 9 specified/locked-or-living, 10 forward-ref pending-spec); §Request Lifecycle (8-step student-query flow with Governance Cycle alignment table; GAP-04 "full vault" note); §Multi-Tenancy (Phase 1 seams vs. Phase 2 features); §8-Layer Architecture mapping (all 8 layers verbatim definitions mapped; FLAG-COORD Layer 7 noted; Layer 6 Hands constraint noted); §Forward References (8 FLAGS); §Canon Inheritance (28 claims traced, all VERIFIED). No new architectural decisions made inline; all FLAGS recorded. Status: draft — Mano co-review + Founder gate-review required before advance to living. | Anand Ganesan (Founder & MD) |
