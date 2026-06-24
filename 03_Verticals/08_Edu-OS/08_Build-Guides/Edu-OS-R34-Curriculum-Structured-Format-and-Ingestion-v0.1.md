---
title: "Edu OS — Curriculum Structured-Format & Ingestion Standard (R34)"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-06-25
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-Fresh-Build-Guide-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-R34-Curriculum-Structured-Format-and-Ingestion-v0.1.md
tags: [edu-os, r34, curriculum, ingestion, structured-format, corpus, governance-first]
---

# Edu OS — Curriculum Structured-Format & Ingestion Standard (R34)

> The canonical structured format EVERY textbook conforms to, and the governed transform that
> takes a source document to a retrievable, provenance-stamped corpus. Closes the genesis Gap-A.
> Amends R29's FRESH-DDL inventory (adds the curriculum-grain tables + chunks-grain columns it
> omitted, T-2.10). Feeds R12/SPEC-P002 (corpus boundary + section-scoped retrieval), R11
> (concept-level remediation), and M5 (concept regrain). Pairs with R35 (visual-generation
> governance) via the figure-slot model (§6). Does NOT own assessment/mastery logic (R11), RLS
> shapes (R22), or model infra (R30).

## §1 — Scope & Placement
R34 owns: (a) the per-textbook structured schema (§2); (b) the grain ratification (§3); (c) the
curriculum-grain + chunks-grain DDL that amends R29 (§4); (d) the provenance/certification model
(§5); (e) the figure-slot + asset-store model (§6); (f) the ingestion transform incl. the
normalization pre-step (§7). It is a PER-TEXTBOOK standard. Processing the full library (~51
books) is a later, partially-outsourceable CONTENT operation, NOT Stage-3 (§8). Stage-3 delivers
the standard + the normalizer + one proven pilot slice.

## §2 — The Structured Format (the spine)
Every textbook conforms to one hierarchy, each element provenance- and certification-stamped (§5):

  curriculum_source (board, grade, subject, edition, language, source_hash)
  └─ unit
     └─ chapter (chapter_no, title, learning_objectives)
        └─ section (section_ref "2.3.1", heading, ordinal, body_text)   ← retrievable + masterable grain
           ├─ concept (forward-compat finer grain; 1:1 to section for now — §3)
           ├─ figure_slot (slot_ref, dims, caption, type, asset_ref?)   ← §6
           └─ assessment_item (native Evaluation/Workshop/Activity item; mapped, not authored)

Native textbook assessments (Evaluation/SECTION A–D/Workshop/Activity) are MAPPED to their
section, never re-authored (SPEC-P001 AR-Q3). The format is source-format-agnostic: markdown is
the ingestion input (§7); PDF/EPUB are legacy source artifacts only.

## §3 — Grain Ratification (executes Locked #6, no new vision call)
The masterable atom = the SECTION (concept = section), per SPEC-P001 §7 ("concepts = its
sections") and Locked #6 (concept-level remediation). Module mastery is a DERIVED rollup over its
sections' mastery — never an independent gate. `concept_ref` (text, = `section_ref`) is the stable
cross-table anchor already used by `completions`, `assessment_attempts`, and `curriculum_maps`; it
resolves to a `concepts` row. Finer-than-section (sub-section) granularity is deferred to AR-Q4 /
Phase-2; the `concepts` table is modelled now so that shift needs no reshape (1:1 → N:1 to section).

## §4 — DDL: the R29 amendment (T-2.10 + chunks EXTEND)
Design-grain only (R29 §3 conventions assumed: `id uuid PK`, `tenant_id uuid NOT NULL →
tenants(id)` indexed, timestamps, RLS-at-creation, every FK + RLS-predicate column indexed).

### 4.1 Curriculum-grain (FRESH — adds to R29's inventory)
- **`curriculum_sources`** — per-textbook root. `board text`, `grade text`, `subject text`,
  `edition text`, `language text`, `source_hash text` (dedupe/provenance), `certification_status`
  (§5). idx (`tenant_id`,`board`,`grade`,`subject`).
- **`chapters`** — `source_id uuid → curriculum_sources(id)`, `unit_ref text`, `chapter_no int`,
  `title text`, `learning_objectives text[]`. idx (`tenant_id`,`source_id`,`chapter_no`).
- **`sections`** — `chapter_id uuid → chapters(id)`, `section_ref text` (e.g. "2.3.1"),
  `heading text`, `ordinal int`. UNIQUE(`tenant_id`,`chapter_id`,`section_ref`). idx
  (`tenant_id`,`chapter_id`),(`section_ref`). The retrievable + masterable grain.
- **`concepts`** — `section_id uuid → sections(id)`, `concept_ref text` (= `section_ref` for now),
  `label text`. 1:1 to section (forward-compat per §3). Resolves `concept_ref` for M5/R11.

### 4.2 chunks EXTEND (corrects SPEC-P002 §5 drift; chunks is R28 KEEP)
As-built chunks carries only `embedding vector(768)`, `agent_scope`, `tenant_id`. ADD:
`chapter_id uuid → chapters(id)`; `section_ref text` (= concept_ref anchor; enables §6 of
SPEC-P002 section-scoped retrieval); `section_heading text` (citation surface); `search_vector
tsvector` + GIN index (BM25 — `keyword.service.ts` requires it; absent today, so hybrid is
currently dense-only). SPEC-P002 §5's "chunks already carry section_ref" is corrected at lock.

## §5 — Provenance & Certification (the governance spine)
Every element (source, section, figure_slot, chunk) carries:
- `provenance ∈ {certified_source, normalized, ai_generated}` — origin of the bytes.
- `certification_status ∈ {certified, pending, n_a}` — the council/minister go-live gate state.
This is what lets the platform state, to a government audience, that every content unit carries its
origin and certification state — and it is the literal mechanism by which R35 visibly distinguishes
AI-generated illustration from certified curriculum. Tutor RUNTIME grounds on `certified_source` /
`normalized` corpus only; `ai_generated` visual assets are an overlay (§6), never silently
ingested as curriculum. Default for any normalized-from-source corpus text = `normalized` /
`pending` until the certification gate clears.

## §6 — Figure-Slot & Asset Store (resolves the 281 omission tokens)
The MD→text conversion emits a machine-locatable, dimensioned token per dropped image
(`==> picture [W x H] intentionally omitted <==`; 281 in the Class-11-CS pilot). Each becomes a
**`figure_slots`** row: `section_id uuid → sections(id)`, `slot_ref text`, `width int`,
`height int`, `caption text`, `slot_type ∈ {decorative, instructional}`, `asset_ref text` (nullable
→ asset store), `provenance` + `certification_status` (§5). The corpus text references `slot_ref`;
a renderer resolves it to a generated asset if one exists, else shows the caption — so **images are
an optional, governed overlay, never a blocker for the text corpus.** `instructional` slots
(omitted worked examples / conversions / truth tables, concentrated in quantitative chapters) are
fidelity-critical (R35 spot-check); `decorative` slots are polish. The asset store is a structured,
governed location keyed by `slot_ref` with a manifest (physical store = design-time/Tier-B; object
vs vault store deferred to R35).

## §7 — Ingestion Transform
MD source → **(1) Normalize** (the FRESH cleaner: strip print/boilerplate — page numbers, `.indd`
lines, timestamps, watermarks, front-matter; de-mangle OCR word-splits; re-order column-scrambled
sections by recovered `section_ref`; tokenize the omission markers into slot records) → **(2)
Structure-parse** (recover unit/chapter/section from `N.N.N` numbering into §4 tables; map native
assessments to sections) → **(3) Chunk** (section-anchored, 512 tok / 15% overlap / 768 ceiling per
SPEC-P002 §5) → **(4) Embed in-region** (the §-below seam) → **(5) Upsert** to chunks with grain
columns (§4.2). The as-built `pipeline/parser.ts`+`upsert.ts` is EXTENDED, not replaced; the
cleaner (step 1) is the net-new stage.

**Embedding seam (extends #16; residency load-bearing):** corpus AND query embedding both route
through the LiteLLM proxy (single config location, role-named, loud-throw on unset). Backend =
`nomic-embed-text-v1.5` (768-dim) served **in-region** (ap-south-1 prod; on-box dev). Nomic task
prefixes are mandatory: corpus `search_document:`, query `search_query:` — mismatch silently
degrades retrieval. Query-time embedding is Tier-A (pinned in-region); corpus-time is Tier-B but
runs through the same in-region backend by construction.

## §8 — Library Scaling (scope discipline)
The standard applies ~51× LATER as a content operation (content team, post-funding), NOT in
Stage-3. Stage-3 = standard + normalizer + ONE pilot slice. Even within the pilot textbook:
normalize the whole book mechanically (cheap; proves the machine at book scale), but concept-tag
and regenerate figures only for the demo slice (1–2 chapters). Build the factory once; run it later.

## §9 — BUILT vs FRESH
| Element | BUILT | FRESH |
|---|---|---|
| parser.ts / upsert.ts chunk+embed+upsert | Yes (EXTEND) | — |
| embedding-provider seam (EMBED_PROVIDER externalized, T-0.4) | Yes (EXTEND → proxy + in-region) | — |
| Normalization/cleaner stage | — | Yes |
| curriculum_sources/chapters/sections/concepts | — | Yes (R29 amendment, T-2.10) |
| chunks grain columns + search_vector | — | Yes (chunks EXTEND, T-2.7) |
| figure_slots + asset store | — | Yes (pairs R35) |
| provenance/certification fields | — | Yes |

## §10 — Cross-References
Amends: R29 (FRESH-DDL inventory), SPEC-P002 §5 (chunks-grain correction). Feeds: R11
(remediation), M5 (regrain), R12 retrieval. Pairs: R35 (visual-generation governance). Plan rows:
T-2.7 (chunks EXTEND + retrieval wire), T-2.10 (curriculum-grain DDL).

## §11 — Open Flags
- R35 not yet authored — figure-slot asset generation/governance lands there; §6 defines the slot
  contract it consumes.
- `similarity_floor` / nomic-prefix calibration on the pilot golden set (SPEC-P002 §13) — executed
  at retrieval-wire, values pinned post-calibration.
- Finer-than-section concept grain (AR-Q4) → Phase-2.
- Physical asset store (object vs vault) → R35.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-25 | Initial draft. Structured-format spine; grain ratified (concept=section, Locked #6); R29 amendment (curriculum-grain tables + chunks-grain columns, T-2.10/T-2.7); provenance/certification model; figure-slot + asset-store model (281-token map); ingestion transform incl. normalization cleaner + in-region embedding seam (#16); library-scaling scope discipline. Corrects SPEC-P002 §5 chunks-grain claim. | Founder (AG) — with Chief Product Architect |
