---
title: Vault Recon Summary — MindFleet Academy Platform Build
type: reconnaissance
status: draft
version: v1.0
last_updated: 2026-05-30
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
related:
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[01_Academy-Blueprint](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/01_Academy-Blueprint.md)"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/00_Recon/Vault-Recon-Summary-v1.0.md
tags: [recon, platform-build, mindfleet-academy-platform, rag-corpus, curriculum-canon, seed-records]
---

> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Vault Recon Summary — MindFleet Academy Platform Build

> **Purpose:** Read-only reconnaissance of the Quintuple-KB vault, scoped to produce the seed data for the Platform Build project under `03_MindFleet-Academy-Platform/`. Two sections: (1) the curriculum canon that becomes the RAG corpus; (2) the Platform Blueprint parsed into seed records for the target sub-folder structure. Read May 30, 2026.

---

## SECTION 1 — CURRICULUM CANON (`03_Verticals/02_MindFleet-Academy/`)

---

### 1A — Structural Inventory (Depth 2)

```
02_MindFleet-Academy/
├── 00_Foundation/              4 files
├── 01_Workstreams/             7 files
├── 02_Canon-Layer-A/           3 files
├── 03_Canon-Layer-B/           7 files
├── 04_Canon-Layer-C/
│   ├── Foundational-Frameworks/  3 files
│   ├── Priority-1-Frameworks/    3 files
│   └── Tier-2-Expansions/       13 files
├── 05_Legal-Documents/         16 files  (+ 3 .pdf, 1 .docx)
├── 06_Delivery-Toolkit/
│   ├── Tier1/                  11 files
│   ├── Tier2/                   1 file
│   ├── FDP/                     4 files
│   └── Trainer-Certification/   2 files
│   (root)                       2 files
└── _system/                    9 files
```

**Total .md files: 86.** Non-md assets: 4 (3 .pdf, 1 .docx) — not ingestion candidates.

---

### 1B — Frontmatter Defect Map

This is the #1 gating blocker for RAG chunking. Defects fall into two categories.

**Category 1 — Missing frontmatter entirely (57 files):**

| Folder | Affected Files |
|--------|----------------|
| 01_Workstreams | WS3.6.D1, WS3.6.D2, WS3.6.D3, WS3.6.D4 (4/7) |
| 03_Canon-Layer-B | V3.2.4_SEBI-AI-Governance, V3.2.5_Companies-Act-AI-Governance, V3.2.6_Indian-Regulatory-Sector-Summary (3/7) |
| 04_Canon-Layer-C/Tier-2-Expansions | T2.V1.2.1_OWASP, T2.V2.2.1_NIST, T2.V2.2.2_EU-AI-Act, T2.V2.3.1_Indian-AI-Governance (4/13) |
| 05_Legal-Documents | All 16 files (16/16) |
| 06_Delivery-Toolkit (root) | Annual-Showcase-Playbook, Hackathon-Design-Template (2/2) |
| 06_Delivery-Toolkit/Tier1 | All 11 session files (11/11) |
| 06_Delivery-Toolkit/Tier2 | WS-T2-DT-00 (1/1) |
| 06_Delivery-Toolkit/FDP | All 4 FDP files (4/4) |
| 06_Delivery-Toolkit/Trainer-Certification | Both files (2/2) |
| _system | Canon-Cross-Reference-Map, Canon-Decisions-Log, Edu-OS-Reconnaissance-Methodology, Series-A-IR-Narrative (4/9) |

These files open with a Markdown heading or blockquote (e.g., `# Title` or `> **Layer:**`). No YAML block exists.

**Category 2 — Has frontmatter but uses non-Obsidian status vocabulary (27 files):**

| Status Value Used | Files Affected | Defect Type |
|-------------------|----------------|-------------|
| `canon-v1.0` | All 22 canon chapter files (02_Canon-Layer-A, 03_Canon-Layer-B, 04_Canon-Layer-C) + 4 Tier-2 expansions with FM | Non-Obsidian vocabulary; must map to `locked` |
| `documented (...)` with inline notes | WS2.4, WS2.5, WS2.6 (3 files) | Non-standard; must be resolved to `draft` or `living` |
| `locked (operational doctrine v1.0)` | 00_Foundation/02_Hybrid-IP-Doctrine.md | Non-standard inline note |
| `[draft \| review \| locked]` | One _system file | Template placeholder never filled |

**Summary:** 57 files lack frontmatter; ~27 have frontmatter but non-Obsidian status. Only 9 files (all in `_system/` and `00_Foundation/`) are fully compliant. **Zero canon chapter files are vault-compliant as-is.** Chunker will either skip or misclassify 84/86 files without a remediation pass first.

---

### 1C — Curriculum Map

**Phase-1 Pillars (AI Risk Landscape + Data Governance Foundations):**

| File | Layer | Tier | One-line Scope | Phase-1 Pillar |
|------|-------|------|----------------|----------------|
| V1.1.1_AI-Risk-Periodic-Table.md | C Foundational | 1 core (S02+S03) | 8-category proprietary risk classification for enterprise AI | **AI Risk Landscape** |
| V1.2.1_OWASP-Top-10-LLM.md | A External | 1 intro (S08) | OWASP's top 10 LLM application security risks | **AI Risk Landscape** |
| V2.2.1_NIST-AI-Risk-Management-Framework.md | A External | 1 intro (S06) | NIST's GOVERN/MAP/MEASURE/MANAGE framework | **Data Governance Foundations** |
| V2.2.2_EU-AI-Act.md | A External | 1 intro (S08) | EU risk-tiered AI regulation, extraterritorial scope | **AI Risk Landscape** |
| V2.3.1_Indian-AI-Governance-Policy-Framework.md | B Regulatory | 1 overview (S07) | India's evolving national AI policy trajectory | **AI Risk Landscape** |
| V2.4.1_Autonomous-Enterprise-Category.md | C Foundational | 1 (S01+S09) | Quintuple's AI-native enterprise end-state concept | **AI Risk Landscape** |
| V3.1.1_Eight-Pillars-of-Data-Governance.md | C Foundational | 1 core (S04+S05) | 8-pillar proprietary data governance framework | **Data Governance Foundations** |
| V3.2.1_DPDPA-2023.md | B Regulatory | 1 primary (S07) | India's data protection statute, rights and obligations | **Data Governance Foundations** |
| V3.2.2_RBI-Master-Direction.md | B Regulatory | 1 mention (S07) | IT governance and risk for banking institutions | **Data Governance Foundations** |
| V3.2.3_IRDAI-Guidelines.md | B Regulatory | 1 mention (S07) | Cyber/info security rules for insurance entities | **Data Governance Foundations** |
| V3.2.4_SEBI-AI-Governance.md | B Regulatory | 1 mention (S07) | AI and algo-governance for capital markets | **Data Governance Foundations** |
| V3.2.5_Companies-Act-AI-Governance.md | B Regulatory | 1 mention (S07) | Board accountability for AI under Companies Act | **Data Governance Foundations** |
| V3.2.6_Indian-Regulatory-Sector-Summary.md | B Synthesis | 1 frame (S07) | Synthesis of India's sectoral AI/data regulations | **Data Governance Foundations** |
| G2_Quintuple-Governance-Cycle.md | C Priority-1 | 1 intro (S06) | Quintuple's proprietary 4-phase governance lifecycle | **Data Governance Foundations** |

**Phase-2 (all other curriculum files):**

| File | Layer | Scope |
|------|-------|-------|
| G1_Quintuple-Persona-Mesh-Architecture.md | C Priority-1 | Multi-agent persona topology and routing (Tier-2, Pathway 3) |
| G3_Quintuple-Protocol-Stack.md | C Priority-1 | AGORA + TAP protocols for governed AI interaction (Tier-2, Pathway 3) |
| T2.V1.1.1 through T2.V3.2.3 (13 files) | C/A/B Tier-2 | Tier-2 pathway expansions of the 13 Tier-1 chapters |

**⚠ CONTENT GAPS — promised but no backing file:**
1. **Tier-2 session files**: Only `WS-T2-DT-00_Master-Programme-Architecture.md` exists; zero session-level files for Tier-2 delivery (10–15 sessions required per the tracker). The Tier-2 canon content exists, but the delivery scaffold does not.
2. **Builder Cohort specification**: Referenced in Blueprint §13 and B2C Sprint as a product tier; no vault file found.

---

### 1D — Canonical-Facts Inventory

Named frameworks/definitions present in vault, with structure type and parseability:

| Framework | File | Structure Type | Parseable As-Is |
|-----------|------|----------------|-----------------|
| AI Risk Periodic Table™ | V1.1.1 | Table (8 categories × attributes) | **YES** — but frontmatter non-compliant |
| Eight Pillars of Data Governance™ | V3.1.1 | Ordered list with sub-attributes | **YES** — but frontmatter non-compliant |
| Quintuple Governance Cycle™ | G2 | Phased diagram in prose + table | **YES** — but frontmatter non-compliant |
| Quintuple Protocol Stack™ (AGORA, TAP) | G3 | Protocol schema + table | **YES** — but frontmatter non-compliant |
| Quintuple Persona Mesh Architecture™ | G1 | Taxonomy + routing table | **YES** — but frontmatter non-compliant |
| NIST AI RMF | V2.2.1 | 4-function table with mappings | **YES** — but frontmatter non-compliant |
| EU AI Act risk tiers | V2.2.2 | Tiered classification table | **YES** — but frontmatter non-compliant |
| DPDPA 2023 | V3.2.1 | Statutory summary with obligation tables | **YES** — but frontmatter non-compliant |
| OWASP Top 10 LLM | V1.2.1 | Numbered list with description + mitigations | **YES** — but frontmatter non-compliant |
| Autonomous Enterprise Category | V2.4.1 | Conceptual framework, prose + stages | **YES** — but frontmatter non-compliant |
| RBI Master Direction | V3.2.2 | Sector summary with pillar mappings | **YES** — but frontmatter non-compliant |
| IRDAI Guidelines | V3.2.3 | Sector summary with pillar mappings | **YES** — but frontmatter non-compliant |
| SEBI AI Governance | V3.2.4 | Prose chapter, no frontmatter | **Partially** — content present, no FM, no chunker metadata |

**Not in vault as a discrete file:** LCM (Large Concept Model) exists only in `01_Canonical/Architecture/LCM-Architecture.md` — an internal architecture doc, not a curriculum chapter. The I=MC² equation document is similarly in `01_Canonical/Identity/`. Both are internal IP; whether they enter the RAG corpus requires a RAG Boundary ruling (see §1G).

---

### 1E — Assessment Bank

**The 810-question bank does NOT exist as a vault file. This is a hard dependency gap.**

The bank is referenced explicitly in:
- Platform Blueprint §4.2: "golden Q&A set (curated from the 810-question bank + expected cited sources)"
- Platform Blueprint §5: "assessments drawn from the existing 810-question bank with canonical answer keys"

What DOES exist: each canon chapter's YAML frontmatter includes `assessment_artefact_count` (e.g., 5 for V1.1.1, 4 for V3.1.1). Session facilitation files (WS-T1-S01 through S10) contain session-level learning objectives and some embedded MCQ examples within prose. These are NOT a structured, parseable question bank.

**Implication for Platform Build:** The golden Q&A eval gate (Blueprint §4.2, required before launch) cannot be constructed from vault files alone. The 810-question bank must be either (a) authored as a vault file (canonical location: `03_MindFleet-Academy-Platform/00_Recon/` is not right — should be under `02_MindFleet-Academy/` once authored), or (b) supplied externally and imported. This is an M2 dependency (tutor eval gate) per the build milestones.

---

### 1F — Phase-2 Assets Inventory

| Filename | Folder | One-line Scope |
|----------|--------|----------------|
| WS-FDP-00_Master-Architecture.md | 06_Delivery-Toolkit/FDP | Master architecture for the Faculty Development Programme (trainer-facing, 6 days) |
| WS-FDP-D01_AI-Governance-Foundations.md | 06_Delivery-Toolkit/FDP | FDP Day 1: AI governance foundations for faculty trainers |
| WS-FDP-D02-D04_Data-Architecture-Regulation-Cofacilitation.md | 06_Delivery-Toolkit/FDP | FDP Days 2–4: data architecture, regulation, co-facilitation training |
| WS-FDP-D05-D06_Assessor-Training-Certification.md | 06_Delivery-Toolkit/FDP | FDP Days 5–6: assessor calibration and trainer certification |
| WS-TC-00_Trainer-Certification-Programme.md | 06_Delivery-Toolkit/Trainer-Certification | Full trainer certification programme architecture |
| WS-TC-01_Anchor-Paper-Specification.md | 06_Delivery-Toolkit/Trainer-Certification | Anchor paper spec for trainer certification assessment |
| Hackathon-Design-Template.md | 06_Delivery-Toolkit | Hackathon design template for cohort/event-based phases |
| Annual-Showcase-Playbook.md | 06_Delivery-Toolkit | Annual Showcase programme design and logistics |
| WS3.6.D1–D4 (4 files) | 01_Workstreams | Tier-2 capstone system: integration arch, pathway selection, examiner training, defence protocol |
| WS-T2-DT-00_Master-Programme-Architecture.md | 06_Delivery-Toolkit/Tier2 | Tier-2 programme architecture (session files absent — see §1C gap) |

---

### 1G — RAG Corpus Boundary (Blueprint D11)

**Files that MUST NOT enter the student-facing RAG corpus:**

| Folder / File | Reason |
|---------------|--------|
| `05_Legal-Documents/` (all 16) | Employment contracts, MoUs, IP doctrine, HR agreements — internal legal |
| `_system/` (all 9) | Operational vault management: Canon Decisions Log, Authoring Workload Tracker, IR Narrative, Version Control Discipline, Naming Conventions, Edu-OS Recon Methodology, Open Questions Register |
| `00_Foundation/02_Hybrid-IP-Doctrine.md` | Internal IP classification doctrine |
| `01_Workstreams/WS3.6.D2–D4` | Examiner training materials, assessor calibration — not student-facing curriculum |
| `01_Canonical/Identity/` (all 10 files) | Founder cognitive profile, Canonical-Facts (cap table), Emotional-Pattern-Index, Core-Axioms, etc. |
| `01_Canonical/Architecture/Cowork-Operating-Protocol-v1.0.md` | Internal ops protocol |
| `01_Canonical/Architecture/Platform-Architecture-ADR-v1.0.md` | Internal engineering ADR |
| `01_Canonical/Architecture/Vault-Architecture-ADR-v1.0.md` | Internal vault governance |
| `01_Canonical/Architecture/Vector-Memory-Architecture-ADR-v1.0.md` | Internal infrastructure ADR |
| `01_Canonical/Architecture/MindFleet-Architecture-Rules-v1.0.md` | Internal build governance |
| `01_Canonical/Architecture/AI-Governance-Framework-v1.0.md` | Internal governance framework |
| `01_Canonical/Frameworks/The-Balloon-Principle.md` | Internal strategic principle |

**Files in `01_Canonical` that ARE teachable canon — belong in the RAG corpus:**

| File | Rationale |
|------|-----------|
| `01_Canonical/Architecture/Autonomous-Enterprise.md` | Core concept taught in V2.4.1; canonical source |
| `01_Canonical/Architecture/LCM-Architecture.md` | Referenced in curriculum as the I=MC² architecture foundation |
| `01_Canonical/Architecture/I-equals-MC2.md` | Referenced in curriculum; grounding for autonomous enterprise concept |
| `01_Canonical/Architecture/8-Layer-Architecture.md` | Grounds the "live governed system" claim; students tour this in Phase-2 walkthrough |
| `01_Canonical/Architecture/Multi-Model-Hybrid-LCM-v1.0.md` | Contextualises persona mesh (G1) teaching |

**Open question for Anand:** The five files above are internal Hybrid IP. Blueprint D11 specifies the corpus as "curriculum chapters + named frameworks." These files are the canonical versions of concepts V2.4.1 and G1/G2/G3 teach — they are not the chapters, but they are the authoritative sources behind them. Ruling needed: include as supplementary grounding context (with `classification: Hybrid IP` filter applied at retrieval), or exclude and rely solely on the curriculum chapter versions.

---

## SECTION 2 — PLATFORM-GOVERNANCE SEED (from Blueprint + Sprint Docs)

---

### 2A — Components → `01_Architecture/`

| Name | Layer | Owner | Risk Category |
|------|-------|-------|---------------|
| React 19 + TanStack Start (SSR) | Presentation | Unassigned | Low — existing stack |
| Cloudflare Workers | Edge/Runtime | Unassigned | Low — existing stack |
| Supabase (Postgres + Auth + Storage + Realtime) | Data & Auth | Unassigned | Medium — multi-tenant RLS correctness |
| pgvector (HNSW index inside Supabase) | Vector Store | Unassigned | Medium — retrieval quality |
| LiteLLM (self-hosted gateway) | AI Gateway | Unassigned | High — central cost/guardrail/model-swap control |
| LlamaIndex / Custom RAG Pipeline | RAG Orchestration | Unassigned | High — accuracy is brand-critical |
| Embedding Model (BGE-M3 / OpenAI / Cohere) | AI — Embeddings | Unassigned | Medium — residency vs cost; choice open (§18.1) |
| Reranker (Cohere Rerank / cross-encoder) | AI — Reranking | Unassigned | Medium — precision gate |
| Claude Sonnet @ AWS Bedrock Mumbai | LLM — Generation | Unassigned | High — in-region, no prompt logging |
| Trophy.so | Gamification (Phase 1 SaaS) | Unassigned | Medium — pseudonymous data discipline; Phase-2 migration risk |
| Langfuse (self-hosted) | LLM Observability | Unassigned | Low — observability, not production path |
| Metabase OSS | Analytics Dashboards | Unassigned | Low — read-only analytics |
| Audit Log / model_decisions table | Governance Substrate | Unassigned | High — append-only; DPDPA compliance + governance curriculum artifact |
| Human Escalation Queue | Oversight Layer | Unassigned | High — SLA and staffing undefined (§18.3 gap) |

---

### 2B — Specs → `02_Specs/`

| Title | Type | Status | Primary Component |
|-------|------|--------|-------------------|
| Intelligent Tutor & RAG Pipeline Spec | feature-spec | draft | LlamaIndex + LiteLLM + Claude Bedrock |
| Learning Core Spec (modules, progression, mastery gate) | feature-spec | draft | Supabase + React UI |
| Gamification Spec (Trophy.so Phase 1) | feature-spec | draft | Trophy.so |
| Certificate Spec (PDF + verify URL; P2 Verifiable Credentials) | feature-spec | draft | Supabase + PDF generation |
| Analytics Spec (Langfuse + Metabase) | feature-spec | draft | Langfuse + Metabase OSS |
| DPDPA Compliance Spec | compliance-spec | draft | Supabase + Bedrock + Trophy.so |
| Governance Observability Spec (Phase 2 walkthrough) | feature-spec | draft | Audit Log + NIST-RMF mapping |

---

### 2C — ADRs → `03_ADR/`

Each D1–D10 becomes one ADR file. Inheritance from `01_Canonical/Architecture/Platform-Architecture-ADR-v1.0.md` noted.

| Decision | Context (1 line) | Consequence (1 line) | Inherits from Canonical ADR |
|----------|-----------------|----------------------|-----------------------------|
| D1: Build vs rent | Off-the-shelf LMS cannot serve as a live governance walkthrough or Phase-2 college deployment | Full ownership; higher build cost; zero vendor lock-in on core | **Yes** |
| D2: Tutor type — grounded RAG | A chatbot without grounding will hallucinate on governance content; brand-ending on this platform | Citation + abstention mandatory; eval gate before every release | **Yes** |
| D3: Inference location — Bedrock Mumbai | DPDPA requires in-region processing; Bedrock Mumbai satisfies governance-purity from Phase 1 | AWS-only for LLM in Phase 1; no direct Anthropic API calls in production | **Yes** |
| D4: Gamification — Trophy.so Phase 1 | Need fast, polished gamification without building in-house; Trophy.so allows pseudonymous events | PII never sent to Trophy; re-evaluate at multi-tenant (§18.6) | No |
| D5: Doubt resolution — AI + human escalation | Students must never be left without an answer; abstention without escalation is a failure | Human queue must be staffed; SLA undefined — open risk (§18.3) | No |
| D6: Content ownership — AG→Sharmila handoff | Founder content bottleneck is the long pole; Sharmila populates templated structure | Handoff trigger must be defined precisely before M2 | No |
| D7: Completion threshold — 95% mastery | Certificate credibility requires demonstrable mastery; lower threshold devalues the credential | All assessments drawn from 810-bank; bank must be in vault | No |
| D8: Hackathons — Phase 2 | Cohort/event model incompatible with self-paced Phase-1; requires platform and cohort infrastructure | Hackathon-Design-Template.md in vault; activation deferred | No |
| D9: Voice layer — Phase 2 | Tamil/Indian-English vendor bake-off must precede commitment; timing risk in Phase-1 window | LiveKit/Pipecat + Deepgram + ElevenLabs stack specified; validation required | No |
| D10: Multi-tenancy — seams in Phase 1 | Retrofitting tenant isolation is expensive; build it in even for single-tenant Phase 1 | `tenant_id` + RLS on every table; colleges added in Phase 2 without schema change | **Yes** |

---

### 2D — API → `04_API/`

**The Platform Blueprint does not formally specify any API contract. This is a gap.**

Endpoints derivable from §3.3 logical flow:

| Endpoint (Provisional) | Method | Derivation Source |
|------------------------|--------|-------------------|
| `/tutor/query` | POST | §3.3 flow: student question → RAG → response |
| `/tutor/escalate` | POST | §4.1 step 6: abstained/low-confidence → human queue |
| `/progress/:student_id` | GET | §5: mastery-gated progression |
| `/assessment/submit` | POST | §5: 810-bank questions → mastery gate |
| `/certificate/:id/verify` | GET | §11: public verify URL |
| `/auth/*` | — | Supabase Auth (not custom) |

**All of the above are inferred, not specified. API contract authoring is a P1 gap before M2 engineering begins.**

---

### 2E — Data Model & RLS → `05_Data-Model/`

Seed records from Blueprint §3.2 and §4.3:

| Table | Tenant Scoped | RLS | Risk Notes |
|-------|--------------|-----|------------|
| `tenants` | No (root) | Owner-only write | Config + white-label settings per tenant |
| `students` | Yes | `tenant_id = auth.tenant_id` | Pseudonymous ID exposed to processors; consent_records stored here |
| `enrollments` | Yes | `tenant_id` | Progress, mastery_score, module completion timestamps |
| `assessments` | Yes | `tenant_id` | Question draw from bank, answers, scoring; 95% gate computed here |
| `model_decisions` (audit log) | Yes | `tenant_id`; append-only, no UPDATE/DELETE | The governance record: question, chunk_ids, answer, citations, style_mode, confidence, latency_ms, token_cost, escalated_bool, timestamp |
| `certificates` | Yes | `tenant_id` | cert_id, verify_url, issued_at; read-public for verify endpoint |
| `vault_chunks` | No (shared corpus) | Read-only for all tenants | Chunk content, embedding vector (HNSW), source_doc, section_title; NOT tenant-isolated |
| `escalation_queue` | Yes | `tenant_id` | Abstained queries pending human review; SLA undefined (§18.3 gap) |

**RLS correctness on `model_decisions` is the highest-risk seam.** An RLS misconfiguration here exposes one college's learner interaction data to another — a DPDPA breach and a trust-ending event.

---

### 2F — Runbooks → `06_Runbooks/`

| Runbook | Trigger | Owner |
|---------|---------|-------|
| Escalation-Queue Handling | Student query abstained or low-confidence; escalated_bool = true | Sharmila / Mentor |
| Golden-Set Eval Gate | Pre-launch; post any vault content change or model version change | Engineering + Content |
| Vault Ingestion & Chunking | New curriculum chapter added to vault; frontmatter changed | Engineering |

---

### 2G — Engineering Governance → `07_Engineering-Governance/`

**Risk register (from Blueprint §17, 9 risks):**

| Risk | Impact | Mitigation |
|------|--------|------------|
| Tutor hallucination | Brand-ending on a governance platform | Citation + abstention + golden-set gate + escalation queue |
| Content lags engineering | Empty platform at launch | Parallel workstream; Sharmila handoff trigger at M1 |
| Founder-load convergence (Vector 4) | Launch slip | 8 hr/week Academy cap; scope to two pillars only |
| Style prompting degrades accuracy | Wrong answers in casual register | Decouple style from facts; faithfulness checks across all style modes |
| Bedrock setup overhead | Eats Phase-1 window | Wire in M1; gateway fallback only |
| Trophy.so PII/residency exposure | DPDPA violation | Pseudonymous events only; Phase-2 in-house migration |
| Multi-tenancy retrofit | Expensive rework if deferred | Seams built in Phase 1 per D10 |
| Under-18 students in Phase 2 | DPDPA children's-data violation | 18+ default; guardian pipeline before any minor onboarding |
| Gamification over-reliance | Churn when rewards lapse | XP tied to mastery checkpoints, not logins |

**Open architecture questions (from Blueprint §18, 10 items — governance backlog):**

1. Embedding model final choice: managed BGE-M3 vs OpenAI vs Cohere (residency vs ops cost trade-off)
2. Canonical-facts store design: separate index, structured table, or weighted chunks?
3. Escalation SLA and mentor queue staffing at scale
4. Chunking strategy validation against actual vault YAML frontmatter and chapter layer structure
5. Certificate verification page design and credential schema (Open Badges 3.0 forward-compatibility)
6. Trophy.so event model and Phase-2 in-house migration path
7. Multi-tenant content model: shared canon vs per-college overrides (authoring model for Phase 2)
8. Voice persona and Tamil/Indian-English vendor bake-off (Phase 2 only)
9. Learner modeling approach: BKT vs DKT; data requirements from Phase-1 capture
10. Governance-walkthrough dashboard UX for Phase-2 student tour

---

### 2H — Gaps (Build Backlog — items target structure needs that Blueprint does not specify)

| Gap | Severity | Note |
|-----|----------|------|
| 810-question bank absent from vault | **Critical (P0)** | M2 eval gate blocked; must be authored and added to vault as a structured file before assessment engine can be built |
| API contract not specified | **High (P1)** | No endpoint schema in Blueprint; all of §2D above is inferred; formal API-Contracts file needed before M2 engineering |
| Escalation SLA undefined | **High (P1)** | Runbook cannot be written without SLA; mentor queue staffing at scale unresolved |
| Builder Cohort spec absent | **Medium (P2)** | Referenced in Sprint doc as a product tier; no vault file exists |
| Chunking strategy unvalidated | **Medium (P2)** | §18.4: must test against actual YAML frontmatter structure; canon-v1.0 non-standard status may cause chunker to discard files |
| Canonical-facts store design open | **Medium (P2)** | §18.2: affects retrieval precision for highest-stakes queries (framework definitions) |
| RAG corpus boundary ruling pending | **High (P1)** | The five `01_Canonical/Architecture/` files (Autonomous-Enterprise, LCM, I=MC², 8-Layer, Multi-Model-Hybrid-LCM) need an explicit include/exclude ruling before chunking begins |
| Tier-2 session files absent | **Medium (P2)** | Only WS-T2-DT-00 exists; 10–15 session scaffold files unwritten; Phase-2 tutor will have no grounding for Tier-2 delivery |
| Frontmatter remediation scope | **Critical (P0)** | 84/86 curriculum files non-compliant; RAG chunker will fail or misclassify without a remediation pass |

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-05-30 | Initial reconnaissance. Read-only; no vault writes outside this file. | Founder via Cowork |
