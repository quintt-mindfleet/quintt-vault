---
title: "Academy Platform ADR P-002 — Vector Store for Academy Tutor RAG Corpus"
type: vertical-adr
status: locked
version: v1.0.1
canon_version: v1.0
last_updated: 2026-06-01
locked_date: 2026-06-01
owner: Anand Ganesan (Founder & MD)
co_authors:
  - Mano (CTO — co-author per Platform-Architecture-ADR §4.3)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[academy-platform-research-report-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P002-Vector-Store-v1.0.md
tags: [vertical-adr, academy-platform, vector-store, pgvector, qdrant, rag-corpus, corpus-boundary, sub-adr, locked]
persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform ADR P-002 — Vector Store for Academy Tutor RAG Corpus

> **Sub-ADR under** [[Platform-Architecture-ADR-v1.0]] (umbrella). Governs the vector store
> technology for the Academy Intelligent Tutor's RAG corpus, the corpus boundary (what may
> be indexed), and the coexistence model with existing Qdrant infrastructure. Status:
> **DRAFT — awaiting Mano co-review + Founder approval.**
>
> **Authority:** Platform-Architecture-ADR §4.3 — sub-ADRs under the umbrella are
> co-authored by Mano (CTO); approved by Founder.

---

## Intent

1. **Select the vector store** for the Academy Tutor's RAG corpus (the teaching-content retrieval layer) consistent with the Blueprint's Phase 1 "no second datastore" constraint.
2. **Define the corpus boundary** — what documents may be indexed vs. what is excluded — as a hard governance constraint enforced at index-build time via the `agent_scope` frontmatter field (VMA §8.2).
3. **Preserve Qdrant infrastructure integrity** — the decision explicitly does not alter Qdrant's role for MFQ persona LTM/STM/audit collections; the two vector corpora coexist with zero shared state.
4. **Establish the Phase 2 upgrade path** so that multi-college deployment does not require a vector-layer architectural re-decision.

---

## Scope

**This ADR governs:**
- The vector store technology for the Academy Tutor RAG corpus (Phase 1 and Phase 2 upgrade path)
- The corpus boundary: which vault documents may be indexed; which are excluded
- Multi-tenancy isolation at the vector layer
- Coexistence with [[Vector-Memory-Architecture-ADR-v1.0]] Qdrant infrastructure

**This ADR does NOT govern:**
- Qdrant collections for MFQ persona LTM/STM/audit — governed by [[Vector-Memory-Architecture-ADR-v1.0]]; unchanged by this decision
- RAG retrieval pipeline internals (chunking strategy, hybrid retrieval mechanics, reranking) — to be governed by a future P-003 RAG Pipeline ADR
- Inference model and AI gateway — governed by [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]
- Gamification and analytics data stores — separate from RAG vector infrastructure

---

## Context

### Three Vector Corpora (and why they are distinct)

Prior to this ADR, the Quintuple vault describes two vector corpora (AI-ML-Infra §3.4, Layer B only):

1. **Fine-tuning corpus** — for MFQ persona pod fine-tuning (Layer B, internal)
2. **Qdrant LTM retrieval corpus** — for MFQ persona pod long-term memory retrieval (Layer B, internal)

This ADR introduces a **third corpus**: the Academy Tutor RAG corpus (Layer A, student-facing B2C). It is orthogonal to both existing corpora — different consumer (the Tutor, not a persona pod), different content (curriculum-only, not operational data), different store technology (pgvector, not Qdrant), and different access pattern (read-heavy at inference time, not continuous LTM writes).

### The pgvector-vs-Qdrant Question

Vector-Memory-Architecture-ADR §4.4 evaluated and rejected pgvector for MFQ persona LTM/STM/audit. The rejection rationale was specific to that use case: unbounded write-heavy store, long-retention personal data, multi-persona concurrent access, and the architectural concern that mixing persona memory with application data in the same Postgres instance violates separation-of-concerns for the full LTM use case.

**None of that rationale applies to the Academy Tutor RAG corpus:**
- The corpus is bounded: it contains only the teachable canon (curriculum chapters, named frameworks, assessment content) — a fixed-size document set
- Access is read-heavy at inference time; writes occur only at curriculum updates (batch ingestion)
- The corpus is not personal data — it is the teaching content itself
- Running it in the Supabase Postgres instance alongside user/auth/progress data is architecturally appropriate (the raison d'être of pgvector)

The Blueprint §3.1 makes the decision explicit: "Vectors: pgvector inside the same Supabase Postgres (no second datastore in Phase 1)."

### The Corpus Boundary Governance Constraint

The RAG Corpus Boundary is a binding governance constraint (Project Instructions §7, Blueprint D11, Blueprint D2):

> "The platform's tutor grounds ONLY on the teachable canon (curriculum chapters + named frameworks: AI Risk Periodic Table, 8 Pillars, LCM, NIST/EU/DPDPA layers). It must NEVER ground on operational vault docs (HR, Finance, Legal, PMO, personas, or this platform-governance set)."

This constraint exists because:
1. **The product promise is a curriculum tutor** — not a general Quintuple KB assistant. Students are entitled to accurate curriculum answers, not Quintuple's internal operations.
2. **Operational vault documents contain confidential information** — HR, Finance, Legal, PMO, and persona-governance content is Closed IP or Hybrid IP; indexing it in a student-facing RAG corpus is a governance violation.
3. **The platform teaches what it practices** — if the tutor grounds on its own governance documents, it conflates the curriculum and the governance substrate, undermining both.

The VMA §8.2 `agent_scope` field (`tutor | internal-exclude`) is the per-document enforcement mechanism for this boundary.

---

## Decision

| Component | Phase 1 Decision | Phase 2 Upgrade Path |
|---|---|---|
| **Vector store** | pgvector (Supabase Postgres, India region) | Migrate Academy Tutor corpus to Qdrant (isolated collection) if corpus exceeds pgvector HNSW performance threshold (~10M vectors) at multi-college scale |
| **Index type** | HNSW, cosine similarity, 768-dim (consistent with nomic-embed-text v1.5 per P-001) | HNSW (unchanged regardless of store) |
| **Corpus content** | Teachable canon only — curriculum chapters, named frameworks, 810-question assessment bank. EXCLUDED: all operational vault documents | Same boundary; per-college curriculum variants in isolated Supabase schema per tenant |
| **Corpus boundary enforcement** | `agent_scope: tutor` frontmatter gate at index-build time; ingestion pipeline restricted to permitted vault paths | Same gate; CI validation before any re-index |
| **Multi-tenancy isolation** | `tenant_id` column on every vector row + Postgres RLS (Blueprint D10) | Per-college Supabase schema isolation if RLS insufficient at Phase 2 scale |
| **Qdrant** | Unchanged — continues to serve all MFQ persona LTM/STM/audit collections per [[Vector-Memory-Architecture-ADR-v1.0]] | Unchanged; Phase 2 Academy upgrade moves Academy corpus to Qdrant, not persona collections |

---

## Architecture

```
Vault (curriculum content only)
  └── agent_scope: tutor documents + permitted curriculum paths
        │
        ▼ Index-build pipeline (batch, gated)
  Ingestion: markdown parse → heading-aware chunking
        │     (256–512 tokens, 10–20% overlap)
        │
        ▼
  Embedding: nomic-embed-text v1.5 (local, 768-dim)
        │     [per P-001 embedding decision]
        │
        ▼
  pgvector (Supabase Postgres, India region)
        HNSW index · cosine · 768-dim
        tenant_id column + RLS per Blueprint D10
        │
        ▼ At query time
  Hybrid retrieval: Postgres full-text (BM25) + pgvector cosine
        │ → Reranker (Cohere Rerank / cross-encoder)
        │ → Reranked context
        ▼
  P-001 Inference Layer (LiteLLM → Bedrock-Claude)

  ─────────────────────────────────────────────
  MFQ Persona LTM/STM/Audit (UNCHANGED):
    Qdrant collections — per Vector-Memory-ADR §2
    No intersection with Academy Tutor pgvector corpus
    No shared state, no shared queries
```

**Corpus boundary at index-build time (enforcement):**
The ingestion pipeline may ONLY index documents where:
- `agent_scope: tutor` is explicitly set in frontmatter, **OR**
- The document is in the permitted curriculum path (`03_Verticals/02_MindFleet-Academy/`) AND `agent_scope` is absent (absent = `internal-exclude` per VMA §8.2 fail-safe, so this clause covers only documents authored before VMA v1.2 that have not yet been tagged)

The ingestion pipeline is **PROHIBITED** from indexing any document in:
`02_Functions/`, `04_Personas/`, `05_People/`, `07_Operations/`, `03_Verticals/03_MindFleet-Academy-Platform/`, `09_Archive/`, `00_Vault-System/`, `01_Canonical/` (except named canonical frameworks explicitly permitted: AI Risk Periodic Table, 8 Pillars, LCM, NIST/EU/DPDPA layers, if these are separate files in the curriculum vault).

Documents with `agent_scope: internal-exclude` are **physically excluded** — they are not indexed regardless of their path.

---

## Canon Inheritance

| Claim | Source | Trace status |
|---|---|---|
| pgvector in Supabase Postgres (no second datastore in Phase 1) | Blueprint §3.1, §16 | ✅ VERIFIED — "Vectors: pgvector inside the same Supabase Postgres (no second datastore in Phase 1)" — explicit stack specification in the Platform Blueprint |
| HNSW indexing is competitive at curriculum corpus scale | Research Report §B3 | ✅ VERIFIED — "HNSW indexing is competitive under ~10M vectors (your curriculum is far smaller)" |
| Qdrant unchanged for MFQ persona LTM/audit collections | Vector-Memory-ADR §2 | ✅ VERIFIED — Decision: Qdrant + three-tier memory for all MFQ persona pods. P-002 adds an orthogonal corpus; does not touch Qdrant schema or collections. |
| pgvector rejection in Vector-Memory-ADR §4.4 does NOT apply to Academy Tutor RAG | Vector-Memory-ADR §4.4 | ✅ VERIFIED — §4.4 rejected pgvector for "the full persona LTM use case" (unbounded, write-heavy, multi-persona, long-retention). Academy Tutor RAG corpus is bounded, read-heavy, curriculum-only. The rejection rationale is use-case-specific and does not transfer. |
| RAG corpus boundary: teachable canon only; no operational vault docs | Project Instructions §7 (D11), Blueprint D2 | ✅ VERIFIED — Project Instructions §7: "The platform's tutor grounds ONLY on the teachable canon... It must NEVER ground on operational vault docs." Blueprint D2: "Grounded RAG over the full vault" = full curriculum vault. |
| `agent_scope` field enforces corpus boundary per-document at index-build | VMA §8.2 (v1.2) | ✅ VERIFIED — VMA §8.2 adds `agent_scope: [tutor | internal-exclude]`; `absent ⇒ internal-exclude` (fail-safe). Enforcement at index-build per CAS §9 RF-004 + AI-ML-Infra §3.4. |
| tenant_id + RLS on all vector rows | Blueprint D10, §3.2 seam 1 | ✅ VERIFIED — "Multi-tenancy: tenant_id on every table + Postgres RLS enforcing isolation at the DB layer." Vector table included in "every table." |
| Academy Tutor RAG corpus: §3.4 corpus-derivation principle extended to a third orthogonal corpus | AI-ML-Infra §3.4 | ✅ VERIFIED (queued amendment) — §3.4 establishes the principle of frontmatter-driven corpus derivation for MFQ Layer B (fine-tuning corpus + Qdrant LTM retrieval corpus). P-002 EXTENDS this principle to a third, orthogonal corpus (the Academy Tutor RAG corpus, Layer A, pgvector), which §3.4 does not yet enumerate. A queued amendment to §3.4 will add the Academy Tutor corpus explicitly. See NOTE-A below. |

### NOTE-A — AI-ML-Infra §3.4 Queued Amendment (FIX-4)

AI-ML-Infra §3.4 establishes the corpus-derivation principle for MFQ Layer B: a fine-tuning corpus and a Qdrant LTM retrieval corpus, both frontmatter-driven and scope-bounded. P-002 extends this principle to a third corpus — the Academy Tutor RAG corpus (Layer A, pgvector, curriculum-only) — which §3.4 does not yet enumerate. **Queued amendment:** AI-ML-Infra §3.4 should be updated to name the Academy Tutor corpus as a third distinct corpus with explicit scope boundary (Layer A, curriculum-only, pgvector, `agent_scope: tutor` gate) and a cross-reference to this ADR. Delivery: separate Cowork packet; ctopod/Founder action. Flagged — not blocking this ADR.

### NOTE-B — Corpus Boundary Formalisation

The RAG Corpus Boundary declared in Project Instructions §7 (D11) is a governance constraint that is not yet formally documented in a locked canonical vault document. This ADR records it as a binding constraint and the `agent_scope` field (VMA §8.2) is the per-document enforcement mechanism. A dedicated Chapter Authoring Standard amendment or a new Academy Corpus Policy document should formalise the boundary for the build team. Flagged — not blocking this ADR but required before index-build implementation.

---

## Alternatives Considered

**1. Qdrant — new Academy-Tutor collection alongside existing persona LTM collections**
Architecturally viable (Qdrant supports multiple isolated collections). Rejected for Phase 1: Blueprint §3.1 explicitly specifies "no second datastore in Phase 1." Adding Qdrant in Phase 1 violates this constraint and introduces unnecessary operational complexity within the 2–3 week window. Re-evaluate for Phase 2 at multi-college scale.

**2. Weaviate (managed, native hybrid search)**
Research Report §B3: "best native hybrid search, managed from ~$25/mo." Not selected: introduces a third vector service (in addition to existing Qdrant + the proposed pgvector). Overkill for Phase 1 curriculum size. Data residency weaker than Supabase India region at Phase 1 scale. Re-evaluate for Phase 2 if hybrid-search performance becomes the constraint.

**3. Pinecone (managed, zero-ops)**
Research Report §B3: "zero-ops managed, ~$50–70/mo+ at small scale." Not selected: external managed service; data residency weaker than Supabase India region; per-MAU cost structure conflicts with the owned-system thesis at multi-college scale.

**4. Shared Qdrant collection mixing Academy curriculum with persona LTM**
Explicitly rejected. The RAG Corpus Boundary (Project Instructions §7, D11) prohibits mixing curriculum content with operational vault documents. A shared collection would make corpus boundary enforcement impossible at the vector layer. The personas and the Tutor are different consumers of different corpora — sharing the collection is an architectural violation of this boundary.

**5. Separate Postgres instance (not Supabase) for vector isolation**
Not needed at Phase 1 scale. RLS in Supabase Postgres provides sufficient isolation. Supabase India region satisfies data residency requirements. A separate instance adds ops overhead without proportionate benefit.

---

## Consequences

**Positive:**
- No second datastore in Phase 1 (Blueprint D constraint fully satisfied)
- RLS multi-tenancy isolation at DB layer without additional infrastructure
- Data residency: Supabase India region; consistent with DPDPA data minimisation obligations (AIGF §2.2)
- Corpus boundary enforced at index-build time via `agent_scope` field — architectural guarantee, not runtime query filter
- Qdrant persona infrastructure entirely unchanged; zero risk of cross-corpus contamination
- Phase 2 upgrade path defined without architectural rework requirement

**Risks:**
- pgvector HNSW performance degrades beyond ~10M vectors — far above Phase 1 curriculum scale; mitigated by Phase 2 upgrade path decision
- Corpus boundary enforcement is pipeline-level (index-build gate); no runtime enforcement at query time. If the index contains a prohibited document, the boundary is breached silently at query time. Mitigation: CI validation before every re-index; index-build audit log reviewed by Founder
- Supabase India region availability is an external dependency; mitigation: tutor abstains to human escalation queue on unavailability (Blueprint D5)

**Open items (not blocking this ADR):**
- AI-ML-Infra §3.4 amendment to document Academy Tutor as third corpus (ctopod/Founder action)
- RAG Corpus Boundary formalisation in a canonical locked document (Chapter Authoring Standard amendment or new Academy Corpus Policy — ctopod/Founder action)
- Index-build Runbook to be authored in `06_Runbooks/` (specifies `agent_scope` gate, pre-commit checks, blue-green index swap pattern)
- Phase 2 corpus migration path (pgvector → Qdrant at multi-college scale) to be scoped in Phase 2 Engineering Governance

---

## Interfaces

| Interface | Description |
|---|---|
| Ingestion pipeline → Vault curriculum docs | Reads only `agent_scope: tutor` documents from permitted paths; batch process, not real-time |
| Embedding service → pgvector | nomic-embed-text v1.5 (local) → 768-dim vectors → Supabase pgvector HNSW index |
| Hybrid retrieval → P-001 inference | Postgres full-text (BM25) + pgvector cosine → reranker → context passed to LiteLLM generation layer |
| tenant_id column + RLS | Set per-request by application layer (Supabase auth session); RLS enforces isolation transparently at DB layer |
| MFQ persona LTM queries | Route to Qdrant (unchanged per Vector-Memory-ADR); never intersect with pgvector Academy corpus |
| Data lineage per turn | `chunk_ids_retrieved · chunk_paths · rerank_scores` logged to Langfuse + audit substrate (Blueprint §4.3) |

---

## Failure Modes

| Failure | Impact | Mitigation |
|---|---|---|
| pgvector HNSW index corruption | RAG retrieval broken; tutor cannot ground responses | Supabase managed backup restore; Runbook; rebuild from source docs |
| Corpus boundary breach (prohibited document indexed) | Tutor may surface internal operational content to students | Pre-commit `agent_scope` gate in index-build CI; index-build audit log alerts; periodic corpus audit |
| RLS misconfiguration (cross-tenant data exposure) | Student A may retrieve Student B's college curriculum | RLS policy unit tests in CI; separate Supabase projects per college if risk unacceptable at Phase 2 |
| Supabase India region outage | RAG retrieval unavailable; tutor cannot answer | Tutor abstains; students routed to human mentor escalation queue (Blueprint D5) |
| Large curriculum refresh causes index rebuild latency | Stale RAG results during rebuild window | Blue-green index pattern: build new HNSW index in parallel; atomic swap on completion |

---

## Observability

Every retrieval logged per Blueprint §4.3 audit substrate:

`tenant_id · student_id (pseudonymous) · question · retrieved_chunk_ids · retrieved_paths · chunk_texts · vector_scores · rerank_scores · latency_ms · timestamp`

- **Langfuse:** retrieval latency (p50/p95), chunk retrieval hit-rate, abstention rate (when no relevant chunk found)
- **Corpus boundary audit:** index-build logs record every document indexed + `agent_scope` value + source path; Metabase dashboard for Founder review
- **pgvector HNSW stats:** index size, query latency trend — Metabase; alert if p95 query latency exceeds threshold (Phase 2 upgrade trigger)
- **Faithfulness evaluation:** RAGAS-style on golden Q&A set (faithfulness > 0.9, answer relevancy > 0.85, context precision > 0.8) — Phase 1 release gate; automated in CI for Phase 2

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-06-01 | **Locked.** Founder solo-approved 2026-06-01. Claude gate-review passed: FIX-1 PATH 1 — §1.2 scoped to MFQ persona pods (verbatim), Academy Tutor out of scope, Bedrock PERMITTED (not an exception); FIX-2 nomic adopted by Founder commission; FIX-3 Bedrock DPA = Phase-1 Launch Gate; FIX-4 §3.4 corpus-derivation principle extended to third corpus (this ADR) — Canon Inheritance row rephrased, NOTE-A rewritten to "queued amendment" framing. Mano engineering co-review deferred — solo-approval operating reality; logged here per COP. Queued canon follow-ups Q-1..Q-4 recorded in ADR notes; not yet executed. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-02 | Gate-review fix (Step-3.1.B-REVISE): FIX-4 — Canon Inheritance §3.4 row rephrased from "scope gap noted" to "queued amendment: P-002 EXTENDS §3.4's corpus-derivation principle to a third orthogonal corpus." NOTE-A rewritten accordingly (from "scope gap" to "queued amendment" framing; amendment scope defined). Status: draft. | Founder via Cowork (build-governance engine) |
| v1.0 | 2026-06-02 | Initial draft. Establishes pgvector (Supabase Postgres) for Academy Tutor RAG corpus; corpus boundary (teachable canon only, `agent_scope: tutor` gate); Qdrant unchanged for MFQ persona LTM; three-corpus architecture documented. Claim-trace against Blueprint §3.1, Vector-Memory-ADR §2/§4.4, AI-ML-Infra §3.4, Project Instructions §7 (D11), VMA §8.2. Two scope gaps flagged (AI-ML-Infra §3.4, corpus boundary formalisation). Awaiting Mano co-review + Founder approval. | Founder via Cowork (build-governance engine) |
