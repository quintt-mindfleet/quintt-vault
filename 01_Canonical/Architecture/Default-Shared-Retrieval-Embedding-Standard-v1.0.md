---
title: Default Shared Retrieval Embedding Standard
type: canonical-architecture-document
status: locked
version: v1.0
last_updated: 2026-08-28
ratified_by: Strategy & Capital / masterpod
ratification_date: 2026-08-28
source_proposal: ENG-CTOPOD-20260827-PROP-EMBED-01
classification: Hybrid IP
---

# Default Shared Retrieval Embedding Standard

## Rule
nomic-embed-text v1.5, 768 dimensions, Cosine distance, is the default shared retrieval
embedding standard for Quintuple retrieval corpora. "Default" is intentional — this is not
a universal mandatory lock across every future corpus.

## Exception route
A different embedding model requires a documented quality/language/latency/residency/cost
rationale, an evaluated migration path, corpus compatibility evidence, and an amendment
record at the authority level owning the affected corpus. A different vector store alone
does not constitute an exception.

## Evidence
- MFQ AI/ML Infrastructure binds nomic-embed-text v1.5, 768 dimensions, Cosine (§2.1).
- Academy Platform P-001 adopts the same model/dimensionality for its pgvector Tutor
  corpus, distinguishing adoption from literal MFQ Qdrant scope (§2, Note-A).
- Edu-OS Data Architecture records embedding vector(768), HNSW Cosine, nomic-embed-text
  v1.5 for the vertical retrieval plane (§5).
