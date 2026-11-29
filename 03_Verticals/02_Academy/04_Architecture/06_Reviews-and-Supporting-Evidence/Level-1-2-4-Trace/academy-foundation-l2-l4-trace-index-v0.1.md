---
title: "Academy — Foundational architecture Level 2 and 4 trace index"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-pmo-authoring-dashboard-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-1-2-4-Trace/academy-foundation-l2-l4-trace-index-v0.1.md"
tags: [academy, architecture, trace, level-2, cross-cutting, draft]
---

# Foundational architecture → Level 2 and Level 4 coverage review

The Founder requested validation of the nine documents in the foundational folder against logical systems/components (Level 2) and cross-cutting governance, safety, privacy, observability, traceability and evaluation (Level 4). This batch is **draft for Founder review**. It is a topic/section-level responsibility trace, not a complete clause-by-clause reconciliation, independent security review, a passed gate or evidence that controls operate. Later decisions and specific controlled amendments continue to govern; no locked source or programme/script input is amended.

## Results

- Nine source documents reviewed, including seven named domain architectures, the corpus boundary and the lesson blueprint. Their presence in the foundation folder does not change their original status or turn the latter two into newly approved architecture documents.
- Every reviewed source has **at least one identified Level 2 responsibility and cross-cutting evidence**. This is not proof every source obligation or Level 4 class is fully covered. Each trace lists requirement groupings and specific unresolved checks. The evidence is the approved integrated Level 2 register §6 and relevant existing requirement documents, with IDs where available.
- The mapping **does not yet justify that exactly 11 systems and 26 components are sufficient**. In particular, privileged/admin policy operations, consent/retention, content publishing/correction, persona/model lifecycle, notice handling and evidence/incident recovery need finer-grained trace before concluding whether a component or a controlled amendment is missing. Do not add systems by assumption or use topic counts as closure.
- Authorisation/isolation has a logical owner across SYS-01/03 and an EP policy direction, but the B2C tenant representation, full action/role matrix and technical enforcement remain open. The approved independent PostgreSQL and non-database enforcement requirements are not implemented here.
- Evidence of Level 4 requirements is distinct from evidence of enforcement: metric definitions and candidate tests are not live, no tests executed, thresholds/owners/legal retention/provider choices remain open. Evaluation evidence covers a selected Lumi authoring cohort, not all Academy capability evaluations.

| Foundation / boundary source | Trace |
|---|---|
| [[academy-authorization-architecture-v1.2|Authorization]] | [[academy-foundation-l2-l4-trace-authorization-v0.1|6 requirement groupings]] |
| [[academy-operating-architecture-v1.1|Operating]] | [[academy-foundation-l2-l4-trace-operating-v0.1|5 requirement groupings]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] | [[academy-foundation-l2-l4-trace-persona-v0.1|6 requirement groupings]] |
| [[academy-learning-experience-architecture-v1.2|Learning]] | [[academy-foundation-l2-l4-trace-learning-v0.1|5 requirement groupings]] |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Blueprint]] | [[academy-foundation-l2-l4-trace-blueprint-v0.1|4 requirement groupings]] |
| [[academy-programme-and-content-architecture-v1.3|Programme]] | [[academy-foundation-l2-l4-trace-programme-v0.1|4 requirement groupings]] |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus]] | [[academy-foundation-l2-l4-trace-corpus-v0.1|4 requirement groupings]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] | [[academy-foundation-l2-l4-trace-assessment-v0.1|6 requirement groupings]] |
| [[academy-tutor-architecture-v1.2|Tutor]] | [[academy-foundation-l2-l4-trace-tutor-v0.1|6 requirement groupings]] |

## Status and next action

Use the nine trace files as the initial map. Next perform a fine-grained clause/action and failure-path comparison against the Level 2 register, the system designs and existing Level 4 controls, beginning with authorisation and tenant isolation. Where evidence is insufficient, identify a specific missing responsibility/control and classify whether it belongs in an existing specification, a controlled architecture amendment, or an actual new component; do not assume any of these outcomes. This batch does not determine Level 3–5 completeness, table counts, repository boundaries, release or development authority.

**Method and limits:** inspected the nine current source documents, integrated system/component register §6 and cited cross-cutting source tables/sections. Requirement rows deliberately group related source sections; not every matrix cell, 16 teaching-style rule, approved lesson, exception or later decision is individually traced. Source files remain locked and byte-preserved; the prior [[academy-top-down-authoring-coverage-audit-v0.1|selected downstream audit]] is useful supporting evidence, not completeness proof. No independent expert or human review occurred.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked level 1 to level 2 and level 4 coverage review; no approval or implementation. |
