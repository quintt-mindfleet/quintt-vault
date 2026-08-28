---
title: "Default Shared Retrieval Embedding Standard"
type: canonical-architecture
status: locked
version: v1.0
last_updated: 2026-08-28
owner: Anand Ganesan (Founder & MD)
co_owner: masterpod, Engineering
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
related:
  - "[[8-Layer-Architecture]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Edu-OS-Data-Architecture-v0.1]]"
vault_path: Quintuple-KB/01_Canonical/Architecture/Default-Shared-Retrieval-Embedding-Standard-v1.0.md
tags: [architecture, embedding, retrieval, nomic, standard, canon, v1.0]
---

# Default Shared Retrieval Embedding Standard v1.0

> **Canonical Architecture Rule.** Ratified by masterpod on 2026-08-28.

## §1 — The Standard

`nomic-embed-text v1.5`, 768 dimensions, Cosine distance, is the **default shared retrieval embedding standard** for Quintuple retrieval corpora.

## §2 — Rationale & Evidence

Adopting a shared embedding standard enables cross-corpus retrieval compatibility and simplifies the embedding pipeline across different verticals and layers.

- **MFQ Infrastructure:** Binds nomic-embed-text v1.5, 768 dimensions, and Cosine for retrieval corpora. Cite: AI/ML Infrastructure Architecture §2.1 [1].
- **Academy Platform:** Adopts the same model and dimensionality for its pgvector Tutor corpus. Cite: Academy Platform ADR P-002 [2].
- **Edu OS:** Records `embedding vector(768)`, HNSW Cosine, and nomic-embed-text v1.5 for the vertical retrieval plane. Cite: Edu-OS Data Architecture §5 [3].

## §3 — Exception & Amendment Route

“Default” is intentional; this is not a universal mandatory lock. A different embedding model requires:
1. Documented quality, language, latency, residency, or cost rationale.
2. Evaluated migration path and corpus compatibility evidence.
3. Amendment or decision record at the authority level owning the affected corpus.

A different vector store (e.g., pgvector vs Qdrant) is not itself an embedding exception.

## §4 — References

[1] [[AI-ML-Infrastructure-Architecture-v1.0]]  
[2] [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]  
[3] [[Edu-OS-Data-Architecture-v0.1]]

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-28 | Initial canonical release. Ratified by masterpod (Strategy & Capital). | masterpod |
