---
title: Proposal — Default Shared Retrieval Embedding Standard v0.1
type: proposal-packet
status: RATIFIED — see 01_Canonical/Architecture/Default-Shared-Retrieval-Embedding-Standard-v1.0.md
version: v0.1
last_updated: 2026-08-28
ratification_date: 2026-08-28
addressed_to: Strategy & Capital / masterpod
prepared_by: Engineering / ctopod
write_authority: Proposal only; no canonical write
classification: Hybrid IP
---

# Proposal — Default Shared Retrieval Embedding Standard v0.1

**Packet ID:** `ENG-CTOPOD-20260827-PROP-EMBED-01`  
**Addressed to:** Strategy & Capital / masterpod  
**Co-review:** Engineering; relevant vertical owner for any exception

## Proposed rule

Adopt `nomic-embed-text v1.5`, 768 dimensions, Cosine distance, as the **default shared retrieval embedding standard** for Quintuple retrieval corpora, with an explicit exception and amendment route. “Default” is intentional; this is not a universal mandatory lock across every future corpus.

## Evidence

- MFQ AI/ML Infrastructure binds nomic-embed-text v1.5, 768 dimensions, and Cosine for its retrieval corpora: `02_Functions/03_Engineering-and-Technology/AI-ML-Infrastructure-Architecture-v1.0.md` §2.1.
- Academy Platform P-001 adopts the same model and dimensionality for its pgvector Tutor corpus while explicitly distinguishing adoption from literal MFQ Qdrant scope: `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0.md` §2, Note-A.
- Edu OS Data Architecture records `embedding vector(768)`, HNSW Cosine, and nomic-embed-text v1.5 for the vertical retrieval plane: `03_Verticals/08_Edu-OS/04_Architecture/Edu-OS-Data-Architecture-v0.1.md` §5.

## Exception route

A different embedding model requires a documented quality, language, latency, residency, or cost rationale; an evaluated migration path; corpus compatibility evidence; and an amendment or decision record at the authority level that owns the affected corpus. A different vector store is not itself an embedding exception.

## Required decision output

```text
CANON_PROPOSAL_STATUS: RATIFIED
DEFAULT_EMBEDDING_STANDARD: RATIFIED as 01_Canonical/Architecture/Default-Shared-Retrieval-Embedding-Standard-v1.0.md
EXCEPTION_ROUTE: Per canonical document
```

**RATIFIED — see 01_Canonical/Architecture/Default-Shared-Retrieval-Embedding-Standard-v1.0.md**
