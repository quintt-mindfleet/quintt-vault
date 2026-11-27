---
title: "FDE Programme — Structure and Learning Path"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-programme-purpose-and-promise-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[fde-programme-source-and-review-register-v0.1]]"
  - "[[academy-lesson-experience-and-content-blueprint-v1.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/00_Programme-Definition/fde-programme-structure-and-learning-path-v0.1.md"
tags: [academy, fde, programme-definition, learning-path, locked]
---

# FDE Programme — Structure and Learning Path

**Founder-approved and locked programme definition.** The Founder reviewed and approved the definition and authorised lesson organisation and minimal improvement. Historical references below to this definition being a draft or proposed for review record its earlier authoring state. Open design choices and release gates remain open; approval does not authorise deployment, audio production or learner release.


**Founder-review draft.** The five-stage direction and lesson-first, same-project practice sequence reflect Founder intent. Module titles, unit grouping, lesson allocation, duration and final scenario are proposed for review, not yet an approved migration or complete curriculum.

## 1. Programme sequence

The fixed learning sequence is **foundations → applied AI and agents → enterprise integration → evaluation, safety and observability → commercialisation and value**. Each module first teaches its concepts through written lessons and tutor support, followed by practice applying them to the same fictional application. Basic safety and testing are introduced as needed from the start; F4 develops them in depth. F5 produces project-related artefacts for communicating customer value and adoption, not a promise that the learner will sell a product.

| Module | Learning focus | Project progression after lessons | Existing source to review |
|---|---|---|---|
| 01 — Foundations and Core Engineering | Python, TypeScript/JSON, Git and tests, HTTP, async and models; understand what they do and when to choose them. | Start the fictional problem, create a GitHub repository and use a coding agent to build and run an initial application; understand and verify its structure and changes. | F1: two units, six draft chapters. |
| 02 — Applied AI and Agentic Systems | Task specification, context, structured outputs, retrieval, grounding, tools and agentic control. | Extend the same repository with appropriate applied AI features; check outputs and explain choices. | F2: three units, nine draft chapters. |
| 03 — Enterprise Integration and Architecture | Integration, contracts, identity, boundaries, deployment, infrastructure and resilience. | Extend the application with relevant enterprise patterns and controlled integrations using fictional or otherwise authorised resources. | F3: two units, six draft chapters. |
| 04 — Evaluation, Safety and Observability | Intended-use evaluation, AI/system safety, privacy, observability, release and incidents. | Add or strengthen tests, safeguards, evaluation and operational evidence; explain limits and escalation. | F4: two units, six draft chapters. |
| 05 — Commercialisation and Value | Customer discovery, value, communication, solution delivery and commercialisation; check gaps in positioning, pricing and business models. | Create customer-facing, commercial and project handover artefacts based on the same application. | F5: three units, nine draft chapters; current name is Consulting and Customer Delivery. |

The source strand names and new module names are related but not automatically equivalent. Units are groups within modules and lessons are taught within units. Existing source identifiers remain traceable until an approved crosswalk specifies new names. The indicative F5 name is a working description, not an approved rename.

## 2. Existing units as review candidates

The 12 titles below are descriptive summaries of the current grouping, not new approved lesson titles:

| Module | Existing unit | Current subjects |
|---|---|---|
| 01 | F1.1 | Python; TypeScript/JSON; Git, tests and repeatability. |
| 01 | F1.2 | HTTP services; async and production hygiene; model internals and selection. |
| 02 | F2.1 | Task specification; examples and context; structured outputs. |
| 02 | F2.2 | Ingestion and chunking; embeddings and retrieval; grounded generation. |
| 02 | F2.3 | Retrieval quality; tools and loops; multi-agent patterns and MCP. |
| 03 | F3.1 | Integration patterns; reliability and contracts; identity and authorisation. |
| 03 | F3.2 | Boundaries and deployment; cloud and containers; infrastructure and resilience. |
| 04 | F4.1 | Evaluation from intended use; RAG/agent evaluation; security and privacy. |
| 04 | F4.2 | Logs/metrics/traces; release gates; incident response. |
| 05 | F5.1 | Workflow discovery; process mapping; success criteria and scope. |
| 05 | F5.2 | Communication; objections and change control; value realisation. |
| 05 | F5.3 | Validation; demonstration and executive narrative; handover and retrospective. |

See the individually linked [[fde-programme-source-and-review-register-v0.1|source register]] for the 36 actual chapter titles. Review each for beginner accessibility, technical accuracy, value, safe practice and fit; retain and improve minimally where suitable. Splitting, adding, combining or replacing a chapter requires a reason and review. The existing 36-chapter, 12-unit, 120-hour/200-minute-per-chapter structure is an unvalidated source estimate, not an approved new duration or a guarantee that lesson counts are fixed.

## 3. Proposed standard programme folders

```text
00_Programme-Definition/
01_Modules/Module-01-... through Module-05-.../
02_Practice-and-Application/
03_Assessment-and-Certification/
04_Tutor-and-Language/
05_Faculty-and-Delivery/
```

Within each module, organise units and lessons in a manner consistent with the AG programme standard and the FDE learning path. Practice, assessment, tutor/language and faculty content are separate authoring areas, not copies of AG content. This document creates no module folders or moves; existing FDE sources remain in place. Before any move or rename, inventory inbound references, distinguish source from generated learner packs and migration artefacts, prepare an explicit mapping, preserve history and obtain authorisation for the move. Do not operate database migration scripts.

## 4. Learner experience and evidence

Lesson → understanding and formative exercises → contextual tutor support → guided project practice. The same fictional scenario and learner-owned working project provide continuity, while smaller exercises may be retained where they teach the lesson. The learner learns to state requirements, work with a coding agent, inspect output, execute/test where appropriate, diagnose issues, document decisions and recognise limits. No expectation that the learner builds a full enterprise system independently, or that AI output is safe without checks.

Text is the English master; scripts are authored separately after lesson approval, then regional scripts and prepared audio under later review. No FDE tutor script or audio completeness is asserted. The end assessment is intended to use the project's GitHub repository link and learner-created artefacts; how to review, protect and assess these remains open and subject to the shared requirement for an assigned human assessor.

## 5. Boundaries for future design

Scenario details, repository visibility and access, ability to offer an equivalent accessible submission, controlled practice safeguards, tool availability, language, costs, identity, credentials and data processing require decisions before live use. No public repository, real employer data, customer secrets, external tool or paid service is required by this draft. A lesson may teach cloud or enterprise concepts without claiming the learner has deployed a real production service. Testing of time, learner difficulty and project scope follows content development; no 120-hour outcome is promised.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial programme-definition draft for Founder review; no lesson migration, learner release or implementation authorised. |
| v0.1 | 2026-11-23 | Founder approved and locked the programme definition; lesson organisation and minimal improvement authorised. |
