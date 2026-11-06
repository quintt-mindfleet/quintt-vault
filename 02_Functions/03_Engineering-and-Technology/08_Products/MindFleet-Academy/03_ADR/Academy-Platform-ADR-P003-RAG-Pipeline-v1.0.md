---
title: "Academy Platform ADR P-003 — RAG Pipeline"
doc_type: ADR
id: ADR-P-003
status: Accepted
version: v1.0
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "RAG pipeline: chunking, hybrid retrieval, RRF fusion, reranking position, retrieval/abstention thresholds, RAGAS evaluation gates, golden Q&A set"
related:
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# ADR P-003 — RAG Pipeline
## Status
Accepted (v1.0). Founder-ruled 2026-06-03.
## Context
Chunking parameters, hybrid-retrieval mechanics, RRF fusion, reranking disposition,
abstention thresholds, and RAGAS evaluation gates were explicitly deferred to P-003
across six documents: Tutor-Architecture §Scope + §Forward Refs, ADR P-001 §Scope,
ADR P-002 §Scope, Corpus-Boundary §Scope + pipeline step 5, and SPEC-CR-001 C3
(params flagged "RAGAS-tunable, ADR-P-003"). None of these values were ever locked.

The only chunk-size figure in canon was P-002's illustrative architecture-diagram
range ("256–512 tokens, 10–20% overlap") — a soft suggestion, not a Decision-table
entry. Two locked documents conflict on reranking: P-002's architecture diagram
depicts a Cohere Rerank / cross-encoder in the active retrieval flow; SPEC-CR-001 C3
(newer, more specific contract surface, 2026-06-03) says "Reranking deferred to v2."
RAGAS gates were stated inconsistently across three documents: three dimensions in
P-002 vs. four in Tutor-Architecture; `>` (strict) in P-002 vs. `≥` (non-strict) in
P-001's model-swap gate; build-gate vs. release-gate framing differ. The context-recall
threshold was unset in all documents. SPEC-TU-001 and the Index-build Runbook are
blocked on these parameters. This ADR locks them.
## Decision
### Group A — Chunking

| ID | Decision | Phase-1 Value |
|---|---|---|
| **D-A1** | **Strategy** | Section-anchored, heading-aware. Primary boundary = H2/H3 section. Every chunk carries: `chapter_id` (from frontmatter), `section_heading` (verbatim H2/H3 text), `source_path` (vault-relative), `tenant_id`, `agent_scope: tutor` — the complete C5 chunk shape (SPEC-CR-001). Sections at or under target size stay whole. Oversized sections split into overlapping sub-chunks that each retain the parent section's identity (chapter_id + section_heading unchanged). Chunker skips scaffolding (maintenance-note / `Note:` blockquotes, CHANGELOG sections, Canonical-Status blockquotes) per [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] §Observability step 5. |
| **D-A2** | **Size / overlap / ceiling** | Target **512 tokens** · **15% overlap** (~77 tokens) · hard max **768 tokens**. Bounded by nomic-embed-text v1.5 8192-token ceiling (P-001). **Locked deliberately, not provisionally** — re-embedding requires a full index rebuild; this value is expensive to change post-launch. |

### Group B — Retrieval

| ID | Decision | Phase-1 Value | Phase-2 Path |
|---|---|---|---|
| **D-B1** | **Retrieval params (= abstention thresholds)** | `top_k` per path = **8** · `similarity_floor` = **0.70** · `min_chunk_count` = **2**. These are **LOCKED launch values**, RAGAS-tunable post-launch. The Tutor abstains (Stage 2 Approve gate) when fewer than `min_chunk_count` chunks clear `similarity_floor` after RRF fusion. | RAGAS-tunable; amendment to this ADR required before any change |
| **D-B2** | **RRF fusion** | k = **60** (standard Reciprocal Rank Fusion constant) · **equal dense/sparse weight** Phase-1. | RAGAS-tunable; weighted fusion re-evaluated if one path dominates calibration |
| **D-B3** | **Reranking** | **None in Phase-1 — RRF fusion only.** Formally settles the P-002↔C3 conflict in favour of C3 (the newer, more specific contract surface). `rerank_scores` logged **null** in Phase-1. | Phase-2 candidate: Cohere Rerank / cross-encoder. Trigger: RAGAS context-precision below Phase-1 gate after golden-set calibration. Any reranker MUST honour P-001 portability/residency rules (LiteLLM gateway; in-region inference; DPA coverage). |

### Group C — Evaluation

| ID | Decision | Gate | Notes |
|---|---|---|---|
| **D-C1** | **RAGAS dimensions + thresholds** | faithfulness **≥ 0.90** · answer relevancy **≥ 0.85** · context precision **≥ 0.80** · context recall **≥ 0.80** | Phase-1: gate on **every build** before deploy; failure blocks release. Standardises on `≥` (non-strict, per P-001 model-swap gate). Takes Tutor-Architecture's stricter build-gate framing over P-002's release-only. Adds context-recall threshold (previously unset in all documents). |
| **D-C2** | **Golden Q&A set** | Lives in the **academy-tutor test suite** (CI eval data; canon-derived) | Coverage: all curriculum modules + abstention cases (out-of-scope and apparatus-seeking queries must trigger abstention — correctly handled abstentions are positive RAGAS results). Status: **to-author** (tracked deliverable, AP-045). |

## Rationale
**D-A1 section-anchored chunking:** Makes citations precise — every chunk maps to a
real, named curriculum section. Heading-aware chunking is also the explicit mandate
of Corpus-Boundary §Observability step 5. Fixed-size chunking would fracture citation
lineage: chunks spanning heading boundaries cannot be reliably attributed to a specific
section, making AGF Rule 5 compliance heuristic rather than mechanical.

**D-A2 512/15%/768:** Balances conceptual coherence and retrieval precision for dense
governance prose. 512 tokens keeps most H2/H3 subsections whole; 15% overlap preserves
cross-boundary context; 768-token hard ceiling stays safely under the embedding model's
8192-token context window. Locked because re-embedding is a full rebuild — provisionally
tunable values here would create a false expectation of low-cost adjustment.

**D-B1 retrieval params:** These values come from the C3 contract body in SPEC-CR-001,
where they were flagged RAGAS-tunable; P-003 promotes them to locked launch values.
They serve double duty as both retrieval depth and abstention thresholds, keeping the
Tutor's Stage 2 Approve gate directly coupled to retrieval quality.

**D-B2 RRF k=60:** Standard Reciprocal Rank Fusion constant; parameter-free relative
to the individual path score scales; robust to the cosine-similarity vs. BM25-score
scale mismatch. Equal weights are the correct Phase-1 prior: no empirical evidence
yet for favouring one path over the other.

**D-B3 no Phase-1 reranking:** Reranking adds latency, a second model dependency, and
P-001 portability/residency compliance overhead — none of which is justified before
validating the RRF baseline. C3's "deferred to v2" is the operative ruling; P-002's
diagram depicted a Phase-1 reranker before that ruling. This ADR confirms C3 as the
authoritative position and documents the Phase-2 trigger.

**D-C1 4-dimension build-gate with `≥`:** Four dimensions are required because context
recall (coverage) is the diagnostic for whether the retrieval pipeline is surfacing
relevant content that exists in the corpus — a gap detection signal that is
architecturally distinct from precision (D-C1 context precision). Dropping it would
leave coverage failures invisible. Standardising on `≥` (not `>`) eliminates the P-002
vs. P-001 operator inconsistency. Gating every build (not just release) embodies
Tutor-Architecture's Stage-5 Learn as an active CI practice, not a release checkpoint.
## Supersession note (no edit to P-002)
This ADR supersedes the reranker depiction in ADR P-002's architecture diagram and
Interfaces table for the Phase-1 operative retrieval flow. The operative Phase-1 flow
is RRF-only (this ADR D-B3 + SPEC-CR-001 C3). P-002's reranker reference is preserved
as the documented Phase-2 candidate. P-002 remains locked; no edit to P-002 is made
or required.
## Consequences
- SPEC-CR-001 C3 Mechanism line: parameters promoted from "RAGAS-tunable" defaults to
  locked launch values; RRF k=60 added; reranking conflict resolved → v1.0.6.
- Corpus-Boundary §Observability step 5 forward-ref now resolves to locked values → v1.0.2.
- SPEC-TU-001 unblocked: retrieval behaviour and abstention thresholds can be locked
  against P-003 values.
- Index-build Runbook (`06_Runbooks/`) unblocked: chunking parameters are now available.
- Golden Q&A set becomes a tracked deliverable (AP-045, not-started); it is a Phase-1
  gate dependency for D-C2 RAGAS evaluation.
- P-002 architecture diagram reranker is now formally denoted Phase-2 only; no confusion
  for engineers reading both documents.
## Alternatives considered
**Fixed-size chunking (ignore headings)** — REJECTED. Breaks citation precision; a
chunk spanning heading boundaries cannot be attributed to a specific section; AGF Rule 5
compliance becomes heuristic. Corpus-Boundary mandates heading-aware explicitly.

**256-token chunks** — REJECTED. Governance prose loses conceptual coherence at 256
tokens; individual sentences are retrieved without their explanatory context, degrading
both answer quality and the student's ability to follow citations back to a meaningful
section of curriculum.

**10–20% overlap (P-002 illustrative range)** — NOT adopted as-is. 15% (the midpoint
of P-002's range) is locked as the specific value rather than leaving a range;
implementation-level ambiguity in chunk parameters is a consistency risk when multiple
engineers build against the spec.

**Reranker in Phase-1** — REJECTED. Latency, extra model dependency (Cohere API or
self-hosted cross-encoder), P-001 portability/residency compliance, and DPA overhead
not justified before demonstrating that hybrid + RRF is insufficient. RAGAS context-
precision is the empirical gate; adding a reranker before that evidence exists is
premature complexity.

**3-dimension RAGAS (drop context recall)** — REJECTED. Context recall is the coverage
detection signal — it measures whether the retrieval pipeline surfaces content that
exists in the corpus but is missed by the current retrieval configuration. Dropping it
would make coverage failures invisible until students report them. A four-dimension gate
is the correct engineering floor.

**Strict `>` thresholds (P-002 convention)** — NOT adopted. `≥` is correct: at exactly
the threshold value, the content is of sufficient quality; strict `>` would reject
marginally-passing evaluations without empirical justification. P-001 already used `≥`
for the model-swap gate; standardising on `≥` removes the inconsistency.
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-03 | Accepted. Section-anchored heading-aware chunking, 512 tokens / 15% overlap / max 768 (D-A1/A2); retrieval top_k=8 / similarity_floor=0.70 / min_chunk_count=2 locked launch values (D-B1); RRF k=60 equal-weight (D-B2); no Phase-1 reranking, RRF only, settles P-002↔C3 conflict, Cohere/cross-encoder=Phase-2 candidate (D-B3); RAGAS 4-dimension ≥0.90/0.85/0.80/0.80 build-gate, standardises ≥ (D-C1); golden Q&A set in academy-tutor suite, all-modules + abstention cases, to-author AP-045 (D-C2). Founder-ruled. | Anand Ganesan (Founder & MD) |
