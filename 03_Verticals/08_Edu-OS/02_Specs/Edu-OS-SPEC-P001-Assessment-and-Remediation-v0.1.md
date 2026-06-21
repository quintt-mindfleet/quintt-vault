---
title: "Edu OS — Assessment & Remediation (Concept-Level Mastery)"
type: vertical-kb
status: locked
version: v0.2
last_updated: 2026-06-20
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

This spec rules the Edu OS **formative** assessment model: concept-level mastery and targeted remediation. It **adopts** the built Assessment Engine substrate (SPEC-AE-001) — apparatus delivery, server-side MCQ grading, the append-only `assessment_attempts` ledger, the two-gate separation, the certificate path — and **replaces only its formative mastery model** (AE-D2: the 95% module-average gate with unlimited retries), which the locked Edu OS decision retires as pedagogically unsound. It inherits ADR-P001 (DPDP/comprehension-only) and ADR-P002 (`student`, `faculty` roles; the tutor Capability = corpus boundary). It does **not** author DDL (that is R21/R23) and does **not** touch the summative/certification path.

## 2. Decisions (locked this spec)

- **AR-D1 — Concept = curriculum section.** A "concept" is the section the item already tags (`section_ref` / H2–H3 heading). No new tagging: every item already carries `section_ref`. Finer (learning-objective) granularity is a Phase-2 refinement.
- **AR-D2 — Binary per-concept mastery.** A concept is **mastered** when *every* MCQ item tagging that concept has a correct best-attempt. A module/chapter is **complete** when *all* its concepts are mastered. This retires the 95% module-average — which tolerated gaps by averaging across a whole chapter.
- **AR-D3 — Targeted remediation.** A failed concept triggers a *remediation cycle*: the tutor re-teaches **only that concept** (section-scoped, corpus-bounded — the ADR-P002 tutor Capability), and the student retakes **only that concept's items**. The whole chapter is never re-taught or re-taken.
- **AR-D4 — Bounded remediation.** Remediation cycles per concept are capped (`remediation_cycle_cap`, default **2**; configurable per tenant plan). On exhaustion, the concept is marked `escalated` and surfaced to the teacher. This retires unlimited retries.
- **AR-D5 — Teacher-in-the-loop.** Faculty get concept-level **struggle visibility** (which concepts a student/cohort is remediating or escalated on, scoped to their cohort/section per ADR-P002 Scope), receive the exhaustion escalation, and may intervene or override (e.g., mark mastered after manual help). Routine remediation runs automatically; the human is surfaced only the cases that need them.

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
ledger, and the entire summative/certificate path. The retired piece is the 95% module-average
gate (Locked #6); this spec is the Edu OS go-forward for formative mastery.

## 6. DPDP / ADR-P001 Alignment

Concept mastery and "struggle" are **comprehension signals** (permitted); the re-teach is curriculum-scoped; there is **no behavioural inference** anywhere in this model. Teacher visibility is comprehension data. Aggregate concept-mastery (de-identified) is the natural outcomes feed to ADR-P001's aggregate-only government channel — never individual cross-institutional records.

## 7. Minister Demo Slice

The 12th-CS chapter; concepts = its sections (already tagged); per-concept binary mastery; the **fail → re-teach-that-concept → retake-that-concept** loop live in the room; optional teacher struggle-view. This loop is the demo's centrepiece — the visible proof the platform closes the teaching↔learning gap, which is the infrastructure claim to the Minister.

## 8. Open Items / Forward Refs

- **AR-Q1:** `remediation_cycle_cap` default = 2 (tunable per plan).
- **AR-Q2 (RESOLVED):** the remediation re-teach is a tutor invocation — wired in R12 (SPEC-P002) §6, the section-scoped remediation invocation.
- **AR-Q3:** content-ingest check (R12 corpus/ingest) — every concept (section) must carry ≥1 MCQ item or it cannot be assessed; verified at content ingest.
- **AR-Q4:** Finer-than-section concept granularity → Phase-2.

## 9. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-06-20 | Promoted draft→living. Single-source remediation: removed 3 Academy wikilinks (substrate restated BUILT inline); §5 restated without SPEC-AE-001 cross-ref. Renumbered pre-PMO IDs (A1→ADR-P001, A2→ADR-P002, A4→R12 / R21–R23 by context, A5→R12). AR-Q2 resolved (R12 §6). classification → Internal — Authoritative. AR-D1–D5 decision block unchanged. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial draft. Concept-level mastery (concept = section), binary per-concept mastery, targeted remediation loop, bounded cycles (cap 2) + teacher escalation, teacher struggle-visibility. Supersedes SPEC-AE-001 AE-D2 for Edu OS; retains its substrate. Demo slice = 12th-CS chapter. | Founder (AG) — drafted with Chief Product Architect |
