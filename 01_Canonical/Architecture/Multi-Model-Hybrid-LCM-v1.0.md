---
title: Multi-Model-Hybrid-LCM v1.0 — Per-Persona Open-Source Model Architecture
type: canonical-architecture
status: locked
canon_version: v1.0.1
last_updated: 2026-05-28
owner: Anand Ganesan (Founder & MD)
authors:
  - Anand Ganesan (Founder & MD)
  - Chief Architect (Chat) — co-author
classification: Hybrid IP
access: full-read-all-team
priority: P0
parent_document:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
related:
  - "[[LCM-Architecture]]"
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[8-Layer-Architecture]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[I-equals-MC2]]"
  - "[[Autonomous-Enterprise]]"
  - "[[Canonical-Facts-v2026-05]]"
persona_routing:
  - ctopod
  - masterpod
  - ethicspod
gates:
  - "P0 — peer canonical alongside MindFleet-Architecture-Rules-v1.0 and Vector-Memory-Architecture-ADR-v1.0; required before P1-018 AI-ML-Infrastructure-Architecture authors"
vault_path: Quintuple-KB/01_Canonical/Architecture/Multi-Model-Hybrid-LCM-v1.0.md
tags: [canonical-architecture, multi-model-hybrid, open-source-models, persona-model-assignment, lcm, fine-tuning-strategy, v1.0]
---

# Multi-Model-Hybrid-LCM v1.0
> **Per-persona open-source large-model assignment for MindFleet for Quintuple.**
> Locks the open-source-only principle, the multi-model hybrid principle, the three-tier reasoning load classification, the per-persona model assignment for the thirteen personas at v1.0, the fine-tuning strategy, and the failure modes the architecture defends against. Upstream of [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3 and gates [[AI-ML-Infrastructure-Architecture-v1.0]] (P1-018).
>
> v1.0 DRAFT · 2026-05-28 · Awaiting Founder lock ratification at Stage F+1.

---

## TABLE OF CONTENTS

1. [Foundational Premise](#1--foundational-premise)
2. [Selection Criteria](#2--selection-criteria)
3. [The Per-Persona Model Assignment](#3--the-per-persona-model-assignment)
4. [The Open-Source Model Roster](#4--the-open-source-model-roster-v10)
5. [Per-Persona Assignment Table](#5--per-persona-assignment-table)
6. [Brain Eyes Hands Sub-Routing Discipline](#6--braineyeshands-sub-routing-discipline)
7. [Fine-Tuning Strategy at v1.0](#7--fine-tuning-strategy-at-v10)
8. [Failure Modes the Architecture Defends Against](#8--failure-modes-the-architecture-defends-against)
9. [Amendment Protocol](#9--amendment-protocol)
10. [CHANGELOG](#10--changelog)

---

## §1 — FOUNDATIONAL PREMISE

### 1.1 The LCM-Architecture Inheritance

Quintuple's category vocabulary — Large Cognitive Model (LCM) — is defined in [[LCM-Architecture]]. The LCM is composed of three operational components: Brain (reasoning), Eyes (perception), Hands (execution). Every MindFleet persona pod is an LCM implementation.

This document does not redefine the LCM. It locks the **Model Layer** within the Brain component — specifically, the open-source large-model assignment per persona pod and the rationale for that assignment. Brain is the cognitive engine; the Model is the engine's substrate.

Where [[LCM-Architecture]] asks *what does a cognitive system do*, this document asks *which model serves which persona's reasoning at v1.0 of MindFleet for Quintuple*.

### 1.2 Why Open-Source-Only

Per [[Autonomous-Enterprise]] and [[Canonical-Facts-v2026-05]], Quintuple is positioned as a **Governance-First AI Operating System**. The model layer is the cognitive substrate of every persona's reasoning. Governance-First cannot be claimed credibly while the substrate is closed-weight, closed-license, or closed to fine-tuning.

Four non-negotiable reasons for open-source-only at MFQ v1.0:

| # | Reason | Implication |
|---|---|---|
| 1 | **Audit trail integrity** | [[MindFleet-Architecture-Rules-v1.0]] Rule 1 requires immutable audit logs. A closed model whose reasoning cannot be inspected at the weights level breaks audit continuity at the deepest layer. |
| 2 | **Fine-tuning sovereignty** | Per [[Vault-Master-Architecture-v1.2]] §8.4, the vault produces a fine-tuning corpus. Closed models prohibit or restrict fine-tuning on commercial weights. The corpus is meaningless without the right to fine-tune. |
| 3 | **Data sovereignty** | MFQ is Quintuple's internal deployment only. Closed-API models egress reasoning context to vendor infrastructure. This is a Closed-IP violation by definition. |
| 4 | **Cost compounding inversion** | Closed-model API costs compound with usage; open-model inference costs compound with hardware utilisation, which is capital-asset depreciation. The economics invert: open-source becomes cheaper as MFQ scales. |

Closed-API models (OpenAI, Anthropic, Google) are explicitly out of scope for MFQ v1.0 persona pods. They remain in scope for **vault authoring** (Founder's Claude / ChatGPT usage during Phase 5) — but no MFQ-operational persona pod calls a closed-weight API.

### 1.3 Why Multi-Model Hybrid, Not Single-Model

The single-model architecture — one open-source LLM that serves all thirteen personas — is structurally rejected. Three reasons.

**Reason 1 — Cognitive load asymmetry.** masterpod conducts strategic reasoning that requires 70B-class capacity. supportpod conducts customer-response drafting that requires 7B-class capacity at most. Forcing both into the same model means either over-provisioning supportpod (latency and cost penalty) or under-provisioning masterpod (quality penalty). The cost-quality optimum is fundamentally per-persona.

**Reason 2 — Fine-tuning specificity.** A fine-tuned model is fine-tuned on a corpus. The corpus for ctopod (Engineering Blueprint + ADRs + Technical Standards) is structurally different from the corpus for cfopod (Finance Blueprint + Canonical-Facts + decision logs). Fine-tuning a single model on the union of all thirteen corpora produces a model that is the *average* of all personas — competent at none, specialised at none. Per-persona fine-tuning is the only way to preserve specialisation.

**Reason 3 — Hardware allocation efficiency.** Per [[Engineering-and-Technology-Blueprint-v1.0]] §2.3, the target hardware is M5/M4 MBP + Mac Mini Pro + enterprise servers. Different hardware tiers run different model sizes efficiently. A single-model architecture forces hardware homogeneity. A multi-model architecture allows each persona to run on the hardware tier sized for its model. This is the difference between using the hardware at 30% utilisation (single-model) and 70%+ (multi-model).

### 1.4 The I = MC² Connection

Per [[I-equals-MC2]], Intelligence = Models × Context². The multi-model hybrid is the **M layer's** architectural commitment. Per the locked principle in [[Platform-Architecture-ADR-v1.0]] §4.2, the C layer (vault) is upstream of all data infrastructure. The M layer (models) is downstream of vault completion but upstream of persona pod construction.

The compounding mechanism: each persona's model is fine-tuned on the vault subset its persona consumes (per [[Vault-Master-Architecture-v1.2]] §12.3 routing). As the vault grows, each persona's fine-tuning corpus grows, each persona's model improves on its specific cognitive scope, and the C² term compounds **per-persona**, not in aggregate.

A single-model architecture forfeits this compounding. It compounds once, globally. Multi-model compounds thirteen times, locally — and the union of thirteen specialised compounders dominates a single generalist compounder. This is the diversification mechanism that makes Quintuple's intelligence defensible.

---

## §2 — SELECTION CRITERIA

The per-persona model assignment in §3 and §5 is determined by the six criteria below. The criteria are applied in the order listed; ties at any criterion are broken by the next criterion.

### 2.1 Reasoning Load

The cognitive task profile per persona. Quintuple uses a three-tier classification:

- **Tier 1 — Strategic reasoning.** Multi-step planning, cross-domain synthesis, scenario modelling, ambiguity resolution. Models: 70B+ instruction-tuned or reasoning-optimised.
- **Tier 2 — Operational reasoning.** Single-domain decision-making within a defined scope, policy interpretation, structured output. Models: 13B–32B instruction-tuned.
- **Tier 3 — Interactive reasoning.** Short-form drafting, customer-facing response, lightweight summarisation. Models: 7B–8B instruction-tuned.

### 2.2 Latency Tolerance

- **Interactive (<2s):** required for personas that respond to Founder or customer queries (supportpod, coopod-Thaarai). Constrains model size and runtime selection.
- **Working (2–30s):** acceptable for personas operating in Advisory Mode (ctopod, cfopod most operations).
- **Batch (>30s, async):** acceptable for researchpod synthesis, masterpod monthly strategic reviews, fine-tuning workflows.

### 2.3 Context Window Requirements

Per [[Vault-Master-Architecture-v1.2]] §12.3 persona-to-vault routing, each persona has a defined vault footprint. The retrieval-augmented context must fit within the model's context window. Minimum: 32K tokens. Preferred for Tier 1 personas: 128K tokens.

### 2.4 Fine-Tuning Feasibility

A persona is **fine-tunable at v1.0** if:

1. Its function blueprint is locked (per Phase 5 progression),
2. Its vault corpus exceeds approximately 50,000 high-quality tokens of doctrine + decisions + standing research, and
3. Its open-source model weights permit fine-tuning under the model's license.

Personas failing one or more criteria operate at v1.0 on **base model + heavy RAG**. Fine-tuning is scheduled per persona as the corpus matures (v1.1, v2.0).

### 2.5 Hardware Fit

Per [[Engineering-and-Technology-Blueprint-v1.0]] §2.3, the target hardware is:

- **M5 MacBook Pro** (Founder primary) — Tier 1/2 model hosting for interactive work
- **M4 MacBook Pro** (Mano + future hires) — Tier 2/3 model hosting for engineering personas
- **Mac Mini Pro** (always-on workstation) — Tier 1/2 model hosting for batch work, fine-tuning, persistent persona pods
- **Enterprise servers** (256GB+ RAM class) — Tier 1 70B+ model hosting for masterpod, ethicspod, multi-tenant Qdrant, fine-tuning workloads

Model size is constrained by available unified memory (Apple Silicon) or VRAM (enterprise GPUs). The hardware allocation per persona is specified in §5.

### 2.6 License Compliance

**Acceptable:** Apache 2.0, MIT, Llama 3 Community License (commercial use permitted, fine-tuning permitted under stated terms).

**Conditionally acceptable:** Llama 3 Community License — the >700M MAU restriction is irrelevant to MFQ internal use; permissible.

**Excluded:** Models with explicit fine-tuning prohibitions, commercial-use restrictions inconsistent with MFQ deployment, or ambiguous licensing (e.g., research-only licenses, custom non-OSI licenses with unclear commercial terms).

---

## §3 — THE PER-PERSONA MODEL ASSIGNMENT

The thirteen personas are assigned to one of three tiers per §2.1 reasoning load classification. Each tier has a default model class; per-persona assignments within a tier are further specified in §5.

### 3.1 Tier 1 — Strategic Reasoning

**Personas:** masterpod, researchpod, ctopod, cfopod, ethicspod.

**Default model class:** 70B+ instruction-tuned, reasoning-optimised, 128K context, fine-tunable.

**Operative pattern:** each Tier 1 persona has a primary model assignment from the v1.0 roster (§4.1) and a designated fallback model from the same roster. Fallback is exercised on primary unavailability (hardware fault, model deprecation, license change) — not on operational preference.

**Fine-tune at v1.0:** YES for masterpod, researchpod, ctopod, cfopod. PARTIAL for ethicspod (corpus density evaluated at fine-tune packet).

### 3.2 Tier 2 — Operational Reasoning

**Personas:** chropod, salespod, cmopod, pmopod, legalpod.

**Default model class:** 13B–32B instruction-tuned, 32K+ context, fine-tunable.

**Operative pattern:** primary + fallback within the same size class. Tier 2 personas may route specific high-complexity queries to Tier 1 models via masterpod orchestration (per [[Strategy-Blueprint-v1.0]] §3B.3 Orchestration Mode).

**Fine-tune at v1.0:** YES for chropod (HR Blueprint locked, rich corpus), pmopod (Master Register + Decision Log corpus). PARTIAL for salespod, cmopod, legalpod — fine-tune scheduled at v1.1 after their respective function blueprints lock.

### 3.3 Tier 3 — Interactive / Specialised

**Personas:** supportpod, designpod, coopod-Thaarai.

**Default model class:** 7B–8B instruction-tuned, 32K context.

**Operative pattern:** base model + heavy RAG against vault routing (supportpod, designpod) or customer tenant context (coopod-Thaarai per [[Vault-Master-Architecture-v1.2]] §12.3).

**Fine-tune at v1.0:** NO. Corpus density insufficient at v1.0; base + RAG is the operational mode. Fine-tune scheduled per persona at v1.1+ as corpus matures.

### 3.4 Cross-Tier Routing

Tier 2 and Tier 3 personas may escalate to Tier 1 models for specific query classes. The escalation is **always via masterpod orchestration**, not by direct sub-routing within the persona. Direct sub-routing creates audit-trail ambiguity — which model produced which reasoning. masterpod orchestration preserves the audit chain per [[MindFleet-Architecture-Rules-v1.0]] Rule 1.

---

## §4 — THE OPEN-SOURCE MODEL ROSTER (v1.0)

Open-roster, four primary families. Each family is permitted at v1.0; per-persona selection within the family is specified in §5.

### 4.1 Reasoning-Class Models (70B+)

| Model | License | Strengths | Use at Quintuple |
|---|---|---|---|
| **Llama 3.3 70B Instruct** | Llama 3 Community | Strong instruction following, broad world knowledge, large fine-tune ecosystem | Default for Tier 1 generalist personas (masterpod, cfopod) |
| **Qwen 2.5 72B Instruct** | Apache 2.0 | Long context (128K), multilingual (incl. Tamil for distributor OS context), strong synthesis | Default for researchpod; multilingual Tier 1 work |
| **DeepSeek-R1 Distill 70B** | MIT | Reasoning-optimised chain-of-thought, strong on multi-step problems | Default for ethicspod (governance reasoning); ctopod for architectural decisions |

### 4.2 Mid-Size General-Purpose Models (13B–32B)

| Model | License | Strengths | Use at Quintuple |
|---|---|---|---|
| **Llama 3.1 13B Instruct** | Llama 3 Community | Balanced general-purpose | Default Tier 2 generalist |
| **Qwen 2.5 14B Instruct** | Apache 2.0 | Strong structured-output reasoning, JSON discipline | pmopod (structured outputs to register, decision logs); legalpod |
| **Mistral Small (24B) Instruct** | Apache 2.0 | Strong reasoning per parameter, low latency | salespod, cmopod |
| **Qwen 2.5 Coder 32B** | Apache 2.0 | Code-specialised | ctopod for code-specific tasks (cross-tier specialised) |

### 4.3 Small Interactive Models (7B–8B)

| Model | License | Strengths | Use at Quintuple |
|---|---|---|---|
| **Llama 3.1 8B Instruct** | Llama 3 Community | Fast, broadly capable | supportpod default |
| **Qwen 2.5 7B Instruct** | Apache 2.0 | Multilingual, fast | coopod-Thaarai (Tamil/Hindi customer context); supportpod fallback |
| **Mistral 7B Instruct v0.3** | Apache 2.0 | Lightweight, low latency | supportpod fallback |

### 4.4 Specialised Cross-Cutting Models

| Model | License | Function | Personas Served |
|---|---|---|---|
| **nomic-embed-text v1.5 (Embedding)** | Apache 2.0 | 768-dim Cosine embeddings, 8192 context | All personas (vault retrieval via Qdrant per [[Vector-Memory-Architecture-ADR-v1.0]] §5.6) |
| **Qwen 2.5 VL 7B (Vision)** | Apache 2.0 | Image and document-image understanding | designpod (layout review); document-image OCR for vault ingestion |
| **Qwen 2.5 Coder 32B** | Apache 2.0 | Code reasoning, code generation, code review | ctopod for code-specific tasks |

### 4.5 What Is Excluded

| Excluded | Reason |
|---|---|
| **OpenAI GPT-4 family / o1 / o3** | Closed weights; closed API; audit trail break |
| **Anthropic Claude (Opus, Sonnet, Haiku)** | Closed weights; closed API |
| **Google Gemini** | Closed weights; closed API |
| **Mistral Medium / Large** | Commercial-API-only restrictions inconsistent with MFQ deployment |
| **Cohere Command R+** | License ambiguity for commercial fine-tuning |

Closed-API models remain in scope for **vault-authoring** (Founder's Claude / ChatGPT use during Phase 5). They are out of scope for MFQ-operational persona pods.

---

## §5 — PER-PERSONA ASSIGNMENT TABLE

The full thirteen-persona assignment at v1.0. Each row awaits Founder lock ratification at Stage F+1.

| # | Persona | Primary Model | Fallback | Size | Tier | Fine-Tune v1.0 | Primary Hardware |
|---|---|---|---|---|---|---|---|
| 1 | **masterpod** | Llama 3.3 70B Instruct | Qwen 2.5 72B | 70B | 1 | YES (priority) | Enterprise server |
| 2 | **researchpod** | Qwen 2.5 72B Instruct | Llama 3.3 70B | 72B | 1 | YES | Enterprise server |
| 3 | **ctopod** | DeepSeek-R1 Distill 70B (reasoning) + Qwen 2.5 Coder 32B (code) | Llama 3.3 70B | 70B + 32B | 1 | YES | Enterprise server (R1) + Mac Mini Pro (Coder) |
| 4 | **cfopod** | Llama 3.3 70B Instruct | Qwen 2.5 72B | 70B | 1 | YES | Enterprise server |
| 5 | **ethicspod** | DeepSeek-R1 Distill 70B (reasoning-optimised) | Llama 3.3 70B | 70B | 1 | PARTIAL — corpus density evaluated at fine-tune packet | Enterprise server |
| 6 | **chropod** | Llama 3.1 13B Instruct | Qwen 2.5 14B | 13B | 2 | YES | Mac Mini Pro |
| 7 | **salespod** | Mistral Small 24B | Qwen 2.5 14B | 24B | 2 | PARTIAL — scheduled v1.1 after Sales/GTM Blueprint locks | Mac Mini Pro |
| 8 | **cmopod** | Mistral Small 24B | Llama 3.1 13B | 24B | 2 | PARTIAL — scheduled v1.1 after Sales/GTM Blueprint locks | Mac Mini Pro |
| 9 | **pmopod** | Qwen 2.5 14B Instruct (structured-output discipline) | Llama 3.1 13B | 14B | 2 | YES | Mac Mini Pro |
| 10 | **legalpod** | Qwen 2.5 14B Instruct | Llama 3.1 13B | 14B | 2 | PARTIAL — scheduled v1.1 after Legal Blueprint locks | Mac Mini Pro |
| 11 | **supportpod** | Llama 3.1 8B Instruct | Mistral 7B v0.3 | 8B | 3 | NO — base + heavy RAG; fine-tune scheduled v1.1+ | M4 MBP or M5 MBP |
| 12 | **designpod** | Llama 3.1 8B Instruct + Qwen 2.5 VL 7B (vision) | Qwen 2.5 7B | 8B + 7B (VL) | 3 | NO — base + RAG | M4 MBP or M5 MBP |
| 13 | **coopod-Thaarai** | Qwen 2.5 7B Instruct (multilingual: Tamil, Hindi, English) | Llama 3.1 8B | 7B | 3 | NO at v1.0 — base + heavy RAG against customer tenant context, NOT vault corpus, per [[Vault-Master-Architecture-v1.2]] §12.3 | Customer-tenant deployment (external; not internal hardware) |

**Cross-cutting:** All thirteen personas use **nomic-embed-text v1.5** for embeddings (vault retrieval via Qdrant per [[Vector-Memory-Architecture-ADR-v1.0]] §5.6). No persona substitutes a different embedding model at v1.0 — schema consistency in Qdrant requires embedding consistency.

---

## §6 — BRAIN/EYES/HANDS SUB-ROUTING DISCIPLINE

Per [[LCM-Architecture]], each persona is an LCM with Brain + Eyes + Hands. The model assignments in §5 specify the **Brain's primary reasoning model**. Eyes and Hands may use different models for cost or latency optimisation.

### 6.1 Brain Sub-Routing

Tier 1 personas may sub-route within Brain when reasoning load is asymmetric within a single task:

- **Reasoning step:** primary model (Tier 1, 70B+)
- **Summarisation step:** fallback to a Tier 2 model (cost optimisation)
- **Routing decision step:** Tier 2 structured-output model (Qwen 2.5 14B)

The sub-routing must be **logged in the audit trail** per [[MindFleet-Architecture-Rules-v1.0]] Rule 1 — every model invocation is auditable.

### 6.2 Eyes Layer

Eyes is the perception layer per [[LCM-Architecture]] §EYES — converts raw signals into structured intelligence inputs.

At v1.0, Eyes uses nomic-embed-text v1.5 embeddings for all retrieval. Where text-to-text intelligence is required (e.g., extracting structure from unstructured data), Eyes routes to a Tier 2 model — typically Qwen 2.5 14B for structured-output discipline.

Eyes does NOT route to Brain for perception tasks. Brain is for reasoning over perceived data; Eyes is for converting raw signals into perceived data. This boundary is non-negotiable — collapsing it produces a 70B model doing 7B-model work, which is the cost-quality inversion §1.3 Reason 1 rejects.

### 6.3 Hands Layer

Hands is the execution layer per [[LCM-Architecture]] §HANDS — triggers actions, integrates with external systems, generates outputs.

Hands at v1.0 uses small, fast, structured-output models — typically Qwen 2.5 7B / 14B depending on output complexity. Code-generation Hands route to Qwen 2.5 Coder 32B (specialised model).

Hands does NOT route to Brain for action decisions. Brain decides what action to take; Hands executes it. The boundary is again non-negotiable.

---

## §7 — FINE-TUNING STRATEGY AT v1.0

### 7.1 Fine-Tune-At-v1.0 Personas

Per §5, the personas fine-tuned at v1.0 are: masterpod, researchpod, ctopod, cfopod, chropod, pmopod.

Order of fine-tuning (highest leverage first):

1. **masterpod** — Founder's reasoning extension; highest cross-cutting leverage
2. **ctopod** — Engineering knowledge externalisation; gates persona pod construction
3. **cfopod** — Finance reasoning; gates capital decisions
4. **chropod** — HR Blueprint v1.2 corpus is rich; fine-tune lands cleanly
5. **researchpod** — synthesis quality compounds across personas
6. **pmopod** — structured-output reliability for Master Register / Decision Log

### 7.2 Base + RAG Personas at v1.0

Per §5, these operate on base model + heavy RAG at v1.0:

- supportpod, designpod, coopod-Thaarai (Tier 3; corpus thin)
- salespod, cmopod, legalpod (Tier 2; function blueprints pending)
- ethicspod (Tier 1; corpus density evaluated case-by-case at fine-tune packet)

These personas are operational at v1.0; they are not less capable — they are differently architected. Base + RAG against the vault subset their persona routing specifies (per [[Vault-Master-Architecture-v1.2]] §12.3) produces reliable v1.0 quality. Fine-tuning is scheduled per persona as the corpus matures.

### 7.3 Fine-Tuning Corpus Boundaries

Per [[Vault-Master-Architecture-v1.2]] §8.4:

> Fine-tuning corpus (model weights): `status ∈ {locked, living}` AND `type ∈ doctrine classes` (canonical/architecture, function & persona doctrine, operational doctrine, standing research) AND `classification ≠ Closed IP`; excludes operational/system types and transients.

Per-persona fine-tuning corpora are subsets of the global fine-tune corpus, filtered by `persona_routing` matching the target persona (primary or secondary).

### 7.4 LoRA vs Full Fine-Tune

At v1.0, all fine-tunes are **LoRA / QLoRA** (low-rank adaptation). Rationale:

- **Hardware fit:** full fine-tunes of 70B+ models require enterprise GPU infrastructure beyond v1.0 scope
- **Iteration speed:** LoRA fine-tunes complete in 4–12 hours; full fine-tunes require days
- **Reversibility:** LoRA adapters can be hot-swapped; full fine-tunes lock the base weights
- **Versioning:** LoRA adapters are first-class artefacts trackable in `01_Canonical/Architecture/` adjacent to ADRs per [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3

Full fine-tunes are deferred to v2.0+ pending hardware availability and demonstrated LoRA insufficiency.

---

## §8 — FAILURE MODES THE ARCHITECTURE DEFENDS AGAINST

### 8.1 The "One-Model-For-Everything" Failure

Industry default. Rejected per §1.3. A single open-source model serving all thirteen personas forfeits per-persona compounding of C² and produces persona outputs that are the average of all corpora rather than the maximum of any.

### 8.2 The "One-Model-Per-Agent" Failure

MFQ is designed for approximately 108 Lead agents and 1,190+ Specialist agents within 13 personas. One model per agent is operationally impossible — hardware constraints, fine-tuning corpus per agent insufficient, audit-trail fragmentation.

The architecture is **one model per persona** (with cross-tier routing per §6.1). Agents within a persona share the persona's model. Specialisation within a persona is achieved via system prompts, tools, and context routing — not via additional models.

### 8.3 The "Always-The-Newest-Model" Failure

Model selection at v1.0 is locked. Model upgrades (e.g., Llama 3.3 → Llama 4 when released) proceed via amendment packet (§9), not by unilateral substitution. The C² term in I = MC² compounds with stable M; chasing M upgrades resets C² gains in fine-tuned adapters.

### 8.4 The "Closed-Model-Because-Easier" Failure

Closed-API models are excluded for MFQ persona pods per §1.2. This is the most common pattern in industry — adopting closed APIs because they are faster to integrate. Quintuple's category positioning (Governance-First) forbids it. The decision is locked at the category-vocabulary level, not at the per-persona level.

### 8.5 The "Vault-Independent Model Selection" Failure

Per [[Platform-Architecture-ADR-v1.0]] §4.2, infrastructure decisions are vault-derived. This document derives per-persona model selections from per-persona vault routing footprints (§5), not from generic industry benchmarks. A persona's model is selected to match its corpus; the corpus is not selected to match an industry-benchmark-favoured model.

---

## §9 — AMENDMENT PROTOCOL

### 9.1 What Requires Multi-Model-Hybrid-LCM Revision

| Trigger | Revision Type |
|---|---|
| New persona added to the 13 (rare; requires VMA amendment) | v1.x patch — add row to §5 |
| Per-persona model assignment change (model supersession; quality regression on benchmarks) | v1.x patch — modify §5 row; rationale in CHANGELOG |
| New model family addition to v1.0 roster (e.g., Mistral Medium open-weight release) | v1.x patch — add to §4.x table |
| Tier classification change (persona escalates Tier 3 → Tier 2 etc.) | v1.x patch — modify §3 and §5 |
| Open-source-only principle (§1.2) — never amended at v1.x | Requires v2.0 supersession event with Founder authorisation |
| Multi-model hybrid principle (§1.3) — never amended at v1.x | Requires v2.0 supersession event with Founder authorisation |

### 9.2 Locked-vs-Living Disposition

This document is **locked** at v1.0. Per-persona model assignments (§5) and the open-source model roster (§4) are versioned per [[Vault-Master-Architecture-v1.2]] §8.6 controlled-vocabulary governance — v1.x patches allowed via Founder-authorised amendment.

Principles (§1.2, §1.3, §1.4) are locked at v1.0 and require v2.0 supersession to amend.

### 9.3 Patch Cadence

Quarterly review of §4 roster and §5 assignments by ctopod + Founder. Out-of-cycle patches on supersession events (model deprecation, license change, hardware tier addition).

---

## §10 — CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-05-28 | Cross-cutting embedding corrected BGE-M3 → nomic-embed-text v1.5 (768-dim, Cosine, 8192 ctx) per [[Vector-Memory-Architecture-ADR-v1.0]] §5.6. Original BGE-M3 assertion was unreasoned authoring artefact superseded by VMA §5.6 binding. Three occurrences corrected (§4 roster table, §5 cross-cutting note, §5 Eyes paragraph). Founder-authorised Stage I 2026-05-28. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-05-28 | Initial Multi-Model-Hybrid-LCM authored as canonical Architecture document, P0 peer of [[MindFleet-Architecture-Rules-v1.0]] and [[Vector-Memory-Architecture-ADR-v1.0]]. Locks: open-source-only principle (§1.2); multi-model hybrid principle (§1.3); three-tier reasoning load classification (§2.1 / §3); per-persona model assignment for the 13 personas at v1.0 (§5); fine-tuning strategy with 6 personas fine-tuned at v1.0 and 7 on base + RAG (§7); failure modes the architecture defends against (§8); amendment protocol (§9). Per-persona assignment rationale draws from [[LCM-Architecture]] Brain/Eyes/Hands model, [[Engineering-and-Technology-Blueprint-v1.0]] §3A.3, [[Vault-Master-Architecture-v1.2]] §8.4 fine-tuning corpus rules, and target hardware spec per [[Engineering-and-Technology-Blueprint-v1.0]] §2.3. **LOCKED by Founder ratification at Stage F+1 (2026-05-28); commit chain extends e95b35c. No content changes from draft.** | Anand Ganesan (Founder & MD) — co-authored with Chief Architect |
