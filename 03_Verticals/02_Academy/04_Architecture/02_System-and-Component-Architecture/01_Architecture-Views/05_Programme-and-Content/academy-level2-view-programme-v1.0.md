---
title: "Academy Level 2 — Programme and Content architecture view"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-level2-view-programme-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-programme-and-content-architecture-v1.3]]", "[[academy-lesson-experience-and-content-blueprint-v1.1]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/01_Architecture-Views/05_Programme-and-Content/academy-level2-view-programme-v1.0.md"
tags: [academy, architecture, navigation, level-2, locked]
---

# Programme and Content — Level 2 view

This **Founder-approved Level 2 architecture view** synthesises existing source-linked system and component responsibilities at stated scope (D-481); its linked grouped trace is not exhaustive reconciliation or evidence of implementation.

**Related Level 2 architecture documents:** [[academy-l2-lesson-delivery-and-content-lineage-v1.0]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0]], [[academy-l2-organisation-seats-and-entitlements-v1.0]].

**Approved architecture (D-474):** [[academy-l2-programme-content-change-and-localisation-v1.0]].

**Approved Level 2 architecture (D-477):** [[academy-l2-ordered-lesson-content-boundaries-v1.0]].

**Approved Level 2 architecture (D-479):** [[academy-l2-ag-completion-and-fde-study-gates-v1.0]], [[academy-l2-learning-continuity-and-media-recovery-v1.0]].

**Approved Level 2 architecture (D-480):** [[academy-l2-content-release-dependency-and-withdrawal-v1.0]].

## Level 2 programme and content architecture — approved at stated scope

[[academy-programme-and-content-architecture-v1.3|Programme and Content]], [[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Blueprint]] and [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] govern meaning and access. This view connects the approved sources once across SYS-04/05/06/07/11; it does not create a separate curriculum or replace approved AG/FDE lessons and scripts.

1. **Programme authority and structure:** Quintuple governs AG/FDE curriculum, faculty and assessment. CMP-09 relates approved programme, capability, modules, lessons and ordering; FDE may have units, while assessment/project evidence may span lessons. No general prior AI/governance knowledge for AG or coding knowledge for FDE learner entry is imposed. CMP-08 verifies full AG completion before FDE study beyond preview; certificate can be pending.
2. **Source and author:** Distinguish source evidence/rights, approved English written lesson, separately approved English Tutor script, practice and protected formal/faculty material. English written content is the master meaning; a conflicting script is reviewed rather than silently overriding it. Proposed ordered-step vocabulary and authoring categories remain proposals, not an approved schema or a new curriculum. CMP-09 tracks applicable source, version, review and release authority.
3. **Deliver and retrieve:** CMP-10/26 deliver the approved version in the programme-defined sequence after identity and entitlement checks. CMP-14 retrieves only explicitly approved and independently authorised material for the relevant persona and task. Formal answer keys, private assessor instructions, unrelated organisation data and internal vault material are not ordinary Tutor knowledge; metadata or location alone does not enforce access.
4. **Media and localisation:** The Founder's team generates, QCs and approves prepared audio from approved scripts; Founder uploads approved `Audio/` output under the stated process, without overwriting earlier files. Separate source-script version and audio revision. Written English and prepared English audio are required for first release. Regional scripts/audio are later work, with meaning, language and audio quality reviewed; Edge-TTS.com operator, terms, rights and geography remain unverified.
5. **Change and correction:** A report or AI suggestion enters authorised human review, not automatic rewriting. Assess a substantive change's effects on lessons, scripts, practice, corpus, translations, audio, assessment and learners; obtain Founder or explicitly delegated content-authority approval. Appropriately withdraw materially wrong content from future use, retain lineage and handle learner version transition/notice through an approved process. Do not assume every asset must regenerate.
6. **Review and release boundaries:** Capability, accuracy, teaching, language/audio, assessment/access and approval/lineage require appropriate evidence and human authority. An audio upload or existing file is not a completed release gate. SYS-07 protects formal standards and human assessment, SYS-09 traces relevant decisions, and SYS-11 offers independently controlled future data/file interfaces.

See [[academy-l2-ordered-lesson-content-boundaries-v1.0|ordered lesson boundary]], [[academy-l2-content-release-dependency-and-withdrawal-v1.0|release dependencies]] and [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|corpus admission]] for source-derived detail. Exact identifiers, supported step types, transition rules, reviewer capacity, provider terms, publication mechanism and accessibility criteria remain open. No content generation, ingestion, upload, test or release is claimed.

## Foundational inputs and draft traces

- [[academy-programme-and-content-architecture-v1.3|Programme source]] → [[academy-foundation-l2-l4-trace-programme-v0.1|Level 2/4 trace and open findings]]
- [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint source]] → [[academy-foundation-l2-l4-trace-blueprint-v0.1|Level 2/4 trace and open findings]]
- [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus source]] → [[academy-foundation-l2-l4-trace-corpus-v0.1|Level 2/4 trace and open findings]]

## Mapped responsibilities

| Source section | Requirement grouping | Logical systems and component navigation |
|---|---|---|
| [[academy-programme-and-content-architecture-v1.3|Programme]] §2–3 | AG and FDE have programme-specific objectives; verified full AG completion gates FDE study beyond free preview. | [[academy-level2-system-04-index-v0.1|SYS-04]] / [[academy-level2-components-system-04-index-v0.1|CMP-06, CMP-08]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] §4 | Separate source evidence, curriculum, teaching assets, practice, protected assessment and internal drafts. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-14]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] §5–6 | English written lessons authoritative; derive versioned scripts and prepared audio; controlled translation and media. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] §7–8 | Quality, approval, traceability and authorised content change; assess impacts and preserve versions. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §2–6 | Use governed lesson phases and fixed programme sequence with appropriate practice and learner control. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10, CMP-26]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §7–9 | Examples are illustrative; FDE activity and ordered content follow approved curriculum, not dynamic redesign. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §10 | Keep written English, Tutor script and audio lineage, preserving versions and continuity. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-10]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] §11–13 | Distinguish learner context, protected assessment and authorised content publication. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09, CMP-26]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §1–2 | Tutor uses authorised programme material and permitted general knowledge with appropriate source boundaries. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13, CMP-14]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2 | Exclude unapproved, unpublished and protected assessment materials from ordinary Tutor knowledge. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09]]; [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-14]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2 | Persona knowledge, independent tool permissions, and Founder review of every denied request. | [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11, CMP-12]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-19]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] §2–4 | Human-approved corrections, withdrawal, version lineage and scoped allow/deny safety evidence. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-25]] |

The corpus boundary and lesson blueprint appear in all applicable views without copying their source files. Level 4 requirements remain in their current authoritative locations, referenced from the linked traces; Level 4 organisation is not performed in this Level 2 work. Any genuinely missing responsibility or conflict is an open finding to discuss with the Founder, not permission to redraft.

## Approved logical system architecture files

The actual approved files are stored once in their respective Level 2 system folders; these links do not imply exclusive ownership by this foundation.

- [[academy-sys-01-identity-access-architecture-v1.0|SYS-01 system architecture]]
- [[academy-sys-02-persona-workforce-architecture-v1.0|SYS-02 system architecture]]
- [[academy-sys-04-programme-entitlements-architecture-v1.0|SYS-04 system architecture]]
- [[academy-sys-05-content-delivery-architecture-v1.0|SYS-05 system architecture]]
- [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|SYS-06 system architecture]]
- [[academy-sys-07-assessment-faculty-architecture-v1.0|SYS-07 system architecture]]
- [[academy-sys-08-support-governance-architecture-v1.0|SYS-08 system architecture]]
- [[academy-sys-09-trace-safety-architecture-v1.0|SYS-09 system architecture]]
- [[academy-sys-11-infrastructure-operations-architecture-v1.0|SYS-11 system architecture]]

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Added direct links to relocated approved system architecture files. |
| v0.1 | 2026-11-23 | Linked additional source-derived Level 2 drafts for review. |
| v0.1 | 2026-11-23 | Linked next batch of source-derived Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked new source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Expanded this navigation into a substantive source-linked Level 2 architecture view for Founder review. |
| v1.0 | 2026-11-23 | Founder approved this view at stated scope (D-481); open decisions and unexecuted checks remain. |
