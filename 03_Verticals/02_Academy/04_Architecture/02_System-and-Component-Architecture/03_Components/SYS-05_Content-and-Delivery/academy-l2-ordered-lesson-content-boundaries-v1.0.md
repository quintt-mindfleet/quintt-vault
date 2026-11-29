---
title: "Academy Level 2 — Ordered lesson content boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-ordered-lesson-content-boundaries-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-lesson-experience-and-content-blueprint-v1.1]]", "[[academy-programme-and-content-architecture-v1.3]]", "[[academy-l2-lesson-delivery-and-content-lineage-v1.0]]", "[[academy-l2-programme-content-change-and-localisation-v1.0]]", "[[academy-l2-corpus-admission-and-scoped-retrieval-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-ordered-lesson-content-boundaries-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Ordered lesson content boundaries

> **Founder-approved at stated scope (D-477).** Adds source-derived logical detail without amending locked sources or authorising data access, implementation or release. Candidate checks are not test results.

## Source and identified detail

[[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Blueprint]] §§3–6, 8–9 and 11–13 distinguishes the approved guided sequence from proposed authoring vocabulary and contract details. [[academy-l2-lesson-delivery-and-content-lineage-v1.0|Lesson delivery and lineage]] defines the main handoffs, but does not set out the ordered authoring boundary, candidate information categories or how the blueprint's proposed step types stay distinct from approved programme rules. This draft provides that Level 2 logical detail for CMP-09/10/26; it is **not** a schema, mandatory format, approved contract or change to an approved lesson/script.

## Ordered content boundary

| Boundary | Logical responsibility | Constraint |
|---|---|---|
| Programme to lesson | CMP-09 relates an approved programme, its modules and lessons, capability objectives and required order. FDE may also have units; capability and assessment evidence may span lessons/modules. | Programme-specific approved structure and content govern; do not silently rename or reorganise lessons. Fixed order is not automatically a time lock, pass mark or required number of screens. |
| Required and optional activity | CMP-09 records the programme-defined sequence and which activities are required or optional when the programme defines them; CMP-10/26 present them in the approved order. | Relevant teaching precedes practice. Learners may revisit within entitlement and programme rules. Optional practice or an AI conversation cannot silently become a prerequisite. Exact progression, unlocking and failure handling remain open. |
| Style and support within a step | CMP-13 may provide authorised explanations, questions, examples, hints or further practice appropriate to that activity; CMP-03/14 independently check access to context and material. | Tutor adapts help within the step but does not skip, add or rearrange required learning, alter formal assessment rules, decide formal passing or issue a certificate. Formal hints are programme-governed. |
| Candidate authoring information | In a future reviewed content-authoring contract, relate stable identities/order, language, version and review/publication state, objective/capability references, step content/instructions, required/optional and practice/formal designation, provenance/rights/review and media/script/assessment lineage. | These are **proposed categories subject to review**, not approved field names or a database/API design. Visibility classification must be backed by independent access checks. Learner personal data is not authored into curriculum files. |
| Candidate step vocabulary | The blueprint lists opening hook, learning purpose, content block, worked example, Tutor interaction, practice, lab/code practice, understanding check, application/project contribution and closure. CMP-09 may represent an approved lesson's actual learning intent without forcing a separate screen or table for each type. | The vocabulary and illustrative examples are proposals, not a commitment to support every type at launch or permission to change existing lessons. Specialised types require controlled learning/impact review. |
| Labs and code | For an approved FDE activity, represent its learning purpose and controlled handoff to the learner's separately authorised local work. | Do not assume coding for AG or previous coding knowledge for FDE entry; do not assume an Academy-hosted sandbox or authorise execution. Environment, isolation, secrets/data, cost, failures and alternatives remain open. |
| Publication and correction | CMP-09 links approved English lesson and separate scripts/media to source and release; SYS-07 reviews relevant assessment impact. CMP-10 serves only the authorised version. | Changes follow authorised human impact review and decision; do not silently move a learner to another version, regenerate everything or change formal assessment conditions. Earlier approved material stays protected. |

## Candidate checks and decisions

Candidate checks, **not executed**: author-defined order versus delivered order; undefined step type handled without assuming launch support; optional activity does not block required progression; approved versus proposed content is distinguishable; source/script/audio version alignment; formal designation and advance disclosure; access denial to protected assessment; no private learner content in curriculum files; and learner-version handling on correction. Exact format, IDs, validators, publication authority, supported types, language fallback, accessible presentation, activity rules and version transition remain open. No database, content ingestion, code execution or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundaries; open decisions and candidate checks remain. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-477); open decisions and unexecuted checks remain. |
