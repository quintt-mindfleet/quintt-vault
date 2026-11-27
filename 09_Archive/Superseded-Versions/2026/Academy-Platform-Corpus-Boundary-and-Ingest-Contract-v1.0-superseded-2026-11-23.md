---
title: "Academy Platform — Corpus Boundary and Ingest Contract"
type: vertical-kb
status: superseded
superseded_by: "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
version: v1.0.2
canon_version: v1.0
last_updated: 2026-06-01
locked_date: 2026-06-01
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - ctopod
parent_document:
  - "[[Academy-Platform-Master-KB-v1.0]]"
related:
  - "[Chapter-Authoring-Standard-v1.2](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Chapter-Authoring-Standard-v1.2.md)"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[Step-3.0-Platform-Recon-2026-06-01]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: "Quintuple-KB/09_Archive/Superseded-Versions/2026/Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23.md"
tags: [vertical-kb, academy-platform, corpus-boundary, ingest-contract, rag-pipeline, agent-scope, index-build, locked]
---

> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform — Corpus Boundary and Ingest Contract

> **Superseded historical version:** see [[academy-corpus-and-persona-knowledge-boundary-v1.1]]. Original technical and authority statements below are retained for historical reference, not proof of live deployment.

> **FLAG — parent_document placeholder:** [[Academy-Platform-Master-KB-v1.0]] has not yet been
> authored. The wikilink is a forward reference. When the Master KB front door is created, it
> must include an outbound wikilink to this document. The `parent_document` field is retained
> as a placeholder per project instruction §4.

---

## Intent

This document is the authoritative, engineer-facing specification for the Academy Tutor RAG corpus: exactly which vault documents may enter the Tutor's pgvector index, which are physically excluded, and how the ingest pipeline enforces that boundary. It closes Q-4 / FLAG-4 from ADR P-002 and the Step-3.1.B governance packets.

**Problem it solves:** Prior to this document, the corpus boundary rule existed only in the Platform Build project instructions (§7, Blueprint Decision D11) and implicitly in ADR P-002 (NOTE-B). Engineers building the index pipeline had no single locked canonical reference. This document is that reference.

**Relationship to other docs:** This document does not duplicate canon it imports. It cross-references and cites; it does not repeat. If a canon rule changes, the canonical source is amended; this document inherits.

---

## Scope

**In scope:**
- Which documents the Academy Tutor RAG index may contain
- Which documents are physically excluded and why
- How the ingest pipeline must enforce the boundary (filter rule, not a guard)
- What the chunker must exclude within an otherwise-permitted document
- Verification and audit discipline for index-build
- The two-consumer pattern: Tutor (canon only) vs. assessment engine (delivery/apparatus via a separate non-RAG path)

**Out of scope:**
- Chunking parameters, overlap ratios, embedding configuration — governed by a future P-003 RAG Pipeline ADR
- Retrieval mechanics (hybrid search, reranking) — P-003
- Inference model and gateway — [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]
- Vector store technology, HNSW parameters, multi-tenancy isolation — [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]

---

## Architecture

### Three-Corpus Architecture

The Quintuple AI infrastructure maintains three distinct vector corpora. This document governs C3 exclusively; C1 and C2 are cited for context and orthogonality.

| ID | Corpus | Layer | Store | Consumer | Membership filter |
|---|---|---|---|---|---|
| **C1** | Fine-tuning corpus | Layer B (internal MFQ) | Extracted → model weights | Persona pod LoRA/QLoRA training pipeline | `status ∈ {locked, living}` AND `type ∈` doctrine classes AND `classification ≠ Closed IP` (AI-ML-Infra §3.4.1) |
| **C2** | Qdrant LTM retrieval corpus | Layer B (internal MFQ) | Qdrant | MFQ persona pods (runtime LTM/STM retrieval) | `status ∈ {locked, living}` AND `classification ≠ Closed IP` (AI-ML-Infra §3.4.2) |
| **C3** | **Academy Tutor RAG corpus** | **Layer A (B2C product)** | **pgvector (Supabase Postgres, India region)** | **Academy Tutor only** | **`agent_scope: tutor` — see §Allowlist Ingest Contract below** |

**Orthogonality guarantee:** C1, C2, and C3 are fully orthogonal — different stores, different consumers, no shared queries, no shared state. A document in C3 does not enter C1 or C2. The Tutor never queries Qdrant. MFQ persona pods never query pgvector. Cross-corpus contamination is architecturally impossible by store separation.

C3 EXTENDS the corpus-derivation principle established in AI-ML-Infra §3.4 for Layer B to a third, orthogonal corpus (Layer A). AI-ML-Infra §3.4 enumerates C1 and C2 only; a queued amendment (Q-3 per Step-3.1.B-LOCK packet) will add C3 explicitly.

---

## Interfaces

### Allowlist Ingest Contract (fail-safe)

The Academy Tutor RAG pipeline operates on an **allowlist model**: a document is indexed if and only if it passes the `agent_scope: tutor` gate. Every other document is physically excluded.

**The canonical filter rule (ratified RF-004, CAS §9):**

```
INDEX IF:   agent_scope == "tutor"
EXCLUDE IF: agent_scope == "internal-exclude"
EXCLUDE IF: agent_scope is absent   ←── fail-safe: absent ⇒ internal-exclude (VMA §8.2)
EXCLUDE IF: agent_scope has any other value
```

**This is a physical exclusion at index-build time, not a query-time filter.** Documents excluded here never enter the pgvector index. There is no runtime retrieval guard that compensates for a wrong inclusion decision — once a document is in the index, it is reachable by any semantically-similar query. The gate must be enforced before embedding.

**Critical: filter on `agent_scope`, NOT on `type` (RF-004).** The `type` field is a content descriptor, not an access control filter. T1 canon files carry `type: canon-chapter`; T2 canon files carry `type: tier-2-expansion`. Filtering on `type: canon-chapter` would silently exclude every T2 expansion file from the index. The Tutor would be unable to answer questions grounded in Tier 2 content — a silent, hard-to-diagnose failure. `agent_scope == "tutor"` is the sole gate (CAS §9, ratified RF-004, 2026-05-30).

---

## Failure Modes

### What is IN the Tutor RAG corpus (C3)

All of the following carry `agent_scope: tutor`:

| Document class | Frontmatter markers | Notes |
|---|---|---|
| Tier 1 canon chapter files | `agent_scope: tutor`, `type: canon-chapter` | Core curriculum — conceptual content, frameworks, integration maps, T1 SMART Learning Outcomes |
| Tier 2 canon expansion files | `agent_scope: tutor`, `type: tier-2-expansion` | Deep-dive expansions — T2 Chapter Overview, T2 SMART LOs, T2 Capstone Brief (artefact name, description, student-facing sections) |
| Named canonical frameworks taught in curriculum | `agent_scope: tutor` (if separate files exist) | AI Risk Periodic Table, 8 Pillars, Governance Cycle, Persona Mesh, Protocol Stack — only if authored as separate tutor-scoped curriculum files |
| Regulatory-layer source frameworks as taught | `agent_scope: tutor` (if separate files exist) | NIST AI RMF, EU AI Act, DPDPA, RBI, IRDAI layers — only as taught in the curriculum; not the raw regulatory texts |

**The test for inclusion is `agent_scope: tutor` — not path, not type, not title.** A document with `agent_scope: tutor` in the wrong path is an authoring error; the ingest pipeline will include it. The authoring checklist (CAS §10) prevents this; the audit manifest (see §Verification) catches it.

### What is EXCLUDED — and why it cannot leak

The following are **physically excluded** — they never enter the pgvector index:

| Document class                                                                                                                          | `agent_scope`                              | Reason for exclusion                                                                                                                                                                                                                                   |
| --------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Delivery / apparatus files (trainer notes, answer keys, marking rubrics, Q&A prompts, hour-by-hour lecture outlines, Capstone Scaffold) | `internal-exclude`                         | These are trainer apparatus, not student knowledge. Answer keys and rubrics must never be accessible to students. Two-consumer split: Tutor reads canon; assessment engine reads delivery via a separate non-RAG path (see §Two-Consumer Split below). |
| **This document** (Corpus Boundary and Ingest Contract)                                                                                 | `internal-exclude`                         | Platform governance document. The Tutor does not teach students how its index is built. Including it would expose internal build governance in student-facing RAG responses — a product integrity violation.                                           |
| All other `03_MindFleet-Academy-Platform/` governance docs                                                                              | `internal-exclude`                         | ADRs, specs, runbooks, architecture docs are internal build-governance. Not curriculum content.                                                                                                                                                        |
| Operational vault: `02_Functions/`, `07_Operations/`                                                                                    | `internal-exclude` (or absent → fail-safe) | Function blueprints, PMO docs, company operations — confidential; not curriculum                                                                                                                                                                       |
| HR, Finance, Legal, People, Personas: `04_Personas/`, `05_People/`                                                                      | `internal-exclude` (or absent → fail-safe) | Closed IP or Hybrid IP; DPDPA-protected personal data; categorically out of scope                                                                                                                                                                      |
| Canonical architecture docs: `01_Canonical/Architecture/`                                                                               | `internal-exclude`                         | Internal build canon — LCM, ADRs, VMA, AGF, etc. These are platform-governance documents, not teaching content.                                                                                                                                        |
| `00_Vault-System/`, `09_Archive/`                                                                                                       | absent → `internal-exclude` fail-safe      | System + archived docs; never curriculum                                                                                                                                                                                                               |

**Why DPDPA matters here:** Operational vault documents may contain personal data (HR records, employee data, student records held for Data Fiduciary purposes). Indexing them in a student-facing B2C RAG corpus would constitute processing personal data beyond the consent scope presented in the Academy Enrollment Agreement — a DPDPA violation under AIGF §2.2. The corpus boundary is therefore both a product-integrity constraint and a compliance constraint.

### Two-Consumer Split

The Academy architecture deliberately separates two consumers of curriculum-adjacent content:

| Consumer | Content accessed | Access mechanism |
|---|---|---|
| **Tutor (RAG agent)** | Canon files only (`agent_scope: tutor`) | pgvector index — hybrid retrieval at inference time |
| **Assessment engine** | Delivery / apparatus files (answer keys, marking rubrics, Q&A prompts) | Separate non-RAG path — direct vault read by authorised backend service; never via the pgvector index |

This separation is architecturally mandatory. It guarantees that no student interaction with the Tutor — however adversarially crafted — can surface answer keys or marking rubrics, because those documents do not exist in the Tutor's index.

The assessment engine's access path is a separate engineering concern, governed in a future P-003 or assessment-engine spec. This document records the split pattern and the mandate.

---

## Observability

### Index-Build Enforcement (engineer-facing pipeline spec)

The ingest pipeline MUST implement the following sequence exactly:

1. **Enumerate candidate files** — walk the vault directory tree; collect all `.md` files.
2. **Parse frontmatter** — call `yaml.safe_load()` on each file's frontmatter block. Files that fail YAML parse are **rejected** — logged as `REJECTED: frontmatter-parse-error`; not indexed.
3. **Apply `agent_scope` gate** — include ONLY files where `agent_scope == "tutor"`. Files where `agent_scope` is absent, `internal-exclude`, or any other value are **excluded**. Do NOT filter on `type` (RF-004). Log each excluded file: `EXCLUDED: <path> agent_scope=<value>`.
4. **Path guard (secondary)** — as a belt-and-suspenders check, log a warning (not an error) if a file passes the `agent_scope: tutor` gate but its path is outside `03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/`. This indicates a possible authoring error. The file is still indexed (the frontmatter gate is authoritative), but the path anomaly is flagged in the MANIFEST for Founder review.
5. **Chunk admitted files** — heading-aware chunker; parameters per [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]: section-anchored, target 512 tokens / 15% overlap / max 768. The chunker MUST skip the following scaffolding content within an otherwise-permitted document:
   - Maintenance notes (e.g., `> **Maintenance note:**`, `> **Note:**` blockquotes flagged as non-teaching content)
   - CHANGELOG sections (final section in every CAS-compliant doc)
   - Canonical-Status blockquotes (the preamble blockquote in CAS-compliant docs carrying `status`, `version`, authoring notes)
   
   These scaffolding sections are vault-governance overhead, not teaching content. Chunking them degrades retrieval quality without benefit.
6. **Embed and upsert** — nomic-embed-text v1.5 (local, 768-dim, cosine) per [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]; upsert into pgvector HNSW index with `tenant_id` per [[Academy-Platform-ADR-P002-Vector-Store-v1.0]].
7. **Emit MANIFEST** — on completion, emit a machine-readable MANIFEST listing every indexed file: `path · agent_scope · type · chunk_count`. The MANIFEST is the audit record for this index-build run.

**The exclusion is physical, not a guard.** The pipeline does not index a document and then filter it at query time. It does not index it at all. There is no allowlist-exception mechanism at query time.

---

## Canon Inheritance

| Claim | Source | Trace status |
|---|---|---|
| `agent_scope == "tutor"` is the sole Tutor RAG index filter; `type` is a content descriptor, not an access filter | CAS §9, ratified RF-004 (2026-05-30) | ✅ VERIFIED — CAS §9 verbatim: "The Tutor pipeline MUST filter on `agent_scope == 'tutor'` exclusively. Filtering on `type` would silently exclude T2 canon files." RF-004 table: "agent_scope is the sole access control filter." |
| Absent `agent_scope` ⇒ `internal-exclude` (fail-safe) | VMA §8.2 (v1.2) | ✅ VERIFIED — VMA §8.2: "agent_scope: [tutor \| internal-exclude] — Tutor RAG corpus gate; absent ⇒ internal-exclude (fail-safe)." Enum owned by VMA; enforcement at CAS §9 RF-004 + AI-ML-Infra §3.4. |
| Physical exclusion at index-build time, not query-time filtering | CAS §9 (v1.1 onward) | ✅ VERIFIED — CAS §9: "Delivery files carry `agent_scope: internal-exclude` and are physically unreachable by the Tutor agent — they are excluded at index-build time, not at query time." |
| T2 canon files carry `type: tier-2-expansion`, not `type: canon-chapter`; filtering on `type` drops them silently | CAS §9 RF-004 | ✅ VERIFIED — RF-004: "T2 canon files retain `type: tier-2-expansion`. T1 canon files: `type: canon-chapter`. The Tutor pipeline MUST NOT filter on `type`." |
| Academy Tutor RAG corpus (C3) is a third orthogonal corpus extending the §3.4 corpus-derivation principle; C1 + C2 are Layer B only | AI-ML-Infra §3.4; P-002 NOTE-A | ✅ VERIFIED — §3.4 defines two corpora for Layer B (C1 fine-tuning, C2 Qdrant LTM). P-002 EXTENDS this principle to C3 (Layer A, pgvector). A queued amendment to §3.4 will enumerate C3 explicitly (Q-3). |
| Tutor grounds ONLY on teachable canon; NEVER on operational vault docs | Project Instructions §7 (D11); Blueprint D2 | ✅ VERIFIED — Project Instructions §7: "The platform's tutor grounds ONLY on the teachable canon… It must NEVER ground on operational vault docs (HR, Finance, Legal, PMO, personas, or this platform-governance set)." Blueprint D2: "Grounded RAG over the full vault" = full curriculum vault. |
| pgvector (Supabase Postgres, India region) is the C3 vector store; HNSW index; tenant_id + RLS | Blueprint §3.1; ADR P-002 | ✅ VERIFIED — Blueprint §3.1: "Vectors: pgvector inside the same Supabase Postgres (no second datastore in Phase 1)." P-002: HNSW cosine 768-dim; tenant_id + RLS per Blueprint D10. |
| Indexing operational vault documents in a student-facing RAG corpus constitutes processing beyond DPDPA consent scope | AGF §2.2; AGF §3.4 | ✅ VERIFIED — AGF §2.2: "Written Data Processing Agreements with any third-party data processor"; persona processing bound by consent scope. AGF §3.4: "Student personal data: Academy students are often young adults (18+); DPDPA consent must be individual… The Academy Enrollment Agreement is the consent instrument." Operational vault docs are Quintuple-internal; their inclusion in a student-facing index is out-of-scope for the Enrollment Agreement consent basis. |
| Answer keys, rubrics, trainer apparatus are delivery files (`agent_scope: internal-exclude`); Tutor cannot access them | CAS v1.1/v1.2 §9; CAS §11 RF-003 | ✅ VERIFIED — CAS §9: "Delivery files carry `agent_scope: internal-exclude` and are physically unreachable by the Tutor agent." RF-003: "Capstone Scaffold (mentorship checkpoints, marking standards, facilitator guidance) = Delivery." CAS §10 checklist: "Assessment questions AND answer keys are in the delivery file only." |

---

## Verification & Audit

### Leakage-Grep Discipline

Before every production index build, a pre-commit check MUST grep the candidate file set for apparatus markers. The following patterns MUST return zero matches in the set of files that passed the `agent_scope: tutor` gate:

```bash
# Zero matches required — any hit = corpus boundary breach
grep -r "Answer Key\|answer key\|ANSWER KEY" <indexed-files>
grep -r "Marking Standard\|marking standard\|rubric" <indexed-files>
grep -r "Trainer Note\|trainer note\|facilitator note" <indexed-files>
grep -r "agent_scope: internal-exclude" <indexed-files>
```

Any hit is a STOP condition. The index build is aborted. The offending file is investigated and corrected before re-indexing.

### Index-Build MANIFEST

Every index-build run MUST emit a MANIFEST with the following schema:

```
{
  "build_timestamp": "ISO-8601",
  "vault_commit": "git-sha",
  "files_indexed": [
    { "path": "...", "agent_scope": "tutor", "type": "...", "chunk_count": N }
  ],
  "files_excluded": [
    { "path": "...", "agent_scope": "internal-exclude | absent | other", "reason": "..." }
  ],
  "files_rejected": [
    { "path": "...", "reason": "frontmatter-parse-error | ..." }
  ],
  "path_anomalies": [
    { "path": "...", "note": "agent_scope: tutor but outside expected curriculum path" }
  ]
}
```

The MANIFEST is retained as an audit artefact alongside the index-build log. Founder reviews MANIFEST on any index rebuild that follows a curriculum update.

### Pairing Integrity

For every T1 canon file indexed, verify that its paired T2 file (if it exists) is also indexed. Orphaned T1-only pairs where a T2 file exists but is not indexed indicate a CAS authoring defect (missing `agent_scope: tutor` on the T2 file). Log as a warning in the MANIFEST; do not abort the build, but flag for authoring correction.

---

## Queued Amendments (not blocking this document)

| # | Target | Amendment | Urgency |
|---|---|---|---|
| Q-3 | AI-ML-Infra §3.4 | Enumerate C3 (Academy Tutor RAG corpus, Layer A, pgvector, `agent_scope: tutor` gate) as a named third corpus; cross-reference P-002 and this document | Medium — §3.4 currently enumerates C1 + C2 only; this doc and P-002 fill the gap; Q-3 formalises it canonically |
| Q-2 | AI-ML-Infra §2.1 | Broaden embedding binding from "all MFQ Qdrant collections" to "all retrieval corpora" (corpus-agnostic) OR enumerate Academy Tutor pgvector corpus explicitly | Low — P-001 adoption framing is accurate; not blocking |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.2 | 2026-06-03 | §Observability step 5 forward-ref resolved: "parameters governed by P-003" → "parameters per [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]: section-anchored, target 512 tokens / 15% overlap / max 768." | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-01 | **Locked.** Claude gate-review pass — allowlist (fail-closed), RF-004 filter-on-agent_scope-not-type, physical-not-query exclusion, two-consumer split all verified; author-added fail-closed YAML-parse rejection (pipeline step 2), path-guard-as-warning (pipeline step 4), and pairing-integrity check approved and retained. Founder solo-approved 2026-06-01; Mano engineering co-review deferred — solo-approval operating reality; logged here per COP. Forward refs: P-003 (RAG Pipeline ADR) now a committed deliverable; Blueprint D2 wording remediation tracked under GAP-04. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-01 | Initial draft. Closes Q-4 / FLAG-4 (Step-3.1.B packets). Documents: §Intent and §Scope; three-corpus architecture (C1/C2/C3); Allowlist Ingest Contract (RF-004, fail-safe absent-rule, physical-not-query exclusion); Allowlist / Exclusion tables; Two-Consumer Split pattern; Index-build pipeline spec (7 steps); Canon Inheritance (9 claims traced); Verification & Audit (leakage-grep, MANIFEST schema, pairing integrity). parent_document placeholder flagged (Master KB not yet authored). status: draft — awaiting Founder ratification. | Founder via Cowork (build-governance engine) |
