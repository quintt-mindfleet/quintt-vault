---
title: "Cowork Packet — Step 3.1.E: Academy Platform ADR P-003 (RAG Pipeline)"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.E-ADR-P003-RAG-Pipeline.md
tags: [cowork-packet, academy-platform, rag-pipeline, adr, p003, draft]
---

# Cowork Packet — Step 3.1.E: Academy Platform ADR P-003 (RAG Pipeline)

> Authors `Academy-Platform-ADR-P003-RAG-Pipeline-v1.0.md` — the RAG Pipeline ADR that closes
> the pipeline-mechanics deferrals from Tutor-Architecture §4.2, Corpus-Boundary §Scope, and
> P-002 §Scope. Governs chunking, hybrid retrieval, reranking disposition, and abstention
> thresholds for the Academy Tutor (C3 corpus). Founder solo-approved 2026-06-02.
> Status: draft — awaiting Mano co-review + Founder gate-review.

---

## §1 — Scope

| Action | Target |
|---|---|
| Create new file: ADR P-003 | `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P003-RAG-Pipeline-v1.0.md` |
| Self-save cowork packet | `07_Operations/Cowork-Packets/Step-3.1.E-ADR-P003-RAG-Pipeline.md` (this file) |

No files deleted. No files edited (P-003 is a new file; the three deferring docs are locked — the deferrals are resolved by authoring P-003, not by editing the locked docs).

**Approval basis:**
- Founder solo-approved: 2026-06-02
- Mano co-review: DEFERRED — solo-approval operating reality; logged in P-003 CHANGELOG per COP
- Status: draft — gate-review by Founder required before advance to locked

---

## §2 — VERIFY-FIRST Reads (Pre-Authoring)

All five documents read fresh before authoring. Findings that shaped the document:

| Source | Key finding used in P-003 |
|---|---|
| P-001 (locked) | nomic-embed-text v1.5, 768-dim, cosine, Mac Mini Pro; NOTE-A adoption framing for Academy corpus; P-001 portability/residency rules bind any future reranker |
| P-002 (locked) | pgvector HNSW cosine 768-dim; Architecture diagram specifies "256–512 tokens, 10–20% overlap" and "Reranker (Cohere Rerank / cross-encoder)" as v2 candidate; 810-question assessment bank reference |
| Corpus-Boundary (locked) | §6 step 5 scaffolding exclusion verbatim (maintenance notes / CHANGELOG sections / Canonical-Status blockquotes); P-003 delegates confirmed; assessment engine access path flagged as separate engineering concern |
| Tutor-Architecture (living) | §4.2 abstention threshold deferral verbatim: "Exact threshold values: configurable, RAGAS-calibrated, over-abstention-biased — governed by P-003"; §3.3 Stage 2 P-003-defined threshold reference; citation metadata schema (chapter_id + section_heading + source_path) |
| AI-ML-Infra §2.1 (locked) | nomic binding: "the binding embedding for all MFQ Qdrant collections" — Academy adoption is via P-001 NOTE-A, not §2.1 directly; P-003 maintains same adoption framing |

---

## §3 — Decisions Authored (D-a through D-e)

| Decision | Content |
|---|---|
| **D-a: Chunking** | Heading-aware semantic chunking; 256–512 token cap / 10–20% overlap (initial, configurable, RAGAS-tunable); chunk metadata schema: chapter_id + section_heading + source_path + tenant_id + agent_scope; scaffolding exclusion exact-match to Corpus-Boundary §6 step 5; consistency invariant recorded (both docs must be amended together) |
| **D-b: Retrieval** | Hybrid dense + sparse; dense = pgvector HNSW cosine; sparse = Postgres BM25 FTS (tsvector/GIN, same Postgres instance, no second datastore); Reciprocal Rank Fusion (RRF), parameter-free; top-k 8 per path initial |
| **D-c: Reranking** | Deferred to v2; revisit trigger = RAGAS context-precision below Phase 1 release threshold; v2 candidate = Cohere Rerank / cross-encoder; future reranker MUST honour P-001 portability/residency rules |
| **D-d: Abstention thresholds** | Configurable, RAGAS-calibrated, over-abstention-biased; initial values: similarity_score_floor = 0.70, min_chunk_count = 2, optional min_aggregate_relevance (not set in v1); calibration method documented (5-step RAGAS cycle); CLOSES Tutor-Architecture §4.2 deferral |
| **D-e: Embedding affirmation** | Query embedding = nomic-embed-text v1.5 (identical to index); change protocol requires simultaneous index rebuild + P-001 amendment |

---

## §4 — Type Field Correction (Packet vs. Actual)

The Step 3.1.E Cowork Packet specified `type: architectural-decision-record`. The actual locked P-001 and P-002 use `type: vertical-adr`. P-003 has been set to `type: vertical-adr` to match the established ADR pattern in this vertical.

This is a packet correction, not a deviation from vault conventions. The vault convention (established by P-001/P-002 precedent) is authoritative over the packet text. Flagged here for Founder awareness; no action required unless Founder directs otherwise.

---

## §5 — Self-Verify Results

### yaml.safe_load

| Check | Result |
|---|---|
| yaml.safe_load | ✅ PASS |
| `type: vertical-adr` | ✅ CONFIRMED |
| `status: draft` | ✅ CONFIRMED |
| `version: v1.0` | ✅ CONFIRMED |
| `last_updated: 2026-06-02` | ✅ CONFIRMED |
| `agent_scope: internal-exclude` | ✅ CONFIRMED |
| `parent_document: [[Platform-Architecture-ADR-v1.0]]` | ✅ CONFIRMED |
| `co_authors: Mano (CTO — co-author per Platform-Architecture-ADR §4.3)` | ✅ CONFIRMED |
| `draft` in tags | ✅ CONFIRMED |
| `sub-adr` in tags | ✅ CONFIRMED |
| No `locked_date` (draft doc) | ✅ CONFIRMED |
| No `canon_version` (draft doc; added at lock stage) | ✅ CONFIRMED |

### Decision content checks

| Check | Result |
|---|---|
| D-a heading-aware chunking present | ✅ CONFIRMED |
| D-b hybrid retrieval present | ✅ CONFIRMED |
| D-c reranking deferred present | ✅ CONFIRMED |
| D-d abstention thresholds present | ✅ CONFIRMED |
| D-e embedding affirmation present | ✅ CONFIRMED |
| Explicit "CLOSES the Tutor-Architecture §4.2 deferral" | ✅ CONFIRMED |
| similarity_score_floor initial value 0.70 | ✅ CONFIRMED |
| min_chunk_count initial value 2 | ✅ CONFIRMED |
| Scaffolding exclusion matches Corpus-Boundary §6 step 5 (3 classes) | ✅ CONFIRMED |
| Consistency invariant (co-amendment requirement) recorded | ✅ CONFIRMED |
| RAGAS golden Q&A FLAG (hard dependency, Phase 1 gate) | ✅ CONFIRMED |
| 810-question bank as possible source, TBD Founder | ✅ CONFIRMED |
| Reranking v2 candidate: Cohere Rerank / cross-encoder | ✅ CONFIRMED |
| P-001 portability rule binds future reranker | ✅ CONFIRMED |
| Assessment engine access path out of scope (separate spec) | ✅ CONFIRMED |
| Canon Inheritance section: 12 claims, all VERIFIED | ✅ CONFIRMED |
| CHANGELOG v1.0 row present | ✅ CONFIRMED |

### Absence checks

| Check | Result |
|---|---|
| No `architectural-decision-record` type (corrected to `vertical-adr`) | ✅ CONFIRMED |
| No `locked_date` (draft document) | ✅ CONFIRMED |
| No `canon_version` (draft document) | ✅ CONFIRMED |
| No hardcoded thresholds (config-externalised; hardcoded rejected in Alternatives) | ✅ CONFIRMED |

### Consistency checks

| Check | Result |
|---|---|
| Scaffolding exclusion verbatim-equivalent to Corpus-Boundary §6 step 5 | ✅ CONFIRMED |
| Chunking params (256–512 tokens, 10–20% overlap) trace to P-002 architecture diagram | ✅ CONFIRMED |
| D-d explicitly closes Tutor-Architecture §4.2 deferral (verbatim citation) | ✅ CONFIRMED |
| P-003 nowhere contradicts Corpus-Boundary §6 (matches, extends) | ✅ CONFIRMED |

---

## §6 — RAGAS Golden Q&A Set Dependency (Return per Packet §6)

> **FLAG: Hard dependency for Phase 1 launch.**

The RAGAS golden Q&A set blocks two pipeline functions:

1. **D-d calibration** — `similarity_score_floor` (0.70) and `min_chunk_count` (2) are conservative placeholders. RAGAS metrics (faithfulness, context-precision, context-recall) on a representative golden set are required to finalise operating values.
2. **Phase 1 release gate** — Tutor-Architecture §6 Learn stage specifies the RAGAS eval pipeline on the golden Q&A set as the offline CI gate for Phase 1 deployment. Without it, the Phase 1 gate cannot run.

**Possible source:** 810-question assessment bank referenced in P-002. **Founder confirmation required** — the assessment bank likely serves student-facing assessment delivery; RAGAS golden set entries require a specific schema (question + ground-truth answer + source chunk triples), not merely questions. These may be the same bank or require a separate authoring effort.

**Action required:** Author RAGAS golden Q&A set as a separate deliverable. Classify as Phase 1 launch gate. Separate Cowork packet.

---

## §7 — Files Created

| File | Change | Version |
|---|---|---|
| `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P003-RAG-Pipeline-v1.0.md` | New — ADR P-003 (5 decisions D-a through D-e; 12-claim Canon Inheritance; RAGAS flag; Forward Refs) | v1.0 draft |
| `07_Operations/Cowork-Packets/Step-3.1.E-ADR-P003-RAG-Pipeline.md` | New — this self-save packet | v1.0 |

No files deleted. No files edited (deferrals resolved by P-003 authoring; locked source docs unchanged).

---

## §8 — Founder Actions Required

### For Founder gate-review:

1. **D-a Chunking** — confirm heading-aware semantic chunking is correct; confirm 256–512 tokens / 10–20% overlap as initial configurable values; confirm chunk metadata schema (chapter_id + section_heading + source_path)
2. **D-b Retrieval** — confirm hybrid dense + sparse with RRF; confirm Postgres FTS approach acceptable (no second datastore)
3. **D-c Reranking** — confirm deferred to v2; confirm RAGAS context-precision as the revisit trigger
4. **D-d Abstention thresholds** — confirm initial values (0.70 floor, 2 chunk minimum); confirm over-abstention bias rationale; confirm calibration method
5. **Type field correction** — confirm `type: vertical-adr` (matching P-001/P-002) is accepted over the packet's `type: architectural-decision-record`
6. **RAGAS golden Q&A** — confirm whether 810-question assessment bank is a candidate source or a separate authoring effort is required; drives Phase 1 timeline
7. **Advance to locked** when satisfied — separate LOCK packet follows

### Git commit (Founder-owned):

```bash
cd "<vault-root>"
git add "03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P003-RAG-Pipeline-v1.0.md"
git add "07_Operations/Cowork-Packets/Step-3.1.E-ADR-P003-RAG-Pipeline.md"
git commit -m "draft: Academy Platform ADR P-003 RAG Pipeline v1.0; D-a heading-aware chunking; D-b hybrid dense+sparse+RRF; D-c reranking deferred to v2; D-d configurable RAGAS-calibrated abstention thresholds (closes Tutor-Arch §4.2); D-e embedding affirmation; 12 Canon Inheritance claims; RAGAS golden Q&A FLAG; Founder solo-approved 2026-06-02; self-save Step-3.1.E"
```

*Targeted adds only. COP A2.*

---

## §9 — Next Steps

1. **Founder git commit** per §8 — two targeted adds
2. **Founder gate-review on P-003** — seven review points in §8; LOCK packet follows on approval
3. **RAGAS golden Q&A set** — most urgent Phase 1 dependency; Founder to determine whether 810-question bank is the source; separate Cowork packet
4. **GOV-CYC-5v6** — Founder ruling required: 5-vs-6-stage Governance Cycle discrepancy; priority canon defect
5. **GAP-04 (Blueprint D2 wording)** — "full vault" → "full curriculum vault" remediation; separate amendment
6. **Q-3 (AI-ML-Infra §3.4)** → enumerate C3 as third corpus; separate packet
7. **Q-2 (AI-ML-Infra §2.1)** → broaden embedding binding; separate packet
8. **Academy-Platform-Master-KB-v1.0** → front door / map-of-content; must link to all `01_Architecture/` and `03_ADR/` docs; separate packet
9. **Step 3.2 (System Architecture)** → next architecture doc under `01_Architecture/`

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial self-save for Step 3.1.E. Documents: §1 scope (2 files created); §2 VERIFY-FIRST reads (5 sources, key findings); §3 decisions authored (D-a through D-e); §4 type field correction (vertical-adr vs. architectural-decision-record); §5 self-verify (yaml PASS, 32/32 checks confirmed); §6 RAGAS golden Q&A dependency note (hard dependency, 810-question bank TBD, Phase 1 gate); §7 files created; §8 Founder gate-review points (7) + git command; §9 next steps (9 items). | Founder via Cowork (build-governance engine) |
