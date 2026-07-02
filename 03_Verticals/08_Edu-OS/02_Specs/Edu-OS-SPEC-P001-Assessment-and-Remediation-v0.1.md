---
title: "Edu OS — Assessment & Remediation (Concept-Level Mastery)"
type: vertical-kb
status: locked
version: v0.3.3
last_updated: 2026-07-02
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-AI-RAG-Tutor-Architecture-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1.md
tags: [edu-os, spec, assessment, mastery, remediation, concept-level]
---

# Edu OS — Assessment & Remediation (Concept-Level Mastery)

## 1. Scope & Placement

This spec rules the Edu OS **formative** assessment model: concept-level mastery and targeted remediation. It **adopts** the built Assessment Engine substrate (SPEC-AE-001) — apparatus delivery, server-side MCQ grading, the append-only `assessment_attempts` ledger, the two-gate separation — and **replaces only its formative mastery model** (AE-D2: the 95% module-average gate with unlimited retries), which the locked Edu OS decision retires as pedagogically unsound. It inherits ADR-P001 (DPDP/comprehension-only) and ADR-P002 (`student`, `faculty` roles; the tutor Capability = corpus boundary). It does **not** author DDL (that is R21/R23), and this **formative** spec authors no credential path. The Edu OS in-app assessment is a **study-verification gate** — not an examination and not itself a certificate: it verifies a concept was genuinely understood in class and blocks progression to the next chapter if not (fail → redo the learning → clear the gate → advance). Three distinct concepts sit outside this spec and must not be conflated with the gate: the **external board/school examination** — the unchanged summative event Edu OS neither conducts nor replaces; the **institution-issued completion record** — an internal school validation of completion (institution-as-issuer, retained, SPEC-P004); and **institutional/government go-live certification** — a distinct concept that remains.

## 2. Decisions (locked this spec)

- **AR-D1 — Concept = curriculum section.** A "concept" is the section the item already tags (`section_ref` / H2–H3 heading). No new tagging: every item already carries `section_ref`. Finer (learning-objective) granularity is a Phase-2 refinement.
- **AR-D2 — Binary per-concept mastery.** A concept is **mastered** when *every* MCQ item tagging that concept has a correct best-attempt. A module/chapter is **complete** when *all* its concepts are mastered. This retires the 95% module-average — which tolerated gaps by averaging across a whole chapter.
- **AR-D3 — Targeted remediation.** A failed concept triggers a *remediation cycle*: the tutor re-teaches **only that concept** (section-scoped, corpus-bounded — the ADR-P002 tutor Capability), and the student retakes **only that concept's items**. The whole chapter is never re-taught or re-taken.
- **AR-D4 — Bounded remediation.** Remediation cycles per concept are capped (`remediation_cycle_cap`, default **2**; configurable per tenant plan). On exhaustion, the concept is marked `escalated` and surfaced to the teacher. This retires unlimited retries.
- **AR-D5 — Teacher-in-the-loop.** Faculty get concept-level **struggle visibility** (which concepts a student/cohort is remediating or escalated on, scoped to their cohort/section per ADR-P002 Scope), receive the exhaustion escalation, and may intervene or override (e.g., mark mastered after manual help). Routine remediation runs automatically; the human is surfaced only the cases that need them.

- **AR-D6 — Assessment content bar.** Items must present a **real stem and real options** that validly discriminate *understood-in-class* from *did-not* — placeholder A/B/C/D stubs fail this bar. The bar is a **comprehension-check**, not certification/exam-grade psychometric rigor. The **answer key is the governance gate**: a graded outcome feeds the immutable `assessment_attempts` ledger, so a wrong key falsely masters or fails a student — key correctness is a governance obligation, not a content nicety. Authoring is a **P2 faculty operation** (SPEC-P006 §3.2): AI-drafted **from the certified corpus** with a **human-certified key**, or pure-human — permitted design-time; the runtime tutor stays grounded/cited/abstaining. Complete per-section item coverage remains the AR-Q3 precondition for chapter completion (§8a).

## 3. Data Model (design-level; DDL is R21/R23)

- **Concept identity** = `section_ref` (no new entity required). An optional thin `concepts(concept_ref, chapter_id, title)` lookup MAY back human-readable titles; not required for the engine.
- **`assessment_items`** — unchanged. `section_ref` *is* the concept tag.
- **Concept mastery (derived)** — computed from `assessment_attempts` grouped by item→`section_ref`: a concept is mastered iff every MCQ item under it has ≥1 correct attempt. Derived on each submit, rebuildable from the ledger (same pattern as the current `mastery_state_cached`).
- **`concept_progress` (cached)** — per `(tenant_id, student_id, concept_ref)`: `mastered bool`, `cycles_used int`, `status ∈ pending|remediating|mastered|escalated`, `updated_at`. The remediation state machine's home; cache, not source of truth.
- **Module completion (derived)** — all concepts in the module mastered → advance `progress.state` (reuses the existing progression).
- **Teacher view** — a faculty-scoped read over `concept_progress` (struggle/escalation), comprehension-only.

## 4. Flows

- **Submit (formative).** Grade MCQ (existing AE path) → append attempts → derive per-concept mastery → for each unmastered concept, set `concept_progress.status = remediating`.
- **Remediation cycle.** For an unmastered concept: tutor re-teaches the concept's section (corpus-bounded) → student retakes *that concept's items only* → re-derive mastery. Mastered → `status = mastered`. Not mastered and `cycles_used < cap` → `cycles_used++`, repeat. `cycles_used == cap` → `status = escalated`, surface to teacher.
- **Module complete.** All concepts mastered → advance `progress.state` (existing).
- **Teacher.** Views struggle/escalation (scoped); intervenes/overrides; an override that marks a concept mastered is audit-logged (the unified audit substrate — R10/R21).

## 5. Relationship to the BUILT Assessment Substrate

This spec adopts the BUILT formative-assessment substrate (tagged BUILT) and replaces only its
mastery model. Retained as BUILT: server-side MCQ scoring, short-answer formative-only (never
gated), answer-key stripping, the two-gate distinction, the append-only `assessment_attempts`
ledger. The BUILT substrate's summative/certificate path is **not carried into Edu OS** — student-completion certification is void (§1); Edu OS is formative study-verification only. The retired piece is the 95% module-average
gate (Locked #6); this spec is the Edu OS go-forward for formative mastery.

## 5a. Ledger Immutability & Demo Re-Runnability (S-45)

**Enforcement (as-built, DB-layer).** The append-only `assessment_attempts` ledger is not an
application convention — it is enforced at the database by the `learning_state_no_mutate` trigger,
which raises `42501` on ANY `UPDATE`/`DELETE` against the ledger. "Append-only" is therefore a
hard DB guarantee: a student's assessment-attempt history is physically immutable once written.
This is the mastery-provenance limb of the "the database makes it impossible" posture and is
DD-grade evidence: the record of what a learner did cannot be rewritten, by anyone, through the app.

**Demo/dev re-runnability = fresh student, never a reset (founder-informed, Brain ruling S-45).**
A repeatable 0/N→N/N mastery demo is achieved EXCLUSIVELY by provisioning a NEW student principal
through the ADR-P005 institution-rostering chokepoint. The ledger is NEVER mutated for a re-run;
prior attempts remain permanently on record (the audit trail working as designed). This is the
governance-honest re-run mechanism and it strengthens the pitch: *every attempt is permanent; we
onboard a fresh learner, we do not reset one.*

**No reset seam exists, and none will be built (design ruling).** A `SECURITY DEFINER` "reset the
ledger" function is explicitly REJECTED: its sole purpose would be to delete immutable learning
records, making it a backdoor against the very immutability invariant that is the product's
differentiator — and a standing item a DD reviewer would force us to defend. Any future request to
"reset" or "clear" learning-state ledgers is a RED FLAG against this invariant, not a feature.
(Note: a one-time LOCAL dev reset during S-44 temporarily disabled the trigger to reseed Ch-17;
that was a local convenience only — never the demo mechanism, and not a precedent.)

## 6. DPDP / ADR-P001 Alignment

Concept mastery and "struggle" are **comprehension signals** (permitted); the re-teach is curriculum-scoped; there is **no behavioural inference** anywhere in this model. Teacher visibility is comprehension data. Aggregate concept-mastery (de-identified) is the natural outcomes feed to ADR-P001's aggregate-only government channel — never individual cross-institutional records.

## 7. Minister Demo Slice

The 12th-CS chapter; concepts = its sections (already tagged); per-concept binary mastery; the **fail → re-teach-that-concept → retake-that-concept** loop live in the room; optional teacher struggle-view. This loop is the demo's centrepiece — the visible proof the platform closes the teaching↔learning gap, which is the infrastructure claim to the Minister.

## 8. Open Items / Forward Refs

- **AR-Q1:** `remediation_cycle_cap` default = 2 (tunable per plan).
- **AR-Q2 (RESOLVED):** the remediation re-teach is a tutor invocation — wired in R12 (SPEC-P002) §6, the section-scoped remediation invocation.
- **AR-Q3:** content-ingest check (R12 corpus/ingest) — every concept (section) must carry ≥1 MCQ item or it cannot be assessed; verified at content ingest.
- **AR-Q4:** Finer-than-section concept granularity → Phase-2.

## 8a. As-Built Enumeration Reconcile (S-43 follow-on, code-as-SSoT — no design change)

The mastery *model* (AR-D1/AR-D2) is unchanged; this note reconciles how `getMastery`
ENUMERATES a chapter's concepts to the as-built corpus spine, and rules a question the
prior text left implicit.

- **Concept enumeration = the CURRICULUM spine, not the assessment spine (founder ruling A, S-43).**
  A chapter's masterable concepts are **ALL of its `sections`** (the R34 §3 anchor: concept =
  section; `section_ref` is the cross-table key). `getMastery` enumerates sections by
  `chapter_no` from the certified corpus (`sections`/`chunks`) and LEFT JOINs `concept_progress`
  on `section_ref`. The as-built `modules`/`lessons`/`assessment_items.lesson_id` join is the
  superseded Academy spine and is NOT the concept source. `/v1/mastery/:moduleId` keys on
  `chapter_no`.

- **EVERY section is masterable (founder ruling, S-43) — option A over "MCQ-carrying sections only."**
  A chapter is complete iff EVERY section is mastered, with no averaging and no exclusion of
  un-assessed sections. Rationale: excluding un-assessed sections would re-introduce the
  averaging-gap dishonesty that Locked #6 retired (completeness as a function of authoring
  coverage, not learning). Mastery is total over the certified chapter.

- **AR-Q3 is therefore a HARD PRECONDITION, not a footnote.** Under ruling A an un-assessed
  section (no MCQ `assessment_item`) is permanently un-masterable, so a chapter is not
  completable until EVERY section carries >=1 MCQ. Complete per-section MCQ coverage is the
  AR-Q3 content-ingest obligation (R34 §8 content operation; library-wide it is Stage-4,
  partially outsourceable). The Stage-3 demo proves the loop on ONE fully-covered chapter.

- **`modules`/`lessons` tables** are superseded by the curriculum spine for concept
  *enumeration* (mastery READ), but are RETAINED as the assessment spine: an MCQ
  `assessment_item` belongs to a `lesson` belongs to a `module`. The two spines bridge on
  **`section_ref`** (the R34 §3 anchor) — `assessment_items.section_ref` = `sections.section_ref`
  = `concept_progress.section_ref`. There is no uuid FK between them BY DESIGN; `section_ref`
  is the soft key so curriculum and assessment author independently and meet at the section.
  The mastery WRITE seam (`record_assessment_outcome`) correctly reads `assessment_items` (where
  MCQs live) and derives mastery per `section_ref` — it is NOT rewritten to the corpus spine
  (there are no MCQs in `chunks` to derive from).

- **Module ≡ chapter, made explicit (S-43 follow-on).** The §8a ruling that mastery keys on
  `chapter_no` requires a stable `module → chapter` binding. As-built `modules` carries no
  `chapter_no`, so a `module`'s chapter identity was implicit. Resolved: `modules` gains a
  **`chapter_no int`** column (platform 0063) — one module per chapter, the honest schema
  expression of "module = the unit a chapter's lessons hang under." `chapter_no → module_id`
  becomes a clean indexed lookup the assessment submit/items routes use to resolve the
  `:moduleId` path param (which carries `chapter_no`, per the §8a contract ruling) to the
  module the MCQs hang under. This is a 1-column additive migration; the assessment seam and
  `lessons`/`assessment_items` shapes are unchanged.

- `remediation_cycle_cap` stays **2** (AR-D4) — unchanged.

## 9. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.3.3 | 2026-07-02 | **Study-verification-gate reframe + content bar (S-50).** §1: stripped inherited student-certificate residue; the in-app assessment is a **study-verification gate** (not exam, not certificate) that blocks progression on fail. Three adjacent concepts named + kept distinct (Option-1, aligned to locked ADR-P004 D4 / SPEC-P004 §4): external board exam untouched; institution-issued completion record retained (internal school validation, SPEC-P004); go-live certification distinct. §5: BUILT substrate's B2C certificate path not carried into Edu OS. §2: added AR-D6 content bar (real stem+options; answer-key = governance gate feeding the immutable ledger; P2-faculty authoring, design-time). No change to AR-D1–D5 or ledger immutability. Conforms to ADR-P001 and R02 v0.1.1. | Founder (AG) — with Chief Product Architect |
| v0.3 | 2026-07-01 | **§8a as-built enumeration reconcile (S-43 follow-on, code-as-SSoT) — no design change.** Records founder ruling A: a chapter's masterable concepts = ALL its sections (curriculum spine, `section_ref` anchor; `modules`/`lessons` superseded), and EVERY section is masterable (no un-assessed-section exclusion — preserves the Locked #6 anti-averaging posture). AR-Q3 affirmed as a HARD precondition (complete per-section MCQ coverage to complete a chapter; library-wide = R34 §8 Stage-4 content op). `getMastery` enumerates by `chapter_no`. cap stays 2 (AR-D4). Surfaced by Arc-C discovery: as-built `getMastery` enumerated from the empty academy `lessons` spine. | Founder (AG) — with Chief Product Architect |
| v0.3.2 | 2026-07-01 | **§5a — ledger immutability enforcement + fresh-student re-demo ruling (S-45).** Records the as-built DB enforcement of the append-only `assessment_attempts` ledger (the `learning_state_no_mutate` trigger, `42501` on UPDATE/DELETE) — previously only in Academy reference docs, now in the Edu-OS SSoT as DD evidence. Rules that demo/dev re-runnability is achieved SOLELY by fresh-student provisioning via the ADR-P005 rostering chokepoint; the ledger is never mutated for re-runs. Explicitly REJECTS any `SECURITY DEFINER` reset seam as a backdoor against the immutability invariant. No design change to the mastery model. | Founder (AG) — with Chief Product Architect |
| v0.3.1 | 2026-07-01 | **§8a addendum (S-43): assessment-spine retention + module≡chapter binding.** Clarifies that `modules`/`lessons`/`assessment_items` are RETAINED as the assessment spine (superseded only for mastery *enumeration*); the two spines bridge on `section_ref` (no uuid FK by design); the write seam `record_assessment_outcome` correctly reads `assessment_items` and is NOT rewritten to the corpus. Rules `modules.chapter_no` (platform 0063) as the explicit module≡chapter binding so the assessment submit/items routes resolve the `chapter_no` path param to the module. 1-col additive migration; seam unchanged. | Founder (AG) — with Chief Product Architect |
| v0.2 | 2026-06-20 | Promoted draft→living. Single-source remediation: removed 3 Academy wikilinks (substrate restated BUILT inline); §5 restated without SPEC-AE-001 cross-ref. Renumbered pre-PMO IDs (A1→ADR-P001, A2→ADR-P002, A4→R12 / R21–R23 by context, A5→R12). AR-Q2 resolved (R12 §6). classification → Internal — Authoritative. AR-D1–D5 decision block unchanged. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial draft. Concept-level mastery (concept = section), binary per-concept mastery, targeted remediation loop, bounded cycles (cap 2) + teacher escalation, teacher struggle-visibility. Supersedes SPEC-AE-001 AE-D2 for Edu OS; retains its substrate. Demo slice = 12th-CS chapter. | Founder (AG) — drafted with Chief Product Architect |
