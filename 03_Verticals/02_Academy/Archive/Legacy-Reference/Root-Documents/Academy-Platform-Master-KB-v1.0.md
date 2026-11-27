---
title: "Academy Platform — Master Knowledge Base"
type: vertical-kb
status: living
version: v1.0.1
last_updated: 2026-06-02
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - ctopod
related:
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[MindFleet-Academy-Platform-Programme-Charter-v1.0]]"
  - "[[MindFleet-Academy-Platform-Programme-Tracker.xlsx]]"
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md)"
  - "[G1_Quintuple-Persona-Mesh-Architecture-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G1_Quintuple-Persona-Mesh-Architecture-Canon.md)"
  - "[G3_Quintuple-Protocol-Stack-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G3_Quintuple-Protocol-Stack-Canon.md)"
  - "[V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md)"
  - "[G0_Quintuple-AI-Governance-Framework-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G0_Quintuple-AI-Governance-Framework-Canon.md)"
  - "[[8-Layer-Architecture]]"
  - "[[LCM-Architecture]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: "03_Verticals/02_Academy/Archive/Legacy-Reference/Root-Documents/Academy-Platform-Master-KB-v1.0.md"
tags: [vertical-kb, master-kb, academy-platform, map-of-content, living]
---

> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

> **FLAG — parent_document:** No vertical portfolio index exists in the vault at this time. The closest structural parents are [[Engineering-and-Technology-Blueprint-v1.0]] (functional engineering authority) and the [[Vault-Index-v1.0]] (vault-level index). When a vertical portfolio index is authored, update the `parent_document` field accordingly. Founder decision required.

> **FLAG — child doc placeholder cleanup:** The child documents below all carry a `parent_document: [[Academy-Platform-Master-KB-v1.0]]` field and a body FLAG noting this Master-KB did not yet exist. Now that this document exists, those body FLAGs may be removed in a follow-on sweep. Affected docs: System-Architecture §header, Tutor-Architecture §header, P-001, P-002, P-003, Corpus-Boundary. The `parent_document` fields in those docs are already correctly set — no frontmatter change needed, body FLAG removal only.

---

# Academy Platform — Master Knowledge Base

## Intent

This document is the **entry point** for everything under `03_Verticals/02_Academy/`. It is a map-of-content and orientation guide — not an architectural decision document. All decisions are in the ADRs and subsystem specs indexed below; this document links to them.

The Academy Platform is the learning technology infrastructure for MindFleet Academy: an AI-native, governance-first LMS that puts the Quintuple Governance Cycle™ into practice on every student interaction. The Tutor is the product's primary defensibility claim — it cites, abstains, and logs in front of the learner, turning abstract governance principles into observable behaviour.

**What this folder contains:**

- Platform architecture specifications (System-Architecture, Tutor-Architecture, Corpus-Boundary)
- Platform Architecture Decision Records (P-001, P-002, P-003)
- Reconnaissance and build governance documentation

**What this folder does not contain:**

- Curriculum canon (chapters, frameworks, assessment banks) — those live in `03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/` (see §Curriculum Links below)
- Programme execution tracking (PMO, RAID, risk, velocity) — that lives in `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/`
- Component-level specs not yet authored (Frontend, Gateway, Backend, Data Model, Observability) — listed as pending in §Forward-Ref / Pending Specs below

---

## Document Index

All platform governance documents, by type and current status as of 2026-06-02.

### ADR Umbrella (canonical)

| Document | Type | Status | Version | Governs |
|---|---|---|---|---|
| [[Platform-Architecture-ADR-v1.0]] | canonical-adr | locked | v1.0 | ADR framework governance — all Academy Platform ADRs inherit from and cite this. Located: `01_Canonical/Architecture/` |

### Platform ADRs

All three ADRs are governed by [[Platform-Architecture-ADR-v1.0]]. Each records a locked architectural decision; changes require a new ADR or a ratified amendment.

| Document | Status | Version | Decision governed |
|---|---|---|---|
| [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] | locked | v1.0.1 | LiteLLM inference gateway as mandatory routing layer; all model calls via LiteLLM; never call Bedrock directly from application code |
| [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] | locked | v1.0.1 | pgvector + HNSW as the vector store; tenant-isolated via `tenant_id` + RLS; Supabase managed postgres |
| [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] | locked | v1.0.1 | RAG pipeline: chunking strategy, hybrid retrieval, reranking, abstention threshold, RAGAS CI gate |

### Architecture Specifications

| Document | Type | Status | Version | Governs |
|---|---|---|---|---|
| [[Academy-Platform-System-Architecture-v1.0]] | vertical-kb | living | v1.0.1 | Full platform topology; component layer definitions; forward-ref inventory for pending specs (see §Forward-Ref below) |
| [[Academy-Platform-Tutor-Architecture-v1.0]] | vertical-kb | living | v1.0.3 | Tutor persona identity (Layer A); per-turn Governance Cycle runtime (5 stages); grounding + citation + abstention contracts; 8-Pillars embodiment; observability requirements |
| [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] | vertical-kb | locked | v1.0.1 | Corpus partition (C1 internal / C2 apparatus / C3 tutor-facing); ingest contract; `agent_scope: tutor` wall; Two-Consumer Split (Tutor vs Assessment Engine) |

---

## Reading Order

The recommended path for a new engineer onboarding to the Academy Platform:

**Step 1 — Platform topology (start here)**
[[Academy-Platform-System-Architecture-v1.0]] — understand the full system: Frontend → Gateway → Backend + LiteLLM → pgvector → Supabase. Establishes component vocabulary and the layer model before reading any subsystem doc.

**Step 2 — The Tutor (the primary product)**
[[Academy-Platform-Tutor-Architecture-v1.0]] — the Governance-First AI product persona. Per-turn Governance Cycle, grounding contract, abstention logic, failure modes, observability. The moat is the product — read this before any build work on the Tutor.

**Step 3 — Locked architectural decisions (read before coding)**
- [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] — LiteLLM is mandatory; no direct model calls.
- [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] — pgvector + HNSW; tenant isolation architecture.
- [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] — RAG pipeline parameters; abstention calibration; RAGAS CI gate.

These are locked. They govern the build. If you believe a decision needs to change, the path is a new ADR — not an edit.

**Step 4 — The corpus wall (the safety boundary)**
[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] — what the Tutor can and cannot see. C1/C2/C3 partition, `agent_scope` enforcement at index-build, Two-Consumer Split. The corpus boundary is an architectural safety constraint: apparatus files (answer keys, rubrics, assessments) are physically excluded from the Tutor's retrieval path.

**Step 5 — ADR governance framework (before proposing an ADR)**
[[Platform-Architecture-ADR-v1.0]] — canonical ADR framework. How to write an ADR, what makes a decision ratifiable, the approval chain.

---

## Forward-Ref / Pending Specs

Components defined in [[Academy-Platform-System-Architecture-v1.0]] §Forward References that do not yet have authored specification documents. These are **forward references**, not implied-built components — none of the specs below exists until explicitly authored and linked here.

| Flag | Component | Priority | Status |
|---|---|---|---|
| **FLAG-BACKEND** | Backend Services spec: learning core data model, API contracts, **Assessment Engine** (non-RAG delivery path; Two-Consumer Split counterpart to Tutor), certificate schema, escalation queue SLA | Phase 1 — Assessment Engine is highest priority (required for Corpus-Boundary Two-Consumer Split mandate; LG-1 launch gate) | ⚑ Spec pending |
| **FLAG-OBS** | Observability spec: Langfuse self-hosting topology, Metabase dashboard design, **RAGAS golden Q&A set authoring** | Phase 1 — RAGAS golden Q&A set is a hard launch-gate dependency (P-003 D-d calibration; Phase 1 release gate) | ⚑ Spec pending |
| **FLAG-DATA-MODEL** | Application Data Model + RLS spec: table schema, RLS policy inventory (enrollments, modules, progress, assessments, certificates, completions — all with `tenant_id`), migration strategy | Phase 1 | ⚑ Spec pending |
| **FLAG-GATEWAY** | API / Auth Gateway spec: Supabase Auth flows, session token lifecycle, DPDPA consent capture at enrollment, rate-limit configuration, plan-enforcement logic | Phase 1 | ⚑ Spec pending |
| **FLAG-FRONTEND** | Frontend spec: React 19 + TanStack Start / Cloudflare Workers; component inventory, routing architecture, accessibility, style guide | Phase 1 | ⚑ Spec pending |
| **FLAG-COORD** | Layer 7 Coordination spec: multi-agent orchestration for Phase 2 (voice cascade, multi-model routing); ADR required before Phase 2 build | Phase 2 trigger | ⚑ Spec pending |
| **FLAG-ADMIN** | Trainer / Admin portal: role definition, permissions model, dashboard scope for Phase 2 multi-college | Phase 2 trigger | ⚑ Spec pending |

When any of these specs is authored, it should be added to the Document Index above and linked here with its actual status.

---

## Relationship to the Build Programme

This folder governs the **technical architecture**. The build programme and execution tracking live separately.

| Resource | Location | Purpose |
|---|---|---|
| [[MindFleet-Academy-Platform-Blueprint]] | `03_Verticals/02_Academy/` | Product vision; Phase 1 + Phase 2 scope; locked decisions D1–D11; the spine the architecture expands |
| [[MindFleet-Academy-Platform-Programme-Charter-v1.0]] | `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/` | Build programme governance; workstreams; RAID; Gantt milestones; launch gates LG-1/LG-2/LG-3 |
| [[MindFleet-Academy-Platform-Programme-Tracker.xlsx]] | Workspace folder (linked from Charter) | Live task tracker; sprint velocity; workstream progress by engineer |
| [[Operations-and-PMO-Blueprint-v1.0]] | `02_Functions/07_Operations-and-PMO/` | Functional PMO authority; governs the Programme Charter methodology |

**Build programme → architecture links:** The Programme Charter tracks Workstream C (Assessment Engine spec) and Workstream D (spec delivery for FLAG-BACKEND cluster) as outstanding items. When those specs are delivered, they will be added to the Document Index above. The Charter is the execution tracker; this Master-KB is the architectural index — they complement, not duplicate.

---

## Curriculum Canon Embodied

The Tutor grounds on, and pedagogically embodies, the following canonical frameworks. Status reflects the 2026-06-02 canon-status audit — honest, not aspirational.

| Framework | Chapter | Canon file | Version | Status | Embodiment in Tutor |
|---|---|---|---|---|---|
| **Quintuple Governance Cycle™** | 2.4.3 | [G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md) | v1.0 | **locked** | Per-turn Governance Cycle runtime: every student query flows through all 5 stages (Draft → Approve → Execute & Monitor → Audit → Learn) in milliseconds |
| **Quintuple 8-Layer Architecture™** | — | [[8-Layer-Architecture]] | v1.0 | **locked** | Platform architecture instantiates Layers 2, 3, 4, 5, 6, 8; Layer 7 (Coordination) deferred to Phase 2 |
| **LCM Architecture** | — | [[LCM-Architecture]] | v1.0 | **locked** | Tutor Brain (Claude via Bedrock), Eyes (pgvector retrieval), Hands (response generation + citation) map to the 3 LCM layers |
| **Quintuple AI Governance Framework** | 2.4.1 | [G0_Quintuple-AI-Governance-Framework-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G0_Quintuple-AI-Governance-Framework-Canon.md) | v0.1 | draft — stabilisation tracked | AGF Rules 1 (hard stop) and 5 (citation) govern the Tutor's abstention and grounding contracts |
| **Quintuple Persona Mesh Architecture™** | 2.4.5 | [G1_Quintuple-Persona-Mesh-Architecture-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G1_Quintuple-Persona-Mesh-Architecture-Canon.md) | v0.1 | draft — stabilisation tracked | Tutor is a Layer A product persona; TAP constraint applies (Tutor operates within TAP — no direct external API calls) |
| **Quintuple Protocol Stack™** | 2.4.4 | [G3_Quintuple-Protocol-Stack-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G3_Quintuple-Protocol-Stack-Canon.md) | v0.1 | draft — stabilisation tracked | AGORA approval thresholds referenced in Tutor per-turn Approve stage (Stage 2); TAP runtime safety wrappers |
| **8 Pillars of Data Governance™** | 3.1.1 | [V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md) | v1.0 | draft (tier1-chapter convention) — stabilisation tracked | Tutor instantiates all 8 Pillars operationally; P2 (lineage), P3 (quality), P4 (security), P5 (access), P8 (compliance & audit) active per-turn; P1 + P6 at corpus-build; P7 at lifecycle scale |

**Canon stabilisation note:** G2 is the first Priority-1 canon chapter to reach locked status (2026-06-02). G1, G3, G0, and V3.1.1 remain in draft; the Tutor architecture is grounded on their content as-authored. Lock gates for those chapters are tracked in the Programme Charter. The Tutor build does not wait on canon locks — the architecture is defined; content is stable for implementation purposes.

**RAG corpus boundary:** The Tutor grounds ONLY on the curriculum canon (`agent_scope: tutor` documents in the C3 corpus). It does NOT ground on operational vault documents (HR, Finance, Legal, PMO, personas, or this platform-governance set). This boundary is enforced architecturally at index-build — see [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] for the full ingest contract.

---

## Curriculum and Portfolio Links

Per vault convention, the Master-KB maintains outbound wikilinks to adjacent domains. It does not copy content from those domains — single source of truth is preserved.

- **Curriculum canon (course content, frameworks, assessment bank):** `03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/` — the Academy vault; governed separately from this platform tech KB
- **Functional PMO governance:** [[Operations-and-PMO-Blueprint-v1.0]] — the methodology authority for the Programme Charter
- **Vertical operations (programme execution):** `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/` — Programme Charter, RAID log, sprint packs live here

---

## Live Production Reconciliation — AP-S12 (2026-08-20)

The Academy Platform has transitioned from architecture/build programme into commercial operation. The canonical architecture folder remains the technical source of truth; current operational reality is recorded in [[MindFleet-Academy-Session-AP-S12-2026-08-20]], [[Production-Release-and-Observability-Baseline-v1.0]], and [[INC-001-admin-students-500]].

The active frontend/API deployment profile is Fly.io, serving `https://learn.quintt.co.in`; the earlier Cloudflare Workers assumption remains historical design context until a formal specification amendment is ratified. Production Auth includes Google OAuth, Forgot Password/Reset Password, and Zoho ZeptoMail through Supabase Custom SMTP. The lesson player is metadata-driven and renders curriculum-defined Hook, Block, Activity, and Session Closer sequences. Phase 2 request correlation and Phase 3 frontend transport resilience are deployed under exact-SHA release governance.

The learner path has been validated through Dashboard → Module → Lesson, including S03 completion. The administrator student-provisioning route is resolved: [[INC-001-admin-students-500]] is closed at v1.3 — the earlier migration-0024 remediation hypothesis was rejected (0024 already applied, not the cause); the actual fix was API release v18 (commit `0de37b7`, deployed 2026-08-20). The incident never affected learner-path acceptance, and the Master KB does not silently convert this operational state into an architectural decision.

## Live Production Reconciliation — 2026-09-24

- Emergency Railway→Fly cutover completed (DNS, TLS cert, frontend, API)
- Signup email: Zeptomail SMTP auth failures (unresolved, support ticket open) → Resend adopted, verified end-to-end
- Razorpay webhook URL corrected (was pointing at a dead host for ~1 month)
- Real AI Tutor deployed: litellm gateway live (glm-5, gpt-oss-20b via Bedrock Mantle — REGION FLAG per Write 3), self-hosted Ollama embeddings (Nomic API globally unreachable), JWT hardening completed (G1's spec'd design — RESOLVED 2026-06-03 — now operationally confirmed, HS256 fallback closed), tutor UI fixes (FAB click, mentor CTA, markdown rendering, bubble contrast)
- Open follow-ups: secrets rotation overdue, litellm virtual-key + durable storage pending, embeddings single-volume risk, bom/sin residency gap (see Write 3)

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.2 | 2026-09-24 | Corrected AP-S12 INC-001 text (incident resolved; migration-0024 hypothesis rejected; fix = API v18 / commit `0de37b7` / 2026-08-20). Added §Live Production Reconciliation — 2026-09-24 dated entry: Railway→Fly emergency cutover; Resend adopted for signup email (Zeptomail auth failures open ticket); Razorpay webhook URL corrected; real AI Tutor deployed (litellm live, Ollama embeddings, JWT hardening — G1 operationally confirmed, HS256 fallback closed, tutor UI fixes); open follow-ups (secrets rotation, litellm virtual-key/storage, embedding single-volume risk, bom/sin residency gap). | Founder-approved work record |
| v1.0.1 | 2026-06-02 | Promoted to living. Claude gate-review pass — index accurate (7 docs), forward-refs + provenance honest. FIX-1: §6 P8 label corrected (ethics → compliance & audit). VERIFY-1: 8-Layer Architecture and LCM Architecture both confirmed locked v1.0 — §6 status labels correct, no change required. Closes Workstream A. parent_document left open (no vertical portfolio index — body FLAG documents the decision). Frontmatter: status draft → living; version v1.0 → v1.0.1; tags updated. | Founder via Cowork (build-governance engine) |
| v1.0 | 2026-06-02 | Initial draft. Front door / map-of-content for the Academy Platform Tech KB. §Intent (scope + what's not here); §Document Index (7 platform docs inventoried with confirmed statuses); §Reading Order (5-step engineer onboarding path); §Forward-Ref (7 pending specs from System-Architecture §Forward References); §Build Programme (Charter + Blueprint + Excel tracker links + PMO link); §Curriculum Canon (7 frameworks, honest status per 2026-06-02 canon-status audit); §Curriculum and Portfolio Links (3 outbound wikilinks per project instruction §4). Closes Workstream A outstanding item (Programme Charter §2 Workstream A). Founder gate-review required before promotion to living. | Founder via Cowork (build-governance engine) |
