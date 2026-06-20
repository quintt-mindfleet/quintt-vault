---
title: "Edu OS — 8-Layer Architecture Mapping"
type: vertical-kb
status: living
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
  - "[[Edu-OS-AI-RAG-Tutor-Architecture-v0.1]]"
  - "[[Edu-OS-Governance-Architecture-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/04_Architecture/Edu-OS-8-Layer-Mapping-v0.1.md
tags: [edu-os, architecture, 8-layer, mapping, crosswalk]
---

# Edu OS — 8-Layer Architecture Mapping

> The canonical-layer ↔ Edu OS instantiation crosswalk: for each of the eight layers, its
> canonical role, how Edu OS instantiates it, whether the substrate is BUILT or FRESH, and where
> it is specified. This is a synthesis/reference table over R05, R08, R09, R10 and the ADRs — it
> coins no new architecture. Use it to locate where any layer's design lives.

## §1 — Purpose & Scope
A reference crosswalk, not a source of new decisions. It binds the locked 8-Layer Architecture to
the Edu OS authoring set so engineering can answer "where is Layer N specified" in one lookup.
Closes the architecture tier (R05/R32/R09/R08/R10/R06).

## §2 — The Mapping
| Layer | Canonical role (locked) | Edu OS instantiation | Substrate | Specified in |
|---|---|---|---|---|
| **L1 Infrastructure** | Physical/cloud foundation — compute, storage, networking, security | Supabase Postgres (India) + AWS Bedrock pinned ap-south-1; residency enforced via SCP/IAM | `BUILT` + `FRESH` (residency enforcement, scale topology) | R09 §residency; R30 (infra/deploy) |
| **L2 Data** | Ingest, structure, store, make accessible — the memory layer | pgvector + HNSW; tenant RLS; append-only ledgers; child-data pipeline + guardian-consent ledger; deeper SBAC; aggregate channel + DP-seam | `BUILT` (vectors/RLS/ledgers) + `FRESH` (child-data, consent ledger, SBAC depth, DP-seam) | R09; ADR-P001 |
| **L3 Intelligence** | LLM selection, orchestration, prompt architecture, model routing | LiteLLM gateway — routing, cost, model-swap seam; gateway guardrails (PII redaction, jailbreak detection) | `BUILT` (gateway/routing/seam) + `FRESH` (guardrails) | R08 §4 |
| **L4 Perception (Eyes)** | Monitor environment — state, signals, anomalies, triggers | Hybrid retrieval HNSW+BM25→RRF; agent_scope fail-closed gate; reranker seam; per-domain corpus scopes; floor calibration | `BUILT` (hybrid retrieval/gate) + `FRESH` (reranker seam, per-domain scopes) | R08 §5; R12 (P1 detail) |
| **L5 Reasoning (Brain)** | Cognitive core — reason over structured inputs; produce decisions/plans | Grounded reasoning over retrieved context, citations, abstention; comprehension-only; P2–P5 reasoners; Orchestrator cross-domain reasoning | `BUILT` (tutor reasoner) + `FRESH` (P2–P5, Orchestrator reasoning) | R08 §6; R16–R20 |
| **L6 Execution (Hands)** | Convert reasoning to action; reversible, auditable, bounded — "Hands that can act without constraint is a liability" | Read-only Hands (audit-write only) for P1; per-persona bounded execution (reversible, audited, human-gated); Rollback activated | `BUILT` (read-only Hands) + `FRESH` (bounded execution, Rollback) | R08 §7; R10 §3 |
| **L7 Coordination** | Multi-agent orchestration — coordinated, not conflicting | Master Orchestrator (L7 instantiation, own CapBAC); deterministic bounded routing; per-persona spec-contract template; evaluator seam (P3/P4) | **`FRESH` (entire layer)** — Academy was single-agent (FLAG-COORD); no BUILT substrate | ADR-P003 |
| **L8 Governance** | Oversight, compliance, audit, access control, decision logging, explainability | 5-stage cycle; 7 governance rules (product-side enforcement); 4-layer authz + RLS; hash-chained/anchored audit; HITL SLAs; framework crosswalk; comprehension-only invariant | `BUILT` (cycle/rules/audit) + `FRESH` (hash-chain, SLAs, crosswalk, product-side enforcement) | R10; ADR-P001; ADR-P002 |

## §3 — Layer Notes
- **L7 is the only greenfield layer.** Every other layer extends a BUILT Academy floor; Coordination has none — it is defined entirely by ADR-P003 and gates the persona build (R16–R20).
- **L6 Rollback** is dormant for the read-only P1 Tutor and becomes live once P2–P5 carry bounded execution (R10 §3).
- **The Tutor (P1) spans L2/L4/L5/L8** and deliberately omits operational L6 — the architectural form of the read-only constraint.

## §4 — Cross-Cutting Concerns
- **Authorization** (ADR-P002: RBAC/SKBAC/CapBAC/SBAC + relationship-RLS) cross-cuts L2 (RLS/scope), L5 (skill/capability gating), L8 (enforcement).
- **Governance** (L8) cross-cuts every layer — the cycle is fractal; no layer operates outside it.
- **Residency** binds L1+L2 (India data plane + in-region inference).
- **The moat** (aggregate channel + fiduciary) lives at L2 (data) under L8 governance (ADR-P001).

## §5 — BUILT / FRESH Summary
Academy built a single-agent stack across L1–L6 + L8. Edu OS is additive: it hardens each built
layer (FRESH deltas above) and adds the **entire L7 Coordination layer** plus the cross-domain
persona set. No layer is rebuilt; every layer is either inherited-and-extended or (L7) net-new.

## §6 — Cross-References
Synthesizes: R05 (system topology), R08 (L3–L6 AI plane), R09 (L1–L2 data plane), R10 (L8
governance plane), ADR-P001/P002/P003. Feeds: R16–R20 (persona instantiation per L5–L7), R30
(L1 infra), R12 (L4 P1 retrieval detail).

## §7 — Open Flags
- None architectural. Per-layer detail deepens as downstream docs (R12, R16–R20, R26, R27, R30) are authored; this table is the index into them.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial 8-Layer ↔ Edu OS crosswalk. Per-layer canonical role, Edu OS instantiation, BUILT/FRESH substrate, and authoring-doc pointer for L1–L8. L7 Coordination identified as the only entirely-FRESH layer (Academy single-agent floor); cross-cutting authz/governance/residency/moat mapped. Closes the architecture tier. | Founder (AG) — drafted with Chief Product Architect |
