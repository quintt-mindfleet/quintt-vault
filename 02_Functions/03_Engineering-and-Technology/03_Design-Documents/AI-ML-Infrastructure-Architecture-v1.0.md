---
title: AI-ML-Infrastructure-Architecture v1.0
type: function-architecture
status: locked
canon_version: v1.0.1
last_updated: 2026-08-09
locked: 2026-05-28
owner: Manoprathaban S (Engineering Architect)
authors:
  - Manoprathaban S (Engineering Architect)
  - ctopod
  - Chief Architect (Chat) — drafting
classification: Hybrid IP
access: full-read-all-team
priority: P1
parent_document:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
related:
  - "[[Multi-Model-Hybrid-LCM-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[Observability-and-Audit-Infrastructure-v1.0]]"
persona_routing:
  - ctopod
gates:
  - "P1 — gates persona-pod construction; upstream of Observability-and-Audit-Infrastructure (P1-021)"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/03_Design-Documents/AI-ML-Infrastructure-Architecture-v1.0.md
tags: [function-architecture, ai-ml-infrastructure, p1-018, local-llm, qdrant, two-corpus-pipeline, persona-pod-pipeline, fine-tuning, ctopod, v1.0]
---

# AI-ML-Infrastructure-Architecture v1.0

> The buildable AI/ML infrastructure specification for MindFleet for Quintuple (Layer B). Implements the canonical model-selection, vector-memory, governance, and corpus-membership decisions into a deployable architecture: per-persona local LLM deployment, inference runtime selection, Qdrant deployment, the two-corpus pipeline (fine-tuning + retrieval), persona-pod construction, and model fine-tuning. Function-level child of [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3. Gates persona-pod construction and is upstream of [[Observability-and-Audit-Infrastructure-v1.0]] (P1-021).
>
> v1.0 DRAFT · Part 1 of 2 (§1–§3) · 2026-05-28 · §4–§7 + appendices authored in Part 2.

---

## TABLE OF CONTENTS

1. [Foundational Premise](#1--foundational-premise)
2. [Binding Decisions](#2--binding-decisions)
3. [Architecture](#3--architecture)
4. [Governance Implementation](#4--governance-implementation) *(Part 2)*
5. [Operational Framework](#5--operational-framework) *(Part 2)*
6. [Child Document Gates](#6--child-document-gates) *(Part 2)*
7. [Version Control & Amendment Protocol](#7--version-control--amendment-protocol) *(Part 2)*

---

## §1 — FOUNDATIONAL PREMISE

### 1.1 What This Document Is

This is the buildable AI/ML infrastructure specification for MindFleet for Quintuple. Where the canonical layer **decides**, this document **implements**. [[Multi-Model-Hybrid-LCM-v1.0]] decides which model serves which persona; [[Vector-Memory-Architecture-ADR-v1.0]] decides the vector database (Qdrant) and embedding model (nomic-embed-text v1.5); [[AI-Governance-Framework-v1.0]] and [[MindFleet-Architecture-Rules-v1.0]] decide the governance rules; [[Vault-Architecture-ADR-v1.0]] decides corpus membership. This document translates those decisions into an architecture an engineer can deploy.

It is the technical spine of MFQ. Per [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3, MindFleet for Quintuple does not exist without this infrastructure. It gates persona-pod construction — no pod is built without the pipeline specified here — and is upstream of [[Observability-and-Audit-Infrastructure-v1.0]] (P1-021), which implements the application-layer detail of the audit basis this document establishes.

### 1.2 Implements vs Decides

This document holds a strict boundary per the canonical/function split in [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3.

**Implements** (restates canonical decisions as binding build inputs): per-persona model assignment ([[Multi-Model-Hybrid-LCM-v1.0]] §5); embedding model ([[Vector-Memory-Architecture-ADR-v1.0]] §5.6); vector database ([[Vector-Memory-Architecture-ADR-v1.0]], Qdrant); corpus membership ([[Vault-Architecture-ADR-v1.0]] §8.1); governance rules ([[AI-Governance-Framework-v1.0]] + [[MindFleet-Architecture-Rules-v1.0]]).

**Decides** (P1-018's own binding choices, explicitly deferred to it by upstream): inference runtime selection per model per hardware (deferred from [[Engineering-and-Technology-Blueprint-v1.0]] §2.4, §3A.3, §5.3); the two-corpus extraction pipeline architecture (first build document with authority per [[Vault-Architecture-ADR-v1.0]] §8.1); hardware allocation specifics; the persona-pod construction pipeline's technical sequence.

This document does NOT decide which model serves which persona, the embedding model, or the governance rules. Where it appears to choose any of those, it is restating an upstream canonical decision as a binding build input.

### 1.3 Upstream Canon Map

| Upstream | What this document inherits |
|---|---|
| [[Multi-Model-Hybrid-LCM-v1.0]] | 13-persona model roster (§5), open-source model roster by size class (§4), fine-tuning strategy (§7) |
| [[Vector-Memory-Architecture-ADR-v1.0]] | Qdrant decision, embedding model (nomic-embed-text v1.5, §5.6), collection schema (§5.2–§5.4), deployment sequence (§8.1) |
| [[Vault-Architecture-ADR-v1.0]] | Two-corpus membership rules (§8.1), retrieval tier ordering (§8.2) |
| [[AI-Governance-Framework-v1.0]] | Governance rules binding the AI/ML stack (confidence declaration, audit, Founder deployment gate, DPDPA) |
| [[MindFleet-Architecture-Rules-v1.0]] | Engineering/operational hard rules (audit log, agent operation) |
| [[Engineering-and-Technology-Blueprint-v1.0]] | Sub-domain scope (§3A.3), runtime candidate set + deferral to this document (§2.4, §3A.3, §5.3), build-to-blueprint discipline (§5.2), hardware readiness (§5.3), target hardware (§2.3) |
| [[Platform-Architecture-ADR-v1.0]] | 8-Layer canonicality, shared-core principle, Phase-5/6 discipline |

### 1.4 Layer B Scope

This document scopes the AI/ML infrastructure for Quintuple's internal MFQ operation (Layer B). Layer A (the external MindFleet platform) is out of scope per [[Engineering-and-Technology-Blueprint-v1.0]] §1.3.

---

## §2 — BINDING DECISIONS

### 2.1 Embedding Model — nomic-embed-text v1.5

Per [[Vector-Memory-Architecture-ADR-v1.0]] §5.6: **nomic-embed-text v1.5** — 768 dimensions, Cosine distance, 8192-token context, local inference on Mac Mini Pro. Selected over ada-002 on domain-specific retrieval performance; multilingual (Tamil) handled acceptably at v1.0 vault scale, with a documented amendment trigger in VMA should multilingual retrieval quality degrade at scale.

This is the binding embedding for all retrieval corpora. Schema consistency requires embedding consistency — no persona or corpus substitutes a different embedding model at v1.0.

*Note: [[Multi-Model-Hybrid-LCM-v1.0]] §5 currently names BGE-M3 in its cross-cutting embedding row. That was an unreasoned authoring assertion (no rationale, no dimension spec, no reference to VMA §5.6) and is superseded by this binding decision. A Multi-Model-Hybrid v1.0.1 hygiene patch aligns it post-lock.*

### 2.2 Inference Runtime Matrix

[[Engineering-and-Technology-Blueprint-v1.0]] §2.4, §3A.3, and §5.3 defer inference runtime selection to this document. The blueprint's candidate set is vLLM / Ollama / llama.cpp / MLX / LiteLLM; of these, LiteLLM is a routing/gateway layer (addressed in §5, Part 2), not a per-model inference runtime. The four inference runtimes below are selected **per-model per-hardware, not universally**:

| Runtime | Primary use | Rationale |
|---|---|---|
| **vLLM** | Enterprise-server Tier 1 70B+ personas (masterpod, researchpod, cfopod, ctopod-R1, ethicspod) | Throughput, continuous batching, tensor parallelism for 70B on enterprise GPU |
| **MLX** | Apple Silicon hosting (Mac Mini Pro, M5/M4 MBP) — Tier 2/3 personas | Native Apple Silicon optimisation; unified-memory efficiency |
| **Ollama** | Development, rapid iteration, interactive fallback | Fast model swapping, simple ops, dev-loop velocity |
| **llama.cpp** | Constrained/edge or GGUF-quantised fallback | Quantisation flexibility, minimal footprint |

The full per-persona runtime × hardware allocation is specified in Appendix A (Part 2). Selection rule: **runtime follows model size × hardware tier, never preference.**

### 2.3 Confidence-Level Output Schema

Per [[AI-Governance-Framework-v1.0]] Rule 6 (Confidence Level Declaration): every persona output containing a non-trivial forward-looking claim MUST declare confidence as **High / Medium / Low** — three levels, matching AGF exactly (no finer gradation, to prevent a P1-018-vs-AGF mismatch).

This document specifies it as a structured output field: `confidence: { level: "High" | "Medium" | "Low", basis: <string> }` attached to forward-looking outputs. The enforcement point (where in the pod pipeline this is applied and logged) is detailed in §4.2 (Part 2).

---

## §3 — ARCHITECTURE

### 3.1 Local LLM Deployment Per Persona Pod

Implements the [[Multi-Model-Hybrid-LCM-v1.0]] §5 thirteen-persona roster onto target hardware. Each pod runs its assigned primary model (with designated fallback) on its allocated hardware tier:

- **Tier 1 (70B+, strategic):** masterpod, researchpod, cfopod, ethicspod, ctopod — enterprise server, vLLM. ctopod additionally hosts Qwen 2.5 Coder 32B on Mac Mini Pro for code-specific tasks.
- **Tier 2 (13–32B, operational):** chropod, salespod, cmopod, pmopod, legalpod — Mac Mini Pro, MLX.
- **Tier 3 (7–8B, interactive):** supportpod, designpod — M4/M5 MBP, MLX/Ollama. coopod-Thaarai deploys to customer-tenant context (external), not internal hardware, per [[Vault-Master-Architecture-v1.2]] §12.3.

Fallback models and the full allocation matrix: Appendix A (Part 2).

### 3.2 Inference Runtime Selection Per Model Per Hardware

The §2.2 matrix applied per persona. The selection logic is deterministic: (1) model size class determines candidate runtimes; (2) the hardware tier the pod is allocated to narrows to one; (3) Apple Silicon → MLX (or Ollama for dev); enterprise GPU → vLLM; quantised/constrained → llama.cpp. No persona's runtime is chosen by preference — it is derived from its model × hardware. The binding per-persona assignments are tabulated in Appendix A (Part 2).

### 3.3 Qdrant Deployment & Collection Schema

Qdrant is deployed per [[Vector-Memory-Architecture-ADR-v1.0]] §8.1 (the 10-step deployment sequence) with collection schema per VMA §5.2–§5.4. Embeddings are nomic-embed-text v1.5 (768-dim, Cosine) per §2.1. This document does not restate the VMA sequence; it binds P1-018's implementation role: execute the VMA §8.1 sequence on the target hardware (Mac Mini Pro as the Qdrant host per VMA), provision per-persona memory collections, and wire retrieval to the corpus pipeline in §3.4.

### 3.4 The Two-Corpus Pipeline

Per [[Vault-Architecture-ADR-v1.0]] §8.1, two distinct corpora are derived from the vault. This is the first build document with authority to specify both extraction pipelines (prior canon specified only the Qdrant retrieval side). A third, orthogonal corpus — the Academy Tutor RAG corpus — is enumerated in §3.4.3 per [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]; it serves the Layer A B2C Tutor, separate from both MFQ corpora.

**§3.4.1 — Fine-Tuning Corpus (→ model weights; the durable C).**
Membership: `status ∈ {locked, living}` AND `type ∈` doctrine classes (canonical/architecture, function & persona doctrine, operational doctrine, standing research) AND `classification ≠ Closed IP`. **Excludes:** decision-logs, meeting-notes, project-tracking, vault-index, vault-patch. This corpus is extracted, formatted, and fed to the LoRA/QLoRA pipeline (§3.6). Per-persona subsets are filtered by `persona_routing`.

**§3.4.2 — Qdrant LTM Retrieval Corpus.**
Membership: `status ∈ {locked, living}` (plus `draft` where the consuming persona's charter explicitly permits) AND `classification ≠ Closed IP` AND `type ∉ {generated manifests, patches}`. **Includes:** decision-logs and briefings — high-value retrieval context that is unsuitable for fine-tuning weights but essential for runtime grounding. Embedded via nomic-embed-text v1.5 into Qdrant per §3.3.

**§3.4.3 — Academy Tutor RAG Corpus (pgvector).**
The Academy Tutor serves a third corpus: the student-facing Layer A RAG corpus, per [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] ("third corpus" framing). It is orthogonal to both MFQ Qdrant corpora in consumer (the Tutor, not a persona pod), content (curriculum-only, gated on `agent_scope: tutor`, not operational data), store (pgvector in Supabase Postgres, not Qdrant), and access pattern (read-heavy at inference time, not continuous LTM writes). Membership follows the [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] allowlist (fail-closed). Embedded via nomic-embed-text v1.5 (768-dim, Cosine) into pgvector per §2.1; HNSW index per [[Academy-Platform-ADR-P002-Vector-Store-v1.0]].

**§3.4.4 — Retrieval Tier Ordering.**
Per [[Vault-Architecture-ADR-v1.0]] §8.2 (which supersedes VMA's earlier `locked > draft`): **(locked, living) > draft > excluded (superseded, archived).** Locked and living share the top tier; recency differentiates between them. The retrieval function ranks by tier first, recency second.

### 3.5 Persona-Pod Construction Pipeline

Per [[Engineering-and-Technology-Blueprint-v1.0]] §5.2 build-to-blueprint discipline, the sequence is: locked Function Blueprint → locked Persona Charter → Agent-Architecture Specification → build → verify against charter → deploy + observability + decision-log. This document adds the [[AI-Governance-Framework-v1.0]] §7.1 constraints as hard gates:

- **No pod is built without a locked charter** (AGF §7.1; mirrors Engineering §5.2).
- **First-time persona-pod production deployment requires explicit Founder approval and is permanently Tier 3** (AGF §7.1). The deployment runbook (§5.2, Part 2) implements this as a mandatory Founder gate.

### 3.6 Model Fine-Tuning Infrastructure

Per [[Multi-Model-Hybrid-LCM-v1.0]] §7: **LoRA / QLoRA at v1.0** (full fine-tunes deferred to v2.0). Six personas are fine-tuned at v1.0 in leverage order — masterpod, ctopod, cfopod, chropod, researchpod, pmopod — with the remaining seven on base + heavy RAG. The training corpus is the fine-tuning corpus (§3.4.1), per-persona-filtered by `persona_routing`. Fine-tuned adapters are first-class artefacts, version-controlled adjacent to ADRs per [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3. The training-pipeline detail and evaluation discipline are specified in §5 (Part 2).

### 3.7 Inference Hardware Utilisation Strategy

Per [[Multi-Model-Hybrid-LCM-v1.0]] §5 hardware allocation and [[Engineering-and-Technology-Blueprint-v1.0]] §2.3 target hardware:

- **Enterprise servers (256GB+ class):** Tier 1 70B+ personas via vLLM; the fine-tuning workload; multi-tenant Qdrant if scaled beyond Mac Mini Pro.
- **Mac Mini Pro (always-on):** Tier 2 personas via MLX; primary Qdrant host (per VMA); ctopod's Qwen Coder 32B.
- **M5 MBP (Founder) / M4 MBP (Mano + hires):** Tier 3 interactive personas; dev/iteration via Ollama.

Latency budgets, failover, and scaling detail: §5.5 (Part 2).

---

## §4 — GOVERNANCE IMPLEMENTATION

P1-018 implements two rule sets operating at different layers: [[AI-Governance-Framework-v1.0]] (legal/governance) and [[MindFleet-Architecture-Rules-v1.0]] (engineering/operational). This section maps the rules that have an enforcement point in the AI/ML infrastructure. Rules governing other layers (IP, platform engineering, commercial) are enforced elsewhere and are out of P1-018's scope.

### 4.1 Rule → Enforcement-Point Map

| Governance rule | Source | Enforcement point in P1-018 |
|---|---|---|
| Immutable audit log — *"Every agent action modifying state requires an immutable audit log entry before execution begins"* | MAR Rule 1 / AGF Rule 1 | §4.3 — infra-level capture hooks at inference, retrieval, deployment, fine-tune, and maintenance events; append-only store. Application-layer schema/retention/query implemented by [[Observability-and-Audit-Infrastructure-v1.0]] (P1-021). |
| Confidence Level Declaration | AGF Rule 6 | §4.2 — `confidence:{level,basis}` output-schema field on forward-looking persona claims; logged per §4.3. |
| No build without locked charter; first production deployment of any persona pod is permanently Tier 3 (Founder-only) | AGF §7.1 | §3.5 + §4.5 — pipeline gated on locked charter; deployment runbook (§5.2) enforces a mandatory Founder approval gate. |
| DPDPA erasure — confirmed erasure executed in the data layer within 30 days | AGF (DPDPA provision) | §4.4 — Qdrant chunk deletion ≤30 days, co-scheduled with STM retention purge in the nightly maintenance job (§5.3). |
| v1.0 manual Founder review → v2.0 automated monitoring requires ctopod observability signals | AGF §8.2 | §4.3 + §5 — the observability basis P1-018 establishes is the precondition for the v1→v2 transition. |
| Closed IP excluded from Qdrant; architectural exclusion at indexing layer, not filterable at runtime retrieval | AGF Rule 7 | §3.4 — both corpus membership rules specify `classification ≠ Closed IP`; the filter applies before documents reach the embedding model. Non-overridable by runtime retrieval query. |
| Memory strictly scoped by tier — per-persona STM isolation; LTM retrieval filtered by persona_routing | MAR Rule 3 | §3.3 — Qdrant deployment implements per-persona STM collections (`stm_{persona_id}`, isolated namespaces) and LTM scoped via `persona_routing` payload filter per [[Vector-Memory-Architecture-ADR-v1.0]] §5.2–§5.4. |
| HITL default wiring — every persona pod has `HITL = required` per action class at construction; `HITL = never` requires explicit charter authorisation | MAR Rule 2 / AGF Rule 2 | §3.5 + §5.2 — agent-architecture specification (step 3 of pod construction) declares HITL flag per action class; the build default is `HITL = required`; `HITL = never` must be enumerated in the charter and the spec. The §4.5 Founder gate covers the AGF §7.1 absolute Tier 3 constraint; this row covers the general Tier 2 HITL infrastructure wiring. |
| State always recoverable to last Founder-approved checkpoint; pre-execution checkpoint required before irreversible actions | MAR Rule 7 | §5.2 — agent-architecture specification (step 3) classifies actions as reversible or irreversible; deployment validation (step 5) tests the checkpoint mechanism; checkpoint storage is append-only, outside the operational state it protects. |

*Completeness of this map is cross-checked against the full AGF Rules 1–7 + MAR Part A Rules 1–7 at PAVD §2.6. Path B additions (AGF Rule 7, MAR Rule 3, MAR Rule 2/AGF Rule 2 HITL wiring, MAR Rule 7 Checkpoint) added at Stage H.2 based on §2.6 HALT findings.*

### 4.2 Confidence-Level Declaration (AGF Rule 6)

Every persona output containing a non-trivial forward-looking claim carries the structured field `confidence: { level: "High" | "Medium" | "Low", basis: <string> }`. Three levels only, matching AGF Rule 6 exactly. The field is populated at output generation, surfaced to the consumer, and written to the audit log (§4.3). Absence of the field on a forward-looking claim is a build defect caught at pod verification (§5.2 step 5).

### 4.3 Audit Logging Basis (MAR Rule 1 / AGF Rule 1)

MAR Rule 1 is absolute: every state-modifying agent action requires an immutable audit entry *before* execution. P1-018 establishes the infrastructure basis — append-only capture hooks at the inference call, retrieval query, deployment action, fine-tune run, and maintenance job; a tamper-evident store; and ethicspod-readable structure (per Eng §3A.5 Interface 3). P1-018 does **not** specify the log schema, retention windows, or query interface — those are [[Observability-and-Audit-Infrastructure-v1.0]] (P1-021), which depends on this document. v1.0 audit review is manual (Founder); v2.0 automated monitoring (per AGF §8.2) consumes the ctopod observability signals this basis emits.

### 4.4 DPDPA-Compliant Deletion

On a confirmed erasure instruction, the affected Qdrant chunks are flagged. The nightly maintenance job (§5.3) deletes flagged chunks within the DPDPA 30-day ceiling, co-scheduled with the STM retention purge in a single run. Both deletions are audit-logged (§4.3). The fine-tuning corpus (§3.4.1) is handled separately — erasure of source documents triggers re-extraction at the next fine-tune cycle, not in-weight deletion (a v1.0 constraint; documented amendment trigger if regulatory interpretation tightens).

### 4.5 Founder Deployment Gate (AGF §7.1)

The first production deployment of any persona pod requires explicit Founder approval and is permanently Tier 3. No pod is built before its charter is locked (§3.5, mirroring Eng §5.2). The deployment runbook (§5.2) implements the gate as a hard stop: the pipeline cannot advance from verify to production without a logged Founder approval event (§4.3).

---

## §5 — OPERATIONAL FRAMEWORK

### 5.1 Hardware Readiness Checklist

Per Eng §5.3, executed (not improvised) on target-hardware arrival (30–45 days from Engineering lock). Six items:

1. OS configuration — system policies, security baseline, developer environment.
2. Inference runtime installation per model (vLLM / Ollama / llama.cpp / MLX — selection per §2.2/§3.2).
3. Qdrant deployment per [[Vector-Memory-Architecture-ADR-v1.0]] §8.1.
4. Network configuration — internal endpoints, observability ingress, secrets vault.
5. Security baseline per [[Technical-Standards-and-Practices-v1.0.1]] — endpoint security, full-disk encryption, MDM if applicable.
6. Vault corpus snapshot pre-loaded for fine-tuning pipeline ingestion (§3.4.1).

This checklist is operationalised as a P1 child of this document — [[Hardware-Acquisition-Runbook-v1.0]] (§6).

### 5.2 Deployment Runbook

The build-to-blueprint sequence (Eng §5.2): locked Function Blueprint → locked Persona Charter → Agent-Architecture Specification → build → **verify against charter** → deploy + observability commit + decision-log. The §4.5 Founder gate is a hard stop between verify and production for any pod's first deployment. Rollback procedure per [[Build-Discipline-Framework-v1.0]]. The full executable runbook is the P2 child [[Persona-Pod-Build-Runbook-v1.0]] (§6).

### 5.3 Nightly Maintenance Job

A single scheduled job, co-scheduling two retention operations: (a) STM retention purge per [[Vector-Memory-Architecture-ADR-v1.0]] retention rules; (b) DPDPA erasure purge of flagged chunks within the 30-day ceiling (§4.4). Both audit-logged. Co-scheduling prevents two independent deletion paths over the same store.

### 5.4 Model Version Control

Fine-tuned LoRA/QLoRA adapters (§3.6) are first-class artefacts, version-controlled in `01_Canonical/Architecture/` adjacent to ADRs per Eng §3A.3. Each adapter records: base model + version, adapter version, training corpus snapshot ID (§3.4.1), evaluation result, and the persona it serves. Base models are pinned by version; an upstream base-model change is an amendment trigger (§7).

### 5.5 Failover & Scaling

Each pod has a designated fallback model (per [[Multi-Model-Hybrid-LCM-v1.0]] §5) invoked on primary unavailability. Latency budgets are set per hardware tier (enterprise / Mac Mini Pro / MBP). When Mac Mini Pro inference or Qdrant load saturates, the scaling path is migration of that workload to enterprise servers — not model downgrade. Tier classification (reasoning load) is never traded for latency without a logged Tier-1 technical-debt decision (Eng §5.5).

---

## §6 — CHILD DOCUMENT GATES

| Child | Priority | Owner | Purpose |
|---|---|---|---|
| [[Hardware-Acquisition-Runbook-v1.0]] | P1 | Mano + ctopod | The §5.1 six-item checklist as an executable runbook; vendor/spec/sequence; executed on hardware arrival. |
| [[Persona-Pod-Build-Runbook-v1.0]] | P2 | Mano + ctopod | The §3.5/§5.2 construction pipeline as an executable runbook, including the §4.5 Founder gate. |

Sibling dependency: [[Observability-and-Audit-Infrastructure-v1.0]] (P1-021) implements the application layer of the audit basis in §4.3 and **depends on this document**. Register rows for the two children above are a follow-up register action (orphan-add), not created by this document.

---

## §7 — VERSION CONTROL & AMENDMENT PROTOCOL

**Amendment triggers:** a change to any upstream canon (Multi-Model-Hybrid, VMA, AGF, MAR, Vault-Architecture-ADR); a hardware-reality shift; a new governance rule with a P1-018 enforcement point; a base-model version change (§5.4).

**Authority:** Mano + ctopod author; Founder ratifies lock.

**Increment:** PATCH (vX.Y.Z) keeps the filename and updates `canon_version` only (preserves wikilinks); MAJOR/MINOR may rename and archive the prior version.

**Archive:** superseded versions move to `09_Archive/`, never deleted (Series A audit-readiness).

**Review trigger:** re-reviewed before each persona-pod build that consumes this infrastructure.

---

## §8 — APPENDICES

### Appendix A — Per-Persona Runtime × Hardware Matrix

Model assignments are canonical in [[Multi-Model-Hybrid-LCM-v1.0]] §5 and are **not duplicated here** (single-source, divergence-safe). This appendix binds the runtime and hardware layer P1-018 owns, on top of that roster.

| Persona | Reasoning tier | Model | Runtime | Hardware |
|---|---|---|---|---|
| masterpod | Tier 1 (70B+) | per §5 | vLLM | enterprise server |
| researchpod | Tier 1 (70B+) | per §5 | vLLM | enterprise server |
| cfopod | Tier 1 (70B+) | per §5 | vLLM | enterprise server |
| ethicspod | Tier 1 (70B+) | per §5 | vLLM | enterprise server |
| ctopod | Tier 1 (70B+) + code 32B | per §5 | vLLM (70B) / MLX (Coder 32B) | enterprise server + Mac Mini Pro |
| chropod | Tier 2 (13–32B) | per §5 | MLX | Mac Mini Pro |
| salespod | Tier 2 (13–32B) | per §5 | MLX | Mac Mini Pro |
| cmopod | Tier 2 (13–32B) | per §5 | MLX | Mac Mini Pro |
| pmopod | Tier 2 (13–32B) | per §5 | MLX | Mac Mini Pro |
| legalpod | Tier 2 (13–32B) | per §5 | MLX | Mac Mini Pro |
| supportpod | Tier 3 (7–8B) | per §5 | MLX / Ollama | M4/M5 MBP |
| designpod | Tier 3 (7–8B) | per §5 | MLX / Ollama | M4/M5 MBP |
| coopod-Thaarai | Tier 3 (7–8B) | per §5 | per tenant | external tenant context |

### Appendix B — Rule → Enforcement-Point Map (consolidated)

Per §4.1. Cross-checked for completeness against AGF Rules 1–7 + MAR Part A Rules 1–7 at PAVD §2.6.

### Appendix C — Vocabulary Glossary

- **Fine-tuning corpus** — vault subset extracted to LoRA/QLoRA weights (§3.4.1).
- **Qdrant LTM retrieval corpus** — vault subset embedded for runtime retrieval (§3.4.2).
- **Reasoning tier** — model size class (70B+ / 13–32B / 7–8B) assigned by reasoning load.
- **Runtime** — the inference engine hosting a model (vLLM / MLX / Ollama / llama.cpp).
- **LiteLLM** — routing/gateway layer above runtimes (§5), not a per-model runtime.
- **Founder gate** — mandatory Founder approval at first production deployment of any pod (§4.5, AGF §7.1).

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-08-09 | PATCH per Academy-Platform canon-defect closure (AP-010/AP-011): §2.1 embedding binding broadened from "all MFQ Qdrant collections" to "all retrieval corpora" (corpus-agnostic — closes the ADR-P001 NOTE-A follow-up); §3.4 names the Academy Tutor RAG corpus (pgvector) as the third named corpus per [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] "third corpus" framing; §3.4.3 → §3.4.4 renumber. Filename preserved per §7 PATCH rule. | Anand Ganesan (Founder & MD) + ctopod |

---

*P1-018 complete (§1–§7 + Appendices A–C). Status `locked` — Founder-ratified 2026-05-28 (Mano review on onboarding).*
