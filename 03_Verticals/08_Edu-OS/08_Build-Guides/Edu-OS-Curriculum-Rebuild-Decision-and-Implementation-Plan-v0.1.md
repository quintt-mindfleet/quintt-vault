---
title: "Edu OS — Curriculum Rebuild Decision & Implementation Plan"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-08-25
owner: Anand Ganesan (Founder & MD)
engineering_owner: ctopod / Codify Agent
classification: Internal — Authoritative Execution Plan
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-R34-Curriculum-Structured-Format-and-Ingestion-v0.1]]"
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-Frontend-Rebuild-Decision-and-Implementation-Plan-v0.1]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-Build-Sequencing-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P004-B2C-Surface-Excision-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08-Edu-OS/08_Build-Guides/Edu-OS-Curriculum-Rebuild-Decision-and-Implementation-Plan-v0.1.md
tags: [edu-os, curriculum, rebuild, textbook, pdf-to-markdown, assets, hook-block-activity, assessment, ctopod]
---

# Edu OS — Curriculum Rebuild Decision & Implementation Plan

> This record makes the curriculum rebuild durable. It treats the state-published textbook as a governed source artifact and rebuilds the learning design around it; it does not silently rewrite the syllabus, erase provenance, or turn AI-generated material into certified curriculum.

## 1. Decision

EDU OS will create a **fresh instructional curriculum layer** from the state-published textbook source. The existing state syllabus remains the coverage and provenance reference, but the current direct textbook application is not treated as the final EDU OS learning experience. Existing authored lesson mappings and content records become a legacy baseline to be preserved for comparison and rollback, not the product design to extend by default.

The rebuilt lesson is governed by the already-supported EDU OS learning template: **Hook ×1 → [Content Block + Activity Block] ×N → Closing ×1 → Assessment ×1**. “Block” is defined here as the instructional Content Block; Activity Blocks are paired formative comprehension checks. `N` is authored by pedagogical weight, not calculated by an algorithm. The terminal Assessment is the study-verification gate governed by SPEC-P001; it is not a board examination or a certificate path.

This is a parallel workstream to the frontend rebuild. The frontend redesign must consume the stable curriculum contract and render its states, but frontend implementation must not invent or rewrite curriculum content. Curriculum redesign therefore has its own source, authoring, asset, assessment, review, and ingestion gates.

## 2. Why the current approach is insufficient

The attached Class 11 Computer Science English textbook is a 328-page Government of Tamil Nadu publication with five units, eighteen chapters, practicals, tables, figures, activities, workshops, glossary/enrichment material, QR-linked extensions, and end-of-chapter evaluation material [1] [2]. Applying the PDF or a raw text extraction directly to EDU OS would preserve document order but would not create a reliable learning sequence, a section-level mastery contract, or an immersive learner experience.

The current R34 standard already provides the machine-readable spine, provenance/certification model, figure-slot model, and normalization-to-chunking pipeline. It also records a Class 11 Computer Science pilot corpus of 18 chapters, 346 sections, 346 concepts, and 381 chunks. The engineering problem is therefore not “invent a parser from nothing.” It is to add a governed instructional-authoring layer above the normalized source spine and to replace the current lesson content with authored Hook–Block–Activity–Closing–Assessment units while keeping the source and retrieval boundaries honest.

The statement that the existing curriculum is “not properly designed” is treated as a **founder hypothesis and execution premise**, not as an independently validated pedagogical finding. The rebuild must produce evidence through coverage, comprehension, assessment quality, teacher review, learner testing, and retrieval-quality gates rather than relying on subjective redesign claims.

## 3. Scope and non-scope

| Area | In scope | Out of scope for this plan |
|---|---|---|
| Source handling | Acquire, hash, archive, and provenance-stamp the textbook PDF; preserve source page references | Public redistribution or licensing conclusions without qualified rights review |
| Conversion | PDF-to-Markdown extraction, page-furniture removal, column repair, table/figure/QR classification, and clean source Markdown | Treating raw OCR or raw PDF text as production curriculum |
| Structure | Unit → chapter → section → concept spine; source-to-lesson mapping; figure slots and asset manifest | Changing the locked masterable grain without a Strategy proposal |
| Learning design | Hook, variable Content/Activity pairs, Closing, Assessment; explicit objectives and progression | Unbounded author improvisation or opaque AI-generated lessons |
| Activities | Observation, prediction, tracing, code writing, debugging, classification, explanation, transfer, reflection, and software workshops where pedagogically justified | Engagement mechanics that measure or infer behaviour rather than comprehension |
| Assessment | Section coverage, real stems/options, human-certified answer keys, formative checks, and study-verification gates | Board-exam replacement, predictive scoring, or self-issued B2C certification |
| Immersive assets | Source-figure extraction, accessible diagrams, code visualisations, simulations, sandbox tasks, annotated worked examples, and governed AI-generated overlays | Silent replacement of certified source figures; unlabelled AI visuals in the certified retrieval corpus |
| Frontend | Renderer and state support against the stable content contract | Curriculum authoring inside frontend packets |
| Deployment | Local conversion, local ingestion tests, local rendering, and GitHub readiness | Fly.io, hosted database/API, production deployment, or hosted content publication |
| Library scale | Class 11 Computer Science as the first controlled book lane; factory design reusable for later books | Bulk conversion of the entire textbook library before the pilot gates pass |

## 4. Relationship to existing canon

This plan **does not amend locked R34, SPEC-P001, SPEC-P002, SPEC-P003, or any ADR**. R34 remains authoritative for the normalized curriculum spine, provenance/certification, figure slots, corpus boundaries, chunking, embedding, and ingestion mechanics. SPEC-P003 already authorizes the Hook / Content+Activity / Closing / Assessment template. SPEC-P001 remains authoritative for binary concept mastery, complete per-section assessment coverage, real assessment content, human-certified keys, bounded remediation, and teacher escalation.

A canonical proposal to Strategy is required before any implementation does one of the following: changes the masterable grain away from section; replaces the current provenance/certification vocabulary; changes the tutor corpus boundary; makes AI-generated assets part of certified curriculum; changes the formative assessment gate; or changes the state-syllabus coverage obligation. Until then, the rebuild is a new authored layer that conforms to the locked contracts.

## 5. Target content model

The source and authored layers are separate and linked by stable provenance.

| Layer | Required object | Minimum fields | Authority |
|---|---|---|---|
| Source register | `curriculum_source` | board, grade, subject, edition, language, source hash, source URL, rights-review state | Source/provenance record |
| Curriculum spine | unit/chapter/section/concept | source refs, title, objectives, ordinal, section ref, source page range | R34 section grain |
| Lesson design | `lesson` | lesson ref, section refs, template version, authored objectives, prerequisite links | Curriculum authoring layer |
| Hook | `hook_block` | learner problem/context, misconception or question, source refs, asset refs, accessibility text | Hook contract |
| Content pair | `content_block` | explanation, worked example, representation, source refs, asset refs, glossary refs | Content contract |
| Activity pair | `activity_block` | activity type, prompt, expected evidence, hints, answer/rubric, source refs | Formative comprehension contract |
| Closing | `session_closer` | synthesis, retrieval cue, transfer prompt, next-step condition | Closing contract |
| Assessment | `assessment` | item refs, section ref, real stem/options, key, explanation, difficulty rationale, reviewer state | SPEC-P001 gate |
| Asset | `figure_slot` + asset manifest | slot ref, caption, dimensions, type, alt text, provenance, certification state, asset ref | R34/R35 boundary |

Each authored lesson must retain a bidirectional mapping to the source: authored unit/chapter/section → source page and source element, and source element → transformed lesson element or explicit disposition such as “reference-only,” “enrichment,” “assessment-mapped,” or “not carried.” No source material disappears by omission.

## 6. Transformation pipeline

The pipeline is deliberately staged. Mechanical conversion and pedagogical authoring are separate operations so that a design decision cannot hide an extraction defect.

| Stage | Work | Output | Gate |
|---|---|---|---|
| C0 — Source lock | Confirm source identity, hash the local PDF, record source URL and edition, retain immutable archive copy, and open a rights/provenance review state | Source manifest | Identity and custody pass |
| C1 — Mechanical extraction | Extract text, page images, tables, figures, QR regions, and page ranges; retain page-level anchors | Raw extraction package | Page count and asset-count reconciliation |
| C2 — Normalization | Remove page furniture, timestamps, watermarks, and print artefacts; repair column order and OCR word splits; classify front matter and appendices | Clean source Markdown | Normalizer checks and no silent loss |
| C3 — Semantic structure | Recover unit/chapter/section hierarchy; apply canonical chapter-title map; bind figures, tables, activities, workshops, glossary, and native evaluation items | R34-compatible structured source | Section and provenance coverage |
| C4 — Learning design | Transform each pilot chapter into Hook → [Content+Activity]×N → Closing → Assessment; state objectives, prerequisites, misconceptions, and evidence of understanding | Authored lesson Markdown/data | Template completeness and source mapping |
| C5 — Activity design | Add comprehension-first activities: predict, trace, write, debug, classify, explain, compare, transfer, and workshop tasks; attach expected evidence and bounded hints | Activity catalogue | Activity is assessable and not behavioural |
| C6 — Assessment authoring | Ensure every masterable section has at least one real MCQ; produce formative non-gated checks; human-certify every answer key; bind items to section refs | Assessment package | AR-Q3 and AR-D6 pass |
| C7 — Asset and immersion pass | Retain source visuals; create accessible diagrams, code visualisations, simulations, annotated examples, and optional AI overlays with explicit provenance | Asset manifest and rendered previews | Fidelity, accessibility, provenance, and rights review |
| C8 — Curriculum QA | Run source coverage, lesson-template, assessment, asset, accessibility, retrieval-boundary, and learner-review checks | QA report and remediation list | No unresolved critical defect |
| C9 — Ingest and render | Upsert only approved structured content; embed through the canonical in-region path; render locally in the frontend; verify grounded and abstained states | Local release candidate | Local build, retrieval, browser, and proof gates |

The first pass should mechanically normalize the full attached book so the machine is proven at book scale. Pedagogical redesign, immersive enrichment, and assessment certification should then proceed chapter by chapter, beginning with one chapter as the controlled pilot. This is more capital-efficient and safer than asking an authoring team or model to redesign all 328 pages before the transformation contract is proven.

## 7. Immersive learning feature catalogue

The following features are approved as **candidate patterns**, not automatic commitments. Each must earn inclusion by improving comprehension and must have a source mapping, accessibility treatment, and bounded implementation cost.

| Candidate | Appropriate use in Computer Science | Acceptance condition |
|---|---|---|
| Interactive system diagrams | CPU, memory, operating-system, network, and object-oriented relationships | Learner can inspect state transitions; no decorative motion without explanatory purpose |
| Code tracing and state visualisation | Algorithms, flow control, recursion, arrays, and pointers | Trace is deterministic, resettable, and tied to an objective |
| Debugging laboratory | C++ syntax, control flow, functions, arrays, and classes | Sandboxed execution; no hidden network access; error feedback is explanatory |
| Predict-before-reveal | Generations, number systems, algorithms, and security decisions | Learner prediction is a comprehension check, not a behavioural score |
| Worked-example layers | Binary conversion, logic gates, recursion, and program execution | Each layer maps to source and can be skipped or revisited |
| Scenario simulation | Cybersecurity, ethics, operating systems, and abstraction | Scenario exposes a concept trade-off; no predictive inference about the learner |
| Accessible visual annotations | Figures, tables, QR-linked extensions, and diagrams | Alt text, keyboard path, captions, and source provenance are present |
| Retrieval and transfer cards | Closing and revision moments | Cards reinforce concepts and do not replace section assessment coverage |

## 8. Definition of done

The curriculum rebuild is not green because Markdown exists. A chapter is green only when all of the following are true:

1. The source PDF and source hash are recorded, and every source chapter/section/figure/table/activity/evaluation item has a disposition.
2. Clean Markdown preserves section order, source page anchors, tables, captions, glossary/enrichment boxes, workshops, and native assessment mappings without print-furniture contamination.
3. Every authored lesson satisfies the mandatory Hook / variable Content+Activity / Closing / Assessment template, with explicit learning objectives and source links.
4. Every masterable section has at least one real assessment item with a human-certified key; short-answer or open activities remain formative unless a locked specification says otherwise.
5. Every extracted or generated asset has an asset ID, alt text, caption, provenance, certification state, and source/licensing review state.
6. The tutor corpus contains only approved `certified_source` / `normalized` curriculum text; AI-generated visual overlays are not silently presented as certified curriculum.
7. Retrieval tests show section-scoped grounding, correct abstention, no assessment-apparatus contamination, and no cross-chapter leakage.
8. Local frontend rendering verifies the intended learner journey and failure states: loading, empty, refusal, abstention, citation, assessment, remediation, escalation, and error.
9. A human curriculum reviewer and a subject-matter reviewer sign off the pilot chapter before the factory is used for the next chapter.

## 9. Implementation ownership and work items

| Work item | Owner | Depends on | First evidence |
|---|---|---|---|
| CR-0 Source manifest, hash, custody, and rights-review state | ctopod + Strategy/legal reviewer | Attached PDF and source URL | Source manifest |
| CR-1 Full-book mechanical PDF-to-Markdown and asset extraction | Codify Agent | CR-0 | Extraction inventory and page/asset reconciliation |
| CR-2 Normalizer and structural parser hardening | Codify Agent | CR-1; R34 | Normalized Markdown and parser report |
| CR-3 Chapter/section/source mapping | ctopod + curriculum author | CR-2 | Coverage matrix |
| CR-4 Hook–Block–Activity–Closing lesson authoring | Curriculum author + ctopod | CR-3; P003 | Pilot chapter lesson package |
| CR-5 Assessment authoring and human key certification | Curriculum author + faculty reviewer | CR-4; P001 | Per-section assessment ledger |
| CR-6 Immersive asset and accessibility pass | ctopod + design/asset lane | CR-4; R35 when authored | Asset manifest and preview set |
| CR-7 Ingest, retrieval, frontend render, and local proof | Codify Agent | CR-5/CR-6; frontend contract | Local release-candidate proof pack |
| CR-8 Chapter promotion and factory rollout | ctopod + reviewer | CR-7 pilot gate | Promotion decision and next-chapter packet |

The work items are a **post-build curriculum track**, not a retroactive reopening of the already-recorded backend/frontend build gates. They must, however, trigger frontend revalidation when the structured lesson contract or source content changes.

## 10. Immediate next action

The immediate next action is **CR-0 / Packet C0: source manifest and baseline lock**. It must record the source URL, Google Drive file identity, local PDF SHA-256, page count, edition metadata, source archive location, rights-review state, and initial chapter/asset census. No lesson authoring or asset generation should begin until this manifest is committed.

After CR-0, execute CR-1 mechanically across the full book, then use one selected chapter as the pedagogical pilot. The pilot chapter should be chosen from the first unit only after the source coverage and extraction report is available; do not choose it based on visual appeal alone. The pilot gate is the point at which AG and the subject reviewer decide whether the Hook–Block–Activity–Closing–Assessment pattern is producing better comprehension rather than merely a more attractive interface.

## 11. Risks and explicit challenges

The main risk is confusing **visual immersion with learning improvement**. Interactive diagrams, simulations, and generated illustrations can increase production cost without improving mastery. Every enrichment must therefore state the concept, learner action, expected evidence, and removal test: if removing the feature does not reduce comprehension, it does not belong in the first version.

The second risk is converting the state textbook into a proprietary-looking product without a defensible provenance and reuse position. The plan therefore keeps the source archive, source hash, page anchors, certification states, and rights-review state explicit. This is a control requirement, not a legal conclusion; a qualified reviewer must determine what may be redistributed publicly.

The third risk is authoring all 328 pages before the pipeline is proven. The staged approach avoids that capital trap: normalize the full source mechanically, but fully redesign and certify one pilot chapter first. The factory is built once; chapter promotion is evidence-driven.

The fourth risk is breaking the existing mastery and retrieval contracts while improving content. Section refs, concept identity, assessment coverage, chunk boundaries, citation surfaces, and curriculum access must remain stable unless a canonical proposal is accepted. Curriculum content may be fresh; governance and data contracts are not casually fresh.

## 12. Status

- **Decision:** Curriculum rebuild added as an active parallel EDU OS workstream.
- **Current source:** Class 11 Computer Science English, Government of Tamil Nadu, 2024 reprint lineage, 328-page attached PDF.
- **Current pipeline baseline:** R34 structured format and ingestion standard; existing Class-11-CS pilot corpus and figure-slot model are reusable infrastructure.
- **Current content posture:** Existing authored curriculum is legacy baseline; fresh lesson authoring is required.
- **Current gate:** CR-0 / Packet C0 source manifest and baseline lock.
- **Deployment posture:** Local/GitHub only; no hosted or production publication.
- **Curriculum redesign:** separate from frontend implementation, but frontend and curriculum contracts must converge before learner-surface completion.

## References

[1]: https://www.tntextbooks.in/p/11th-books.html "Tamilnadu 11th New Books — source index page"
[2]: https://drive.google.com/file/d/18B_iG_TVKwD1WXtwtyXZXNe8KRbcKm3r/view "11th Computer Science English-medium PDF source link"

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-08-25 | Initial durable curriculum rebuild decision and implementation plan. Records the state-textbook source posture, fresh pedagogical layer, Hook–Block–Activity–Closing–Assessment template, PDF-to-Markdown and asset pipeline, immersive candidate patterns, assessment and governance gates, staged ownership, risks, and CR-0 next action. | Brain / ctopod with Founder direction |

*This record is an execution plan. It does not authorize public redistribution, canonical changes, code changes, asset generation, or deployment by itself; each work item requires its own discovery, assertions, commit, verification, and push.*
