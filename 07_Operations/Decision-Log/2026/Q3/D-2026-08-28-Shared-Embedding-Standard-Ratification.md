---
title: "Decision — Ratification of Default Shared Retrieval Embedding Standard"
type: decision-log
status: locked
version: v1.0
last_updated: 2026-08-28
decision_date: 2026-08-28
owner: Anand Ganesan (Founder & MD)
co_owner: masterpod
classification: Hybrid IP
persona_routing:
  - ctopod
  - masterpod
related:
  - "[[Default-Shared-Retrieval-Embedding-Standard-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q3/D-2026-08-28-Shared-Embedding-Standard-Ratification.md
tags: [decision-log, architecture, embedding, standard, ratification]
---

# Decision — Ratification of Default Shared Retrieval Embedding Standard

**Date:** 2026-08-28
**Decision owner:** Founder (Anand Ganesan)

## Context

Engineering proposed a default shared embedding standard (`nomic-embed-text v1.5`, 768-dim, Cosine) to enable cross-corpus retrieval compatibility. This standard was already convergent across MFQ, Academy, and Edu OS.

## Decision

Ratify the proposal and elevate it to vault canon as `01_Canonical/Architecture/Default-Shared-Retrieval-Embedding-Standard-v1.0.md`.

1. **Default Standard:** `nomic-embed-text v1.5` (768-dim, Cosine) is the default for all retrieval corpora.
2. **Exception Route:** Documented rationale and migration path required for any deviation.
3. **Decoupled Store:** The standard applies regardless of the underlying vector store (Qdrant, pgvector, etc.).

## Rationale

Consistency in embedding dimensionality and model selection is required for future cross-vertical and cross-layer intelligence orchestration.

## Impact

Standardizes the embedding pipeline. Reduces architectural drift across vertical-specific retrieval implementations.

## Reversibility

Medium; changing the default standard requires re-indexing existing corpora, which is a non-trivial operational cost.

## Review triggers

On the release of significantly superior embedding models or when domain-specific retrieval quality requires a specialized model.
