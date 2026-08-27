---
title: AI/ML Infrastructure Corpus Store Provider Boundary v1.0
type: architecture-boundary-record
status: living
version: v1.0
last_updated: 2026-08-27
owner: ctopod
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
related:
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Edu-OS-Data-Architecture-v0.1]]"
  - "[[Edu-OS-Environment-Config-Deployment-v0.1]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/AI-ML-Infrastructure-Corpus-Store-Provider-Boundary-v1.0.md
tags: [ai-ml, corpus, vector-store, provider, boundary, layer-a, layer-b]
---

# AI/ML Infrastructure Corpus, Store, and Provider Boundary v1.0

> This is a relationship and boundary record. It does **not** replace Qdrant for MindFleet for Quintuple and does not make one vertical’s provider, store, or deployment choice universal.

## Boundary matrix

| System | Layer | Consumer | Corpus | Store | Embedding / retrieval | Provider/runtime posture | Authority |
|---|---|---|---|---|---|---|---|
| MindFleet for Quintuple (MFQ) | Layer B | Persona pods and internal AI OS | MFQ fine-tuning and LTM retrieval corpora; persona-routed, Closed IP excluded | Qdrant collections, including `quintuple_kb_vault` and per-persona STM | nomic-embed-text v1.5, 768-dim, Cosine; Qdrant retrieval | MFQ runtime matrix follows model × hardware; local/open-source operational boundary | `AI-ML-Infrastructure-Architecture-v1.0.md` §§2.1–3.4 |
| Academy Tutor | Layer A | Student-facing Tutor | Curriculum-only Tutor corpus; `agent_scope: tutor`; separate from MFQ corpora | Supabase Postgres / pgvector, HNSW; no Qdrant dependency for the Tutor corpus | nomic-embed-text v1.5, 768-dim, Cosine; hybrid dense/sparse retrieval | LiteLLM gateway on Fly.io Mumbai routes Phase 1 generation to Bedrock Mumbai; Phase 2 self-hosted destination unassigned | `Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0.md`; `Academy-Platform-ADR-P002-Vector-Store-v1.0.md` |
| Edu OS | Layer A | Institutional vertical personas and orchestration surfaces | Edu OS application/curriculum and governed aggregate channels; vertical-local scope and data classes | Postgres + pgvector in the unified managed India-region store; no separate vector DB | pgvector(768) / nomic-embed-text v1.5; agent-scope and RLS controls | LiteLLM/provider seam; Bedrock ap-south-1 and hosted Mumbai/Fly substrate in current build state | `Edu-OS-Data-Architecture-v0.1.md`; `Edu-OS-Environment-Config-Deployment-v0.1.md`; `Edu-OS-Tech-PMO-and-Execution-Register-v0.1.md` |

## Invariants

1. MFQ Qdrant remains the Layer B memory substrate; this record does not replace it.
2. Academy Tutor and Edu OS are Layer A vertical systems with their own corpus, data, tenancy, and deployment boundaries.
3. A common embedding model does not imply a common vector store, corpus membership rule, provider, or operational authority.
4. Layer A provider choices are governed by the vertical’s ADRs and residency/contract gates; they are not automatically MFQ runtime decisions.
5. Cross-layer ingestion is fail-closed and requires explicit scope, classification, routing, and authority.

## Open boundary items

- Academy P-001 queues an AI/ML Infrastructure wording amendment to formalise the shared retrieval embedding adoption beyond MFQ Qdrant.
- Edu OS retrieval threshold and embedding-prefix calibration remain empirical signals, not universal constants.
- A future MFQ hardware/runtime change remains a Layer B decision and must not be inferred from Layer A hosted deployment.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-27 | Added explicit MFQ, Academy Tutor, and Edu OS corpus/store/provider/deployment boundaries. | Engineering / ctopod |
