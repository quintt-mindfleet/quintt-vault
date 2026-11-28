---
title: "Academy — Foundational Architecture Inventory and Gap Assessment"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-foundational-architecture-inventory-and-gap-assessment-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related:
  - "[[academy-pmo-master-index-v0.1]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.4]]"
  - "[[academy-architecture-reconciliation-register-v0.1]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[academy-mindfleet-persona-foundation-brief-v1.0]]"
  - "[[academy-persona-function-interaction-matrix-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/academy-foundational-architecture-inventory-and-gap-assessment-v1.0.md"
tags: [academy, pmo, architecture, inventory, reconciliation, approved]
---

# Academy — Foundational Architecture Inventory and Gap Assessment

> **Founder-approved working authoring plan, not a completed audit or approved architecture.** The Founder approved this inventory and its working sequence: an Academy operating architecture and a shared persona foundation, targeted reconciliation of existing authorities, and completion of required foundations before detailed system/component architecture. The inventory remains open to gaps discovered in review. It does not approve unwritten architectures, change locked sources, authorise a repository action, or permit development, infrastructure, deployment or release.

## 1. PMO sequence and meaning of the layers

The [[academy-pmo-master-index-v0.1|PMO Master Index]] places **A10, reconciliation of approved architecture**, before **A11, system and component architecture**, followed by specifications, data and contracts, and build/test guidance. The Founder clarified that the required foundational architecture inventory should be completed and its sources reconciled before A11 is detailed. PMO and governance remain ongoing and a discovered conflict can require returning to an earlier layer. ADRs capture material decisions alongside the work; they do not silently amend locked sources.

| Layer | Purpose | Examples of work, not approved document titles |
|---|---|---|
| Foundational architecture | Define Academy's domains, accountable roles, principles, relationships and policy boundaries. | Academy operating foundation, shared persona principles, existing authorization and learning foundations. |
| System and component architecture (A11) | Decompose approved foundations into system responsibilities, component boundaries and interactions. | Platform and persona system boundaries; integration and failure flows. |
| Specifications | Define observable requirements, exceptions and acceptance criteria for capabilities. | Support requests, learning progression and assessment workflows. |
| Data models and contracts | Define data structures, lifecycles, APIs and tool/service interfaces against approved requirements. | Entities, content mapping and scoped requests. |
| Engineering, operations and release | Describe later build, testing, operational readiness and controlled release. | Local build guidance, test evidence and recovery procedures. |

Infrastructure selection, database schema, concrete APIs and tool implementation are not counted as separate foundational architectures merely because they will be needed later. No strict technological deployment structure is selected by this inventory.

## 2. Existing approved foundations and related authorities

This is a focused classification of sources checked for this assessment, **not** a source-by-source audit of every vault authority. Their approval does not prove implementation or close open issues.

| Approved source | Existing foundation | Review triggered by current scope |
|---|---|---|
| [[academy-authorization-architecture-v1.1-superseded-2026-11-23|Authorization Architecture v1.1]] | Roles, scopes, permission conditions and support boundaries. | Compare specific persona identities, independent tool/handoff checks, Founder denial review and kill switch with existing permission and exception rules. Propose changes only where needed. |
| [[academy-learning-experience-architecture-v1.2|Learning Experience Architecture v1.1]] | Governed learner journey, learning and human involvement. | Check named persona handoffs, free versus paid experience and support against approved journeys. |
| [[academy-tutor-architecture-v1.2|Tutor Architecture v1.1]] | Tutor teaching, grounding, memory, human oversight and evaluation. | Check Lumi's relationship to other personas, use of tools, disclosure and current scope without weakening teaching or assessment. |
| [[academy-programme-and-content-architecture-v1.3|Programme and Content Architecture v1.1]] | Programme structure, content layers, access and controlled change. | Check the conceptual interaction between approved content and persona roles, including scoped audits and source lineage. |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment and Certification Architecture v1.1]] | Assessment, evidence, human decisions and certificates. | Verify persona help, role boundaries and evidence privacy do not contradict disclosed assessment rules or human decisions. |
| [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus and Persona Knowledge Boundary v1.1]] | Approved teaching foundation, permissible general model knowledge and source-to-production boundaries. | Check that the new persona foundation and function access preserve this boundary; technical retrieval design remains later work. |
| [[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Experience and Content Blueprint]] and [[academy-lesson-and-tutor-delivery-decision-v1.1|Lesson and Tutor Delivery Decision]] | Approved lesson-experience and delivery foundations/decisions. | Check persona wording, paid/free experience, written/audio delivery and continuity; they are not proposed new architectures. |
| [[academy-governance-ethics-privacy-security-requirements-v0.3|Governance Requirements]] | Locked governance, ethics, privacy, security, assessment and release requirements. | Compare advisory Pris, trace records, human support and incident rules; assess appropriate privacy/legal review and scoped amendments if needed. It is not silently renamed or replaced. |
| [[academy-product-scope-and-first-release-boundary-v0.4|Product Scope v0.2]] and [[academy-mindfleet-persona-foundation-brief-v1.0|Persona Foundation Brief]] | Approved product scope and conceptual persona direction, respectively. | Scope includes Orbi, Pris, Nex and human-support route; brief is conceptual, not a detailed platform architecture or blanket amendment. Reconcile any stale references through the applicable process. |

The [[academy-architecture-reconciliation-register-v0.1|approved reconciliation register]] is a starting register, not proof of completed reconciliation. Its historical findings must be checked against later approved amendments rather than blindly treated as either open or resolved. Legacy technical ADRs and inherited canon require individual review; older MVP code and specifications are historical context, not a fresh-build blueprint.

## 3. Foundational architecture proposals and gaps

| Candidate | Why it is needed | Proposed boundary | Status / next review |
|---|---|---|---|
| **Academy Operating Architecture** | No single checked current document explicitly provides the requested Academy-wide architectural map linking domains, human authority, AI responsibilities and governance. The approved product vision and scope answer what and why, but do not replace this proposed cross-domain foundation. | Define Academy domains and their relationships: learning, programmes/content, assessment/certification, learner and organisation relationships, faculty, support, governance and persona responsibilities. Link existing foundations rather than rewriting them. Do not design component topology, infrastructure, database schemas, APIs or individual workflows. | Founder directed this foundation; title, detailed contents and final draft require review and approval. Check all relevant locked sources before authoring; no architecture has yet been approved under this title. |
| **Persona Foundation Architecture** | The approved conceptual brief and draft interaction matrix establish direction and examples, but are not the requested detailed foundational authority for shared persona identity, responsibility and oversight. | Define shared identity, purpose, charter, role and authorisation principles; human reviewer, governed collaboration, denial and escalation, audit and kill-switch principles; distinguish common MindFleet capabilities from Academy-specific permissions. Preserve existing approved authorities. No model routing design, tool contracts, component decomposition or repository build. | Founder directed one shared persona foundation, not one foundation per persona. Detailed scope, source reconciliation and approval remain open. |
| **Support, Ethics and Masterpod governance coverage** | Current first-release scope includes Orbi, Pris and Nex, while authorization and governance sources predate many persona decisions; the degree of required change needs clause-level review. | Compare persona foundation and scope against existing authorization/governance; handle any true gaps through a scoped amendment. Check whether a distinct additional foundation is needed only after this review. | **Conditional gap, not a commitment to another foundational file.** The interaction matrix is draft and does not grant permissions. |
| **Other Academy domains and inherited authorities** | Account and organisation lifecycle, faculty, payment/entitlement, privacy, operations and other domains cross several approved sources. This focused pass cannot establish whether an additional foundation is necessary. | Map each domain to its current source and responsible boundary; identify missing architectural decisions without prematurely creating specs or component documents. Review old ADRs individually for actual conflicts. | Open assessment; no extra foundation is assumed or ruled out. |

**Working count:** two Founder-directed foundational architecture candidates remain to be authored, plus targeted reconciliation of existing sources and a conditional check for other gaps. This is a planning count of candidates—not a complete approved inventory, a commitment that exactly two files are sufficient, or a count of later A11/specification/data documents.

## 4. Proposed order and review points

1. The Founder approved this working inventory and intended boundaries; identify any missing foundational domains as review proceeds. This is inventory approval only, not approval of unwritten architectures.
2. Perform a source-by-source comparison of the approved scope, authorization and governance requirements against the four persona directions, with references to exact clauses and material impacts. Check learning, Tutor, content, assessment, lesson and inherited authorities as relevant; preserve all source versions. Present scoped amendment proposals for explicit approval where needed, not a blanket amendment.
3. Draft the Academy Operating Architecture, linking approved authorities and clearly identifying any unresolved conflicts. Review with the Founder before approval and preserve the source lifecycle.
4. Draft the Persona Foundation Architecture against the reconciled boundaries, including four distinct identities and human oversight; review and obtain Founder approval separately. The detailed [[academy-persona-function-interaction-matrix-v0.1|interaction matrix]] and persona charters remain separately reviewable.
5. Reassess Support/Ethics coverage and other domains. Agree and close or explicitly carry forward every material foundational gap; confirm any conditional additional architecture with the Founder. Agree evidence and a foundation-completion gate; no criteria are presumed approved here.
6. Only after the Founder accepts the required foundations and reconciliation, proceed to A11 system/component architecture. Specifications, data models, contracts and build guidance follow in PMO order; repository naming and building remain separate after core authoring.

These steps are an authoring sequence, not a deployment plan or a promise that a legal, security, production-readiness or service test has occurred. Responsibilities and timelines remain open. Development and external actions require separate authority.

## 5. Founder approval and remaining decisions

The Founder approved this working inventory and plan. The two foundational candidates and their boundaries, conditional treatment of additional Support/Ethics foundations, reconciliation-first order and acceptance gate before A11 guide authoring. Reassess other Academy domains as review proceeds. This approval does not approve the two unwritten architectures, any amendment or final gate criteria; those require separate Founder review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted focused foundational inventory and gap assessment following the Founder's layer and sequence decisions. |
| v1.0 | 2026-11-23 | Founder approved the working inventory and authoring plan; preserved draft, with architecture approval, source reconciliation and final gate criteria still open. |
