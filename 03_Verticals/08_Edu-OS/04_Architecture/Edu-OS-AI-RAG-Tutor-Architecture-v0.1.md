---
title: "Edu OS — AI / RAG / Tutor Architecture"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[8-Layer-Architecture]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-Data-Architecture-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/04_Architecture/Edu-OS-AI-RAG-Tutor-Architecture-v0.1.md
tags: [edu-os, architecture, ai, rag, tutor, lcm, retrieval, governance-first]
---

# Edu OS — AI / RAG / Tutor Architecture

> The AI-inference plane (Layers 3–6) for Edu OS: how models are routed, how grounded
> retrieval and reasoning work, and how execution is bounded. The Persona-1 Tutor built in
> `academy-tutor` is restated here tagged `BUILT`; never cross-referenced. Architecture-level
> only — P1 tutor/retrieval/corpus detail is R12, governance-cycle mechanics R10,
> per-persona behaviour R16–R20, model infra/deploy R30.

## §1 — Purpose & Scope
R08 fixes the AI plane: the LCM model, the governed-inference runtime, model routing (L3),
retrieval (L4), grounded reasoning (L5), and the bounded execution constraint (L6). It
**defers**: retrieval parameters, corpus membership and P1 tutor detail → R12; governance-cycle
mechanics → R10; per-persona behaviour → R16–R20; model infra/observability topology → R30/R27;
data plane → R09. Governing decisions: ADR-P002 (agent CapBAC), ADR-P003 (Orchestrator).

## §2 — The LCM Model (`BUILT`)
Each reasoner is a Large Cognitive Model — **Brain / Eyes / Hands** — with the LLM as a
component inside the Brain. The substrate's load-bearing constraint is inherited: **Hands is
read-only** (audit-write only). "Hands that can act without constraint is a liability, not a
capability" — execution is reversible, auditable, and bounded by Governance (L8).

## §3 — Governed-Inference Runtime (`BUILT`)
Every reasoning turn runs the 5-stage cycle: **Draft** (assemble context + retrieval request) →
**Approve** (abstention gate: abstain *before* any generation if grounding is insufficient) →
**Execute & Monitor** (reason over retrieved context only; real-time grounding check) →
**Audit** (immutable per-turn log written *before* the response is surfaced; audit-write
failure = hard stop) → **Learn** (offline eval). Mechanics → R10.

## §4 — Intelligence Layer (L3)
LiteLLM gateway routes all model calls (`BUILT`) — no reasoner calls the model backend
directly. Responsibilities: model routing (a strong model for complex turns, a fast/cheap model
for simple ones), cost tracking, central guardrails, and a **model-swap seam** (the backend is
configuration, not a hardwired dependency — portability). Inference is pinned to in-region
Bedrock (ap-south-1), enforced per R09 residency. **`FRESH`:** the gateway adds explicit
**guardrails** — PII redaction and jailbreak/prompt-injection detection — a hard requirement
given the under-18 user base.

## §5 — Perception Layer (L4) — Retrieval
Hybrid retrieval (`BUILT`): HNSW cosine (dense) + Postgres BM25 (sparse) → **RRF fusion**
(k=60, equal weight); `top_k=8`, `similarity_floor=0.70`, `min_chunk_count=2`; an
`agent_scope` physical fail-closed gate at index-build plus tenant RLS. **`FRESH` positions:**
RRF-only Phase-1 is retained (validated and defensible for a tenant-scoped curriculum corpus),
with a **reranker seam** — an optional cross-encoder reranker behind a flag (Phase-1.5),
A/B-tested on RAGAS context-precision before adoption. `similarity_floor` is a **calibration
hypothesis**, not a constant — calibrated per nomic embedding-prefix (`search_query:` /
`search_document:`), with **abstention rate tracked as a first-class metric.** Per-domain
retrieval scopes extend the pattern to P2–P5. Parameters/corpus detail → R12.

## §6 — Reasoning Layer (L5)
The Brain reasons **strictly over retrieved context** — no parametric-knowledge claims — and
attributes every claim to a source (`chapter_id · section_heading · source_path`); insufficient
grounding yields a well-formed abstention, never a guess (`BUILT`). The intelligence line is
**comprehension/operational/compliance only**; no behavioural or predictive inference (Locked #2).
Reasoners: the Tutor (P1, `BUILT`); the four persona reasoners P2–P5 (`FRESH`); and the Master
Orchestrator's cross-domain reasoning (`FRESH`, sits above the persona reasoners — architecture
→ ADR-P003).

## §7 — Execution Layer (L6)
The Tutor's Hands is **audit-write only** (`BUILT`). **`FRESH`:** persona reasoners (P2–P5) may
carry bounded execution (e.g. drafting a compliance summary, an alert), but **every
state-modifying action is bounded, reversible, audited, and teacher/human-in-the-loop gated**
(Locked #3) — no autonomous mutation. Broadening any reasoner beyond this read-mostly envelope
(true agentic tool use) requires its own ADR (inherited discipline).

## §8 — Evaluation & Observability
Per-turn Langfuse traces + an offline **RAGAS CI gate** — faithfulness (≥0.90), context
precision, context recall, answer relevance — pass/fail; the build does not ship on failure
(`BUILT`). **`FRESH`:** component-level eval to separate *retrieval* failures from *generation*
failures, and a **SafeRAG-style adversarial test** in CI (silver-noise / context-conflict /
injection) given the minors-and-compliance stakes. Traces are keyed to the audit log so
cross-persona coordination failures are debuggable at the boundary. Topology → R27/R30.

## §9 — Corpus Boundary
The Tutor grounds **only on teachable canon**; non-teachable operational content is excluded by
a query-time boundary check **and** an ingest-time leakage gate — both required, fail-closed
(`BUILT`). **`FRESH`:** each persona carries its own `agent_scope` corpus partition; no
cross-persona corpus bleed. Membership/ingest detail → R12.

## §10 — Pedagogical Stance (P1 — position)
The Tutor teaches by probing, withholding direct answers where pedagogically correct, and
diagnosing the failed concept; it resists sycophancy and **measures efficacy via aggregate
concept-mastery, never engagement** (comprehension-only). Detail → R11 / R13.

## §11 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| LCM Brain/Eyes/Hands, read-only Hands | Yes | per-persona bounded execution |
| 5-stage governed runtime | Yes | cross-domain (Orchestrator) |
| LiteLLM routing + model-swap seam | Yes | gateway guardrails (PII/jailbreak) |
| HNSW+BM25→RRF, abstention, citations | Yes | reranker seam; floor calibration; per-domain scopes |
| RAGAS CI gate | Yes | component-level + SafeRAG adversarial |
| Corpus boundary (dual gate) | Yes | per-persona agent_scope partitions |
| Tutor reasoner (P1) | Yes | P2–P5 reasoners; Orchestrator reasoning |

## §12 — Cross-References
Depends on: R05, R09, ADR-P002, ADR-P003. Feeds: R12 (P1 tutor/retrieval/corpus), R10
(governance cycle), R16–R20 (persona reasoners + Orchestrator), R27 (observability/audit), R30
(model infra/deploy).

## §13 — Open Flags
- Reranker adoption is empirical (Phase-1.5 A/B on RAGAS); RRF-only ships Phase-1.
- `similarity_floor` / embedding-prefix calibration is an open empirical task (tracked here, executed in R12).
- Persona-execution envelopes (what bounded actions each of P2–P5 may take) are specified in R16–R19 against the §7 constraint.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial Edu OS AI/RAG/Tutor Architecture. LCM Brain/Eyes/Hands with read-only Hands (BUILT); 5-stage governed runtime (BUILT); LiteLLM routing + model-swap seam + FRESH gateway guardrails; HNSW+BM25→RRF retrieval (BUILT) + FRESH reranker seam, floor calibration, per-domain scopes; comprehension-only grounded reasoning; FRESH per-persona bounded execution (human-gated); RAGAS gate (BUILT) + FRESH component-level + SafeRAG adversarial; dual-gate corpus boundary + per-persona partitions; P1 pedagogical stance. | Founder (AG) — drafted with Chief Product Architect |
