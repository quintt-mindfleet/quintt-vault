---
title: AI-ML-Infrastructure-Architecture v1.0
type: function-architecture
status: draft
canon_version: v1.0
last_updated: 2026-05-28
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
  - "P1 — gates persona-pod construction; upstream of Observability-and-Audit-Infrastructure (P1-020)"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/AI-ML-Infrastructure-Architecture-v1.0.md
tags: [function-architecture, ai-ml-infrastructure, p1-018, local-llm, qdrant, two-corpus-pipeline, persona-pod-pipeline, fine-tuning, ctopod, v1.0]
---

# AI-ML-Infrastructure-Architecture v1.0

> The buildable AI/ML infrastructure specification for MindFleet for Quintuple (Layer B). Implements the canonical model-selection, vector-memory, governance, and corpus-membership decisions into a deployable architecture: per-persona local LLM deployment, inference runtime selection, Qdrant deployment, the two-corpus pipeline (fine-tuning + retrieval), persona-pod construction, and model fine-tuning. Function-level child of [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3. Gates persona-pod construction and is upstream of [[Observability-and-Audit-Infrastructure-v1.0]] (P1-020).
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

It is the technical spine of MFQ. Per [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3, MindFleet for Quintuple does not exist without this infrastructure. It gates persona-pod construction — no pod is built without the pipeline specified here — and is upstream of [[Observability-and-Audit-Infrastructure-v1.0]] (P1-020), which implements the application-layer detail of the audit basis this document establishes.

### 1.2 Implements vs Decides

This document holds a strict boundary per the canonical/function split in [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3.

**Implements** (restates canonical decisions as binding build inputs): per-persona model assignment ([[Multi-Model-Hybrid-LCM-v1.0]] §5); embedding model ([[Vector-Memory-Architecture-ADR-v1.0]] §5.6); vector database ([[Vector-Memory-Architecture-ADR-v1.0]], Qdrant); corpus membership ([[Vault-Architecture-ADR-v1.0]] §8.1); governance rules ([[AI-Governance-Framework-v1.0]] + [[MindFleet-Architecture-Rules-v1.0]]).

**Decides** (P1-018's own binding choices, explicitly deferred to it by upstream): inference runtime selection per model per hardware (deferred from [[Engineering-and-Technology-Blueprint-v1.0]] §2.3, §3A.3, §5.3); the two-corpus extraction pipeline architecture (first build document with authority per [[Vault-Architecture-ADR-v1.0]] §8.1); hardware allocation specifics; the persona-pod construction pipeline's technical sequence.

This document does NOT decide which model serves which persona, the embedding model, or the governance rules. Where it appears to choose any of those, it is restating an upstream canonical decision as a binding build input.

### 1.3 Upstream Canon Map

| Upstream | What this document inherits |
|---|---|
| [[Multi-Model-Hybrid-LCM-v1.0]] | 13-persona model roster (§5), open-source model roster by size class (§4), fine-tuning strategy (§7) |
| [[Vector-Memory-Architecture-ADR-v1.0]] | Qdrant decision, embedding model (nomic-embed-text v1.5, §5.6), collection schema (§5.2–§5.4), deployment sequence (§8.1) |
| [[Vault-Architecture-ADR-v1.0]] | Two-corpus membership rules (§8.1), retrieval tier ordering (§8.2) |
| [[AI-Governance-Framework-v1.0]] | Governance rules binding the AI/ML stack (confidence declaration, audit, Founder deployment gate, DPDPA) |
| [[MindFleet-Architecture-Rules-v1.0]] | Engineering/operational hard rules (audit log, agent operation) |
| [[Engineering-and-Technology-Blueprint-v1.0]] | Sub-domain scope (§3A.3), runtime candidate set + deferral to this document (§2.3, §3A.3, §5.3), build-to-blueprint discipline (§5.2), hardware readiness (§5.3), target hardware (§2.3) |
| [[Platform-Architecture-ADR-v1.0]] | 8-Layer canonicality, shared-core principle, Phase-5/6 discipline |

### 1.4 Layer B Scope

This document scopes the AI/ML infrastructure for Quintuple's internal MFQ operation (Layer B). Layer A (the external MindFleet platform) is out of scope per [[Engineering-and-Technology-Blueprint-v1.0]] §1.3.

---

## §2 — BINDING DECISIONS

### 2.1 Embedding Model — nomic-embed-text v1.5

Per [[Vector-Memory-Architecture-ADR-v1.0]] §5.6: **nomic-embed-text v1.5** — 768 dimensions, Cosine distance, 8192-token context, local inference on Mac Mini Pro. Selected over ada-002 on domain-specific retrieval performance; multilingual (Tamil) handled acceptably at v1.0 vault scale, with a documented amendment trigger in VMA should multilingual retrieval quality degrade at scale.

This is the binding embedding for all MFQ Qdrant collections. Schema consistency requires embedding consistency — no persona substitutes a different embedding model at v1.0.

*Note: [[Multi-Model-Hybrid-LCM-v1.0]] §5 currently names BGE-M3 in its cross-cutting embedding row. That was an unreasoned authoring assertion (no rationale, no dimension spec, no reference to VMA §5.6) and is superseded by this binding decision. A Multi-Model-Hybrid v1.0.1 hygiene patch aligns it post-lock.*

### 2.2 Inference Runtime Matrix

[[Engineering-and-Technology-Blueprint-v1.0]] §2.3, §3A.3, and §5.3 defer inference runtime selection to this document. The blueprint's candidate set is vLLM / Ollama / llama.cpp / MLX / LiteLLM; of these, LiteLLM is a routing/gateway layer (addressed in §5, Part 2), not a per-model inference runtime. The four inference runtimes below are selected **per-model per-hardware, not universally**:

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
- **Tier 3 (7–8B, interactive):** supportpod, designpod — M4/M5 MBP, MLX/Ollama. coopod-Thaarai deploys to customer-tenant context (external), not internal hardware, per [[Vault-Master-Architecture-v1.1]] §12.3.

Fallback models and the full allocation matrix: Appendix A (Part 2).

### 3.2 Inference Runtime Selection Per Model Per Hardware

The §2.2 matrix applied per persona. The selection logic is deterministic: (1) model size class determines candidate runtimes; (2) the hardware tier the pod is allocated to narrows to one; (3) Apple Silicon → MLX (or Ollama for dev); enterprise GPU → vLLM; quantised/constrained → llama.cpp. No persona's runtime is chosen by preference — it is derived from its model × hardware. The binding per-persona assignments are tabulated in Appendix A (Part 2).

### 3.3 Qdrant Deployment & Collection Schema

Qdrant is deployed per [[Vector-Memory-Architecture-ADR-v1.0]] §8.1 (the 10-step deployment sequence) with collection schema per VMA §5.2–§5.4. Embeddings are nomic-embed-text v1.5 (768-dim, Cosine) per §2.1. This document does not restate the VMA sequence; it binds P1-018's implementation role: execute the VMA §8.1 sequence on the target hardware (Mac Mini Pro as the Qdrant host per VMA), provision per-persona memory collections, and wire retrieval to the corpus pipeline in §3.4.

### 3.4 The Two-Corpus Pipeline

Per [[Vault-Architecture-ADR-v1.0]] §8.1, two distinct corpora are derived from the vault. This is the first build document with authority to specify both extraction pipelines (prior canon specified only the Qdrant retrieval side).

**§3.4.1 — Fine-Tuning Corpus (→ model weights; the durable C).**
Membership: `status ∈ {locked, living}` AND `type ∈` doctrine classes (canonical/architecture, function & persona doctrine, operational doctrine, standing research) AND `classification ≠ Closed IP`. **Excludes:** decision-logs, meeting-notes, project-tracking, vault-index, vault-patch. This corpus is extracted, formatted, and fed to the LoRA/QLoRA pipeline (§3.6). Per-persona subsets are filtered by `persona_routing`.

**§3.4.2 — Qdrant LTM Retrieval Corpus.**
Membership: `status ∈ {locked, living}` (plus `draft` where the consuming persona's charter explicitly permits) AND `classification ≠ Closed IP` AND `type ∉ {generated manifests, patches}`. **Includes:** decision-logs and briefings — high-value retrieval context that is unsuitable for fine-tuning weights but essential for runtime grounding. Embedded via nomic-embed-text v1.5 into Qdrant per §3.3.

**§3.4.3 — Retrieval Tier Ordering.**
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

*Part 1 ends here (§1–§3). §4 Governance Implementation, §5 Operational Framework, §6 Child Document Gates, §7 Version Control, and Appendices A–C are authored in Part 2 (Stage H.2).*
