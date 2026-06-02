---
title: "Academy Platform ADR P-003 — RAG Pipeline"
type: vertical-adr
status: locked
version: v1.0.1
canon_version: v1.0
last_updated: 2026-06-02
locked_date: 2026-06-02
owner: Anand Ganesan (Founder & MD)
co_authors:
  - Mano (CTO — co-author per Platform-Architecture-ADR §4.3)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - ctopod
parent_document: "[[Platform-Architecture-ADR-v1.0]]"
related:
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[Step-3.0-Platform-Recon-2026-06-01]]"
vault_path: "Quintuple-KB/03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P003-RAG-Pipeline-v1.0.md"
tags: [vertical-adr, academy-platform, rag-pipeline, chunking, hybrid-retrieval, abstention, sub-adr, locked]
---

# Academy Platform ADR P-003 — RAG Pipeline

> **Sub-ADR under** [[Platform-Architecture-ADR-v1.0]] (umbrella). Governs the RAG pipeline
> internals for the MindFleet Academy Intelligent Tutor: chunking strategy, hybrid retrieval
> mechanics, reranking disposition, and abstention thresholds.
> Status: **DRAFT — awaiting Mano co-review + Founder approval.**
>
> **Authority:** Platform-Architecture-ADR §4.3 — sub-ADRs under the umbrella are
> co-authored by Mano (CTO); approved by Founder.
>
> **Closes:**
> - [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] §Scope: "Chunking
>   parameters, overlap ratios, embedding configuration — governed by a future P-003 RAG
>   Pipeline ADR" and "Retrieval mechanics (hybrid search, reranking) — P-003"
> - [[Academy-Platform-Tutor-Architecture-v1.0]] §4.2: abstention threshold deferral
>   ("Exact threshold values: configurable, RAGAS-calibrated, over-abstention-biased —
>   governed by P-003")
> - [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] §Scope: "RAG retrieval pipeline
>   internals (chunking strategy, hybrid retrieval mechanics, reranking) — to be governed
>   by a future P-003 RAG Pipeline ADR"

---

## Intent

Formally ratify the RAG pipeline decisions for the Academy Tutor (C3 corpus, Layer A) such that:

1. **Chunking is heading-aware and citation-faithful** — every chunk carries the metadata lineage (chapter_id + section_heading + source_path) that the Tutor's citation contract (Tutor-Architecture §4.1, AGF Rule 5) requires.
2. **Retrieval is hybrid** — dense semantic + sparse exact-term; the Academy curriculum is regulation-heavy and acronym-rich; pure-dense retrieval has demonstrably poor recall on exact regulatory references ("DPDPA Section 8", "RF-004", "EU AI Act Article 52").
3. **Abstention thresholds are configurable and empirically calibrated** — not hardcoded; not guessed; driven by the RAGAS golden Q&A set; biased toward over-abstention in line with the Tutor's strict quality contract.
4. **The pipeline build remains v1-simple** — no reranker in v1; latency and portability costs not justified at this stage; clear revisit trigger specified.
5. **All decisions are inheritance-consistent** — nomic-embed-text v1.5 (P-001), pgvector HNSW cosine (P-002), `agent_scope: tutor` gate (Corpus-Boundary), abstention contract (Tutor-Architecture §4.2).

---

## Scope

**This ADR governs:**
- Chunking strategy, chunk size parameters, overlap, and chunk metadata schema for the C3 Academy Tutor RAG corpus
- Scaffolding-exclusion rules within admitted documents (exact match to Corpus-Boundary §6 step 5)
- Hybrid retrieval architecture: dense vector path + sparse full-text path + fusion algorithm
- Reranking decision for v1 and the revisit trigger for v2
- Abstention threshold parameters, initial values, calibration method, and bias rationale
- Query-time embedding model affirmation (consistency with index-build embedding)

**This ADR does NOT govern:**
- The `agent_scope` gate enforcing corpus membership — governed by [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]
- Which documents are indexed — Corpus-Boundary §6 steps 1–4 govern enumeration, parsing, and `agent_scope` filtering; P-003 picks up at step 5 (chunking)
- Embedding model selection — governed by [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]; this ADR affirms, does not re-decide
- Vector store technology (pgvector HNSW) — governed by [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]
- Inference model and AI gateway — [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]
- The assessment engine's delivery content access path — separate engineering concern; to be governed in a future assessment-engine specification (not P-003; see §Forward References)

---

## Context

### Inherited Constraints

P-003 operates within a fixed constraint envelope established by prior locked ADRs and architecture docs. These are not decisions of P-003; they are the governing context within which P-003 decides.

| Constraint | Source | Operative clause |
|---|---|---|
| Embedding model: nomic-embed-text v1.5, 768-dim, cosine, self-hosted Mac Mini Pro | P-001 (locked); AI-ML-Infra §2.1 | "The binding embedding for all MFQ Qdrant collections" — adopted for Academy pgvector corpus by Founder commission (P-001 NOTE-A). Query embedding MUST match index embedding. |
| Vector store: pgvector HNSW cosine, 768-dim, Supabase Postgres India region; tenant_id + RLS | P-002 (locked) | "pgvector with HNSW index, cosine distance metric, 768 dimensions" — matches nomic-embed-text v1.5 output exactly. |
| Corpus gate: `agent_scope: tutor` fail-closed; physical exclusion at index-build (not query-time) | Corpus-Boundary (locked); VMA §8.2; CAS §9 RF-004 | "INDEX IF: agent_scope == 'tutor'; EXCLUDE IF: agent_scope is absent (fail-safe)." Pipeline steps 1–4 enforce this before chunking. |
| Scaffolding exclusion within admitted docs (maintenance notes, CHANGELOG sections, Canonical-Status blockquotes) | Corpus-Boundary §6 step 5 (locked) | "Heading-aware chunker; parameters governed by P-003. The chunker MUST skip the following scaffolding content…" P-003 ratifies these parameters and matches the exclusion rule verbatim. |
| Abstention contract: STRICT; 5 conditions; AGF Rule 1 audit log write failure = Hard Stop | Tutor-Architecture §4.2 (living) | Thresholds driving Stage 2 Approve are defined here (D-d). The abstention-as-lesson framing is user-facing philosophy; the threshold parameters are the engineering lever. |
| Citation lineage: every non-trivial claim attributed to source chunk (AGF Rule 5) | Tutor-Architecture §4.1; AGF | Chunk metadata schema must support full citation lineage: chapter_id + section_heading + source_path. This IS the citation source; no other attribution path exists. |
| v1 read-only Tutor (Hands = AUDIT LOGGING ONLY); agentic capability requires separate ADR | Tutor-Architecture §3.2 (living) | Pipeline decisions are Stage 2 (Approve) and Stage 3 (Execute) only. No write-back loop in v1. |
| Future reranker, if added, MUST honour P-001 portability/residency rules | P-001 (locked) | All model calls through LiteLLM; in-region inference (Mumbai ap-south-1); no prompt logging/training. |

### Why RAG Pipeline Decisions Require a Standalone ADR

Tutor-Architecture §4.2 deferred threshold values because they depend on empirical calibration against a RAGAS golden set that did not exist at authoring time. Corpus-Boundary §6 step 5 explicitly delegated chunking parameters here. P-002 excluded retrieval mechanics from its scope. These are coupled decisions: chunking choice affects retrieval quality; retrieval affects abstention decisions; abstention thresholds feed back into RAGAS calibration. They cannot be ratified piecemeal without creating cross-document inconsistency risks.

---

## Decision

### D-a: Chunking — Heading-Aware Semantic Chunking

**Decision:** The corpus chunker MUST implement heading-aware semantic chunking. Each chunk corresponds to a coherent curriculum section or sub-section as delimited by the markdown heading hierarchy (H1, H2, H3). Chunks do not span heading boundaries arbitrarily.

**Chunk size parameters (initial values; configurable; RAGAS-tunable):**

| Parameter | Initial value | Rationale |
|---|---|---|
| Max token cap | 512 tokens | Upper bound; long sections split at paragraph/sentence boundary within the cap |
| Target chunk size range | 256–512 tokens | Calibrated from P-002 architecture analysis; semantically coherent for curriculum content at this range |
| Overlap | 10–20% of chunk size | Preserves cross-boundary context; prevents abrupt truncation of multi-sentence arguments |

These are initial values, not hardcoded constants. They live in externalised chunker configuration (tunable without redeploy). The RAGAS calibration cycle (Stage 5 Learn) may revise them; any revision is recorded in this document's CHANGELOG.

**Chunk metadata schema (mandatory per chunk):**

| Field | Value | Purpose |
|---|---|---|
| `chapter_id` | CAS-assigned chapter identifier (e.g., `T1-C03`) | Primary grouping; enables chapter-level citation |
| `section_heading` | Verbatim H2 or H3 heading text of the chunk's parent section | Section-level attribution in student-facing citation |
| `source_path` | Vault-relative file path of the source document | Full citation lineage; matches Tutor-Architecture §4.1 citation contract |
| `tenant_id` | Institution identifier | P-002 multi-tenancy isolation |
| `agent_scope` | `tutor` (inherited from document frontmatter; confirmed at ingest) | Audit trace; confirms corpus boundary enforcement at chunk level |

This schema IS the citation-lineage source that the Tutor attributes per AGF Rule 5. Every student-facing citation maps to these three fields: chapter_id + section_heading + source_path. No other attribution path exists in v1.

**Scaffolding exclusion (exact match to Corpus-Boundary §6 step 5):**

The chunker MUST skip the following scaffolding content within an otherwise-admitted document:

- **Maintenance notes** — `> **Maintenance note:**` and `> **Note:**` blockquotes flagged as non-teaching content
- **CHANGELOG sections** — the final CHANGELOG table present in every CAS-compliant document
- **Canonical-Status blockquotes** — the preamble blockquote in CAS-compliant docs carrying `status`, `version`, and authoring notes

These sections are vault-governance overhead, not curriculum content. Including them produces semantic noise that degrades retrieval quality: a student asking about a substantive topic may retrieve a CHANGELOG entry or a status note — neither of which constitutes a grounded curriculum response. The exclusion is without exception.

> **Consistency invariant:** This exclusion rule is verbatim-equivalent to Corpus-Boundary §6 step 5. If the scaffolding exclusion rule changes in future, BOTH documents must be amended simultaneously in the same Cowork packet. Single-document amendment constitutes a consistency violation.

---

### D-b: Retrieval — Hybrid Dense + Sparse

**Decision:** The Academy Tutor retrieval pipeline implements hybrid retrieval: dense semantic retrieval over the pgvector HNSW index, fused with sparse full-text retrieval (BM25-style) over the same Postgres instance.

**Pipeline:**

```
Student query
  ↓
  embed with nomic-embed-text v1.5 (same model as index — D-e)
  ↓
  ├── Dense path:  pgvector HNSW cosine similarity → top-k dense candidates
  └── Sparse path: Postgres full-text search (tsvector / BM25-style) → top-k sparse candidates
  ↓
  Reciprocal Rank Fusion (RRF) → fused ranked list
  ↓
  top-k results → Stage 2 Approve (abstention threshold check — D-d)
```

**Key parameters (initial values; configurable; RAGAS-tunable):**

| Parameter | Initial value | Notes |
|---|---|---|
| top-k per retrieval path (pre-fusion) | 8 | Symmetric across dense and sparse paths; post-fusion list may be trimmed to fewer |
| Fusion algorithm | Reciprocal Rank Fusion (RRF) | Parameter-free; robust to score-scale differences between cosine similarity and BM25 scores |

**Why hybrid:** The Academy curriculum is regulation-heavy and acronym-dense. References such as "DPDPA Section 8(2)(b)", "RF-004", "EU AI Act Article 52", "nomic-embed-text v1.5", and framework codes ("P2", "Stage 3", "T1-C03") are exact-term references that dense embedding retrieval handles poorly — semantically similar query vectors may not rank the exact-term chunk highly enough. BM25 full-text retrieval excels on these terms. Hybrid with RRF fusion wins on both semantic and exact-term recall. A pure-dense retrieval path would produce silent recall failures on the curriculum's highest-precision content (regulatory citations), with no observable signal that the failure had occurred.

**Infrastructure note:** The Postgres full-text path requires a `tsvector` column and a GIN index on the pgvector table. This is native Postgres functionality; no additional infrastructure beyond the P-002-decided Supabase Postgres instance is required. The engineering cost is incremental upsert updating both the HNSW and GIN indexes (see Consequences).

**Query embedding:** nomic-embed-text v1.5, 768-dim, cosine — consistent with the index (see D-e). This is a non-negotiable pipeline invariant; embedding inconsistency between query and index is a critical retrieval failure mode.

---

### D-c: Reranking — Deferred to v2

**Decision:** v1 does not include a reranker. The pipeline is: hybrid retrieve → RRF fusion → top-k → Stage 2 Approve. No cross-encoder or bi-encoder reranking step is inserted between retrieval and the grounding gate.

**Revisit trigger:** If the RAGAS context-precision metric falls below the Phase 1 release threshold after calibration on the golden Q&A set, reranking is the first remediation lever. This constitutes a v2 pipeline change requiring either a new amendment to this ADR or a dedicated sub-ADR.

**v2 candidate:** Cohere Rerank or a local cross-encoder model. Any reranker introduced in v2 MUST honour P-001 portability/residency rules: all model calls through LiteLLM gateway; in-region inference (Mumbai ap-south-1); no prompt logging or training on student query data; DPA coverage required before first student query flows.

**Rationale for deferral:** Three compounding costs not justified before validating the baseline:

1. **Latency** — a cross-encoder reranker adds a synchronous inference call in the critical path of a per-turn student interaction; latency budget is a Phase 1 UX constraint.
2. **Extra model dependency** — introduces a second managed model (Cohere API or self-hosted cross-encoder) with its own DPA, portability compliance, and operational overhead.
3. **Premature optimisation** — hybrid + RRF is a meaningfully stronger baseline than pure-dense retrieval; adding reranking before validating whether the baseline suffices is architectural complexity without empirical justification.

The revisit trigger is empirical and specific. The RAGAS calibration cycle will either validate the baseline (no reranker needed) or fire the trigger (reranker added via the governed amendment path). This is not a permanent deferral; it is a principled first-pass decision with a defined re-evaluation gate.

---

### D-d: Abstention Thresholds — Configurable, RAGAS-Calibrated, Over-Abstention-Biased

**Decision:** The threshold parameters driving Tutor-Architecture §4.2 abstention are configurable, empirically calibrated against the RAGAS golden Q&A set, and initially biased toward over-abstention.

> **This decision CLOSES the Tutor-Architecture §4.2 deferral.** Tutor-Architecture §4.2 verbatim: "Exact threshold values: configurable, RAGAS-calibrated, over-abstention-biased — governed by P-003." P-003 is that governing document.

**Threshold parameters:**

| Parameter | Initial value | Role |
|---|---|---|
| `similarity_score_floor` | 0.70 | Per-chunk cosine similarity floor; a retrieved chunk with score below this threshold does not count toward grounding sufficiency, regardless of its rank in the fused list |
| `min_chunk_count` | 2 | Minimum number of chunks meeting `similarity_score_floor` required to approve a response; if fewer qualify, the Stage 2 gate abstains |
| `min_aggregate_relevance` | *Not set in v1* | Optional aggregate relevance signal across qualifying chunks; activatable via config without code change if RAGAS calibration indicates benefit |

These parameters live in externalised configuration — not embedded in application code. They are adjustable without redeploy. The values above are conservative initial placeholders; they are not the calibrated operating values, which depend on the RAGAS golden Q&A set (see §Forward References).

**Calibration method (to be executed before Phase 1 launch):**

1. Assemble the RAGAS golden Q&A set (hard dependency — see §Forward References).
2. Run RAGAS evaluation metrics: faithfulness, answer relevance, context precision, context recall on the golden set.
3. Tune `similarity_score_floor` and `min_chunk_count` on the golden set, minimising faithfulness failures (hallucinations) while monitoring over-abstention rate (proportion of in-curriculum queries that abstain incorrectly).
4. Record the calibrated values as an amendment row in this CHANGELOG. Update the Stage 5 Learn RAGAS pipeline configuration.
5. Re-calibrate on each curriculum update that materially extends or changes the topic coverage.

**Over-abstention bias rationale:** Tutor-Architecture §4.2 establishes: a false "not in the curriculum" is far safer than a hallucination. The abstention-as-lesson framing (Tutor-Architecture §4.2) means a correct abstention is a pedagogically valid response — "this is outside the curriculum I am authorised to teach" is an honest, bounded answer. Initial conservative values (0.70 floor, 2-chunk minimum) will produce some false abstentions on borderline queries during early operation. This is the intended initial state. As RAGAS calibration matures and the golden set grows, the floor may be selectively relaxed for specific topic domains. The bias direction — over-abstention over hallucination — is a permanent design principle of the Tutor's quality contract, not a temporary compromise.

---

### D-e: Embedding Consistency Affirmation

**Decision (affirmation, not new decision):** Query-time embedding and index-build embedding are both nomic-embed-text v1.5, 768-dim, cosine distance. P-003 records this as the pipeline-layer enforcement point; the decision was made in P-001.

Any change to the embedding model requires simultaneous amendment to BOTH the index build pipeline AND the query pipeline, preceded by a full index rebuild, and governed by a P-001 amendment. Partial changes (query model updated without index rebuild, or vice versa) are a critical failure mode — cosine similarity becomes semantically meaningless across mismatched embedding spaces.

---

## Rationale

**D-a heading-aware chunking:** Preserves citation lineage. A fixed-size chunker that splits mid-section produces chunks that span heading boundaries — the resulting `section_heading` metadata either misattributes the content or requires heuristic post-processing. Heading-aware chunking guarantees that every chunk's section_heading metadata is accurate and complete, making AGF Rule 5 citation mechanical rather than heuristic. The 256–512 token range is calibrated to curriculum section lengths; most H2/H3 subsections fall within this range naturally.

**D-b hybrid retrieval:** The curriculum's regulation-heavy, acronym-dense content creates a retrieval asymmetry: dense semantic retrieval excels on concept-level queries ("explain data sovereignty"), while sparse BM25 retrieval excels on exact-term queries ("DPDPA Section 8(2)(b)"). A hybrid pipeline captures both modes. Implementing BM25 via Postgres FTS on the same Supabase instance requires no additional infrastructure. The engineering cost (GIN index maintenance on upsert) is bounded and predictable.

**D-c reranking deferral:** The cost-benefit for reranking inflects with corpus size and query volume. v1 RAGAS calibration will reveal whether hybrid + RRF is sufficient. Starting without a reranker keeps the pipeline testable at known complexity; adding one via the governed revisit trigger is a bounded scope change. Deciding to add a reranker before empirical evidence that the baseline is insufficient would be premature architectural complexity.

**D-d configurable thresholds:** Hardcoded thresholds are guesses. The RAGAS golden Q&A set is the only empirical basis for threshold calibration. Config externalisation costs nothing and preserves the calibration capability indefinitely. The over-abstention bias is architecturally consistent with the Tutor's quality-first design: the abstention-as-lesson response is a valid pedagogical outcome, not a system failure.

**D-e embedding consistency:** Embedding inconsistency is a category-error failure — cosine similarity scores between query and index vectors become semantically meaningless when the embedding models differ. The affirmation is recorded here to make the invariant explicit at the pipeline level, not just implicit in P-001's model selection.

---

## Consequences

**Positive:**
- Faithful per-chunk citation lineage makes AGF Rule 5 compliance mechanical, not heuristic
- Hybrid retrieval improves exact-term recall on regulatory references without adding new infrastructure
- Empirically calibrated, config-externalised thresholds make abstention decisions tunable and auditable over time
- v1 simplicity (no reranker) gives the team a testable baseline before adding complexity
- Embedding consistency affirmation prevents a class of subtle, hard-to-diagnose retrieval failures

**Negative / risks:**
- Hybrid retrieval adds FTS index maintenance: `tsvector` column + GIN index on the pgvector table; incremental upsert must update both HNSW and GIN indexes — marginal operational overhead on index builds
- D-d threshold calibration is blocked on the RAGAS golden Q&A set existing (see §Forward References) — initial values (0.70, 2) are conservative placeholders; the Tutor will over-abstain in early operation until calibration completes
- Deferring the reranker may leave context-precision gaps for complex multi-hop queries; the RAGAS revisit trigger is the safety valve but adds latency to the detection cycle
- Heading-aware chunking with scaffolding exclusion requires a non-trivial chunker implementation compared to naive fixed-size chunking; complexity is justified on citation-lineage grounds but is an engineering cost

---

## Alternatives Considered

| Alternative | Decision | Reason rejected |
|---|---|---|
| Dense-only retrieval (pgvector cosine, no BM25) | Rejected | Poor recall on exact regulatory references ("DPDPA Section 8", "RF-004", "EU AI Act Article 52"); silent precision failures on the curriculum's highest-stakes content with no observable failure signal |
| Fixed-size chunking (512-token sliding window, no heading awareness) | Rejected | Fractures citation lineage; chunks spanning heading boundaries cannot be reliably attributed to a specific section; AGF Rule 5 compliance becomes heuristic and potentially incorrect |
| Reranker in v1 (Cohere Rerank or cross-encoder) | Deferred to v2 | Latency, extra model dependency, and portability/residency cost not justified before validating hybrid baseline via RAGAS calibration; revisit trigger specified |
| Hardcoded abstention thresholds | Rejected | Un-tunable; values would be guesses without the RAGAS golden set; config externalisation costs nothing and preserves empirical calibration capability |
| Weighted score fusion (instead of RRF) | Not adopted for v1 | RRF is parameter-free and robust across score-scale differences between cosine similarity and BM25; weighted fusion requires empirical weight calibration — an additional RAGAS cycle without clear benefit over RRF in v1 |
| BM25 via a separate search engine (Elasticsearch / OpenSearch) | Rejected | Postgres FTS is native to the P-002-decided Supabase Postgres instance; no second datastore needed; the Blueprint's Phase 1 "no second datastore" constraint (Blueprint D9) supports this |

---

## Forward References and Dependencies

### FLAG: RAGAS Golden Q&A Set — Hard Dependency

**Status: NOT YET AUTHORED. Blocks D-d threshold finalisation AND Phase 1 release gate.**

The RAGAS golden Q&A set is a hard dependency for two distinct pipeline functions:

1. **D-d threshold calibration** — `similarity_score_floor` (0.70) and `min_chunk_count` (2) are conservative placeholders. They cannot be finalised without running RAGAS faithfulness, context-precision, and context-recall metrics on a representative golden set of curriculum question-answer-source_chunk triples.
2. **Phase 1 release gate** — Tutor-Architecture §6 Learn stage specifies the RAGAS eval pipeline on the golden Q&A set as the offline CI gate for Phase 1 deployment approval. The gate cannot run without the golden set. No golden set = no calibrated thresholds = no release gate = Phase 1 blocked.

**Schema requirement:** A RAGAS golden set entry is not merely a question. Each entry must include: (i) the question, (ii) the expected ground-truth answer, and (iii) the ground-truth source chunk(s). This is a specific authoring schema distinct from a generic question bank.

**Possible source:** The existing 810-question assessment bank referenced in P-002. **TBD — Founder confirmation required.** The assessment bank may serve a different purpose (student-facing assessment delivery); whether its entries conform to the RAGAS golden set schema (ground-truth answer + source chunk triples) requires Founder determination before this source can be adopted or ruled out.

**Required action:** Author the RAGAS golden Q&A set as a separate deliverable. Classify as a Phase 1 launch gate. Separate Cowork packet.

### Reranking v2 — Future Amendment or Sub-ADR

If the RAGAS revisit trigger fires (context-precision below Phase 1 release threshold after calibration), a v2 reranker is added. Required governance: amendment to this ADR or a new amendment-ADR specifying model choice, P-001 portability/residency compliance evidence, latency budget, and DPA coverage for any external API.

### Assessment Engine Access Path — Future Spec

[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] §Two-Consumer Split mandates a separate non-RAG access path for delivery/apparatus content (answer keys, rubrics, trainer notes). This path is explicitly out of scope for P-003. It will be governed in a future assessment-engine specification.

---

## Canon Inheritance

| Claim | Source | Trace status |
|---|---|---|
| D-a: Heading-aware chunker; parameters governed by P-003 | Corpus-Boundary §6 step 5 (locked) | ✅ VERIFIED — Corpus-Boundary §6 step 5 verbatim: "Chunk admitted files — heading-aware chunker; parameters governed by P-003." This ADR is the formal ratification of those parameters. |
| D-a: Scaffolding exclusions — maintenance notes, CHANGELOG sections, Canonical-Status blockquotes | Corpus-Boundary §6 step 5 (locked) | ✅ VERIFIED — Corpus-Boundary §6 step 5 verbatim exact match. This ADR MATCHES, does not contradict, Corpus-Boundary. Consistency invariant recorded in D-a. |
| D-a: Chunk size 256–512 tokens, 10–20% overlap (initial values) | P-002 Architecture diagram | ✅ VERIFIED — P-002 Architecture section specifies "256–512 tokens, 10–20% overlap" as the chunking parameter baseline. P-003 adopts these as initial configurable values. |
| D-a: Chunk metadata schema (chapter_id + section_heading + source_path) = citation-lineage source | Tutor-Architecture §4.1 (living); AGF Rule 5 | ✅ VERIFIED — Tutor-Architecture §4.1: citation lineage metadata = chapter_id + section_heading + source_path. AGF Rule 5: "Source citation for every non-trivial claim." D-a metadata schema closes this requirement. |
| D-b: Dense retrieval path — pgvector HNSW cosine, 768-dim | P-002 (locked) | ✅ VERIFIED — P-002 Decision: "pgvector with HNSW index, cosine distance metric, 768 dimensions." D-b affirms the dense path is over the P-002-decided index; no new vector store decision is made here. |
| D-b: Sparse retrieval path — Postgres full-text (BM25-style tsvector) in same Postgres instance | P-002 (locked); Blueprint D9 | ✅ VERIFIED — P-002 specifies pgvector inside Supabase Postgres. Postgres full-text search (tsvector / GIN index) is native Postgres functionality; no second datastore required. Blueprint D9 Phase 1 "no second datastore" constraint is satisfied. P-002 does not prohibit Postgres FTS on the same instance. |
| D-b: Query embedding = nomic-embed-text v1.5 (must match index embedding) | P-001 (locked); AI-ML-Infra §2.1; Corpus-Boundary §6 step 6 (locked) | ✅ VERIFIED — P-001 NOTE-A: Academy corpus adopts nomic-embed-text v1.5 by Founder commission. AI-ML-Infra §2.1: "nomic-embed-text v1.5 — 768 dimensions, Cosine distance, 8192-token context, local inference on Mac Mini Pro." Corpus-Boundary §6 step 6: "Embed and upsert — nomic-embed-text v1.5 (local, 768-dim, cosine)." |
| D-c: Future reranker MUST honour P-001 portability/residency rules | P-001 (locked) | ✅ VERIFIED — P-001: all model calls through LiteLLM; in-region inference (Mumbai ap-south-1); no prompt logging/training on student query data. These constraints bind any model added to the inference pipeline, including a future reranker. |
| D-d: Closes Tutor-Architecture §4.2 abstention threshold deferral | Tutor-Architecture §4.2 (living) | ✅ VERIFIED — Tutor-Architecture §4.2 verbatim: "Exact threshold values: configurable, RAGAS-calibrated, over-abstention-biased — governed by P-003." D-d provides those parameters (similarity_score_floor 0.70, min_chunk_count 2, optional min_aggregate_relevance), closing the deferral explicitly. |
| D-d: Threshold parameters drive Stage 2 Approve (per-turn grounding quality gate) | Tutor-Architecture §3.3 Stage 2 (living) | ✅ VERIFIED — Tutor-Architecture §3.3 Stage 2: "Approved if grounding meets the quality threshold (P-003-defined); abstain if insufficient — response withheld before generation begins." P-003 is the ratifying document for those thresholds. |
| D-d: RAGAS eval pipeline = Stage 5 Learn implementation and Phase 1 release gate | Tutor-Architecture §6 Learn (living); P-002 | ✅ VERIFIED — Tutor-Architecture §6: "RAGAS eval pipeline on golden Q&A set (offline CI gate; P-002 Phase 1 release gate)." RAGAS golden set is a hard dependency for both D-d calibration and the Phase 1 gate. |
| D-e: Embedding affirmation — query and index both nomic-embed-text v1.5, 768-dim, cosine; change requires simultaneous index rebuild | P-001 (locked); Corpus-Boundary §6 step 6 (locked) | ✅ VERIFIED — P-001 and Corpus-Boundary §6 step 6 establish nomic-embed-text v1.5 for the index. D-e records the query-side enforcement point and the change protocol. |
| C3 corpus (Academy Tutor RAG) = Layer A, pgvector; orthogonal to C1 (fine-tuning) and C2 (Qdrant LTM); extended by Corpus-Boundary and P-002; Q-3 queued to enumerate C3 in AI-ML-Infra §3.4 | Corpus-Boundary §Architecture (locked); P-002 (locked); AI-ML-Infra §3.4 | ✅ VERIFIED — Corpus-Boundary §Architecture: "C3: Academy Tutor RAG corpus, Layer A, pgvector, agent_scope: tutor gate." AI-ML-Infra §3.4 currently enumerates C1 + C2 only; C3 extended by Corpus-Boundary and P-002; Q-3 queued amendment will formalise. |
| P-003 is a sub-ADR under Platform-Architecture-ADR-v1.0, co-authored by Mano (CTO) per §4.3 | Platform-Architecture-ADR §4.3 (by P-001/P-002 precedent) | ✅ VERIFIED by precedent — P-001 and P-002 both carry `parent_document: [[Platform-Architecture-ADR-v1.0]]` and the §4.3 co-author clause. P-003 follows the established pattern. |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-06-02 | **Locked.** Claude gate-review pass — D-a chunker scaffolding-exclusion consistency-invariant with Corpus-Boundary §6 confirmed; D-b hybrid dense+sparse + RRF fusion spec build-ready; D-c reranking deferral with empirical revisit trigger; D-d closes Tutor-Architecture §4.2 deferral (similarity_score_floor 0.70 / min_chunk_count 2 = conservative PLACEHOLDERS pending RAGAS calibration); D-e embedding consistency invariant. RAGAS golden Q&A set FLAGGED as a Phase-1 launch-gate dependency (blocks threshold finalisation + release gate; 810-bank conformance TBD — Founder determination pending). Founder solo-approved 2026-06-02; Mano co-review deferred — solo-approval operating reality; logged per COP. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-02 | Initial draft. Closes pipeline-mechanics deferrals from Corpus-Boundary §Scope, Tutor-Architecture §4.2, and P-002 §Scope. Documents: D-a heading-aware semantic chunking (256–512 tokens, 10–20% overlap initial; chunk metadata schema chapter_id + section_heading + source_path; scaffolding exclusion verbatim-equivalent to Corpus-Boundary §6 step 5); D-b hybrid dense+sparse retrieval (pgvector HNSW cosine + Postgres BM25 FTS, RRF fusion, top-k 8 initial; no second infrastructure required); D-c reranking deferred to v2 (RAGAS context-precision revisit trigger; v2 candidate Cohere Rerank / cross-encoder; P-001 portability rule binds); D-d configurable RAGAS-calibrated over-abstention-biased abstention thresholds (similarity_score_floor 0.70 initial, min_chunk_count 2 initial, optional min_aggregate_relevance; closes Tutor-Architecture §4.2 deferral); D-e embedding consistency affirmation (nomic-embed-text v1.5, query = index). Canon Inheritance: 12 claims traced, all VERIFIED. Forward refs: RAGAS golden Q&A set (FLAG: hard dependency, Phase 1 gate, 810-question bank as possible source TBD Founder confirm); reranking v2 amendment; assessment engine spec. Status: draft — awaiting Mano co-review + Founder approval. | Anand Ganesan (Founder & MD) |
