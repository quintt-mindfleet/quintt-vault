---
title: "Academy — Whole-Scope Build Design Overview"
version: "0.1"
status: draft
---

# Academy whole-scope build design overview

**In progress; not an approved implementation design.** This top-level frame translates approved Academy requirements into a coordinated design and Tech PMO. The grouped Level 3 baseline and Level 4 first-pass extraction are inputs, not proof that every requirement or implementation decision is closed. No development, test execution, resources or release are authorised by this draft.

## 1. Outcome and boundaries

Build one shared Academy platform supporting the approved AG and FDE programmes, their FQPs, personas, organisations, assessments and supporting operations at their respective approved scope. Design shared Quintuple capabilities for potential Campus and MindFleet reuse without assuming future requirements are identical. Protected teaching, corpus, persona, account, payment, assessment, human review and privacy rules remain applicable; no repository diagram changes them.

The Founder selected two repositories, Platform and Infra, and an ordinary local `Quint-Academy` umbrella. Platform is a modular application initially, with one PostgreSQL database and controlled logical ownership. Persona capabilities are inside Platform, logically isolated for reuse; personas, models, humans and service identities remain distinct. Curriculum content is database-stored and published in reviewed versions. S3 is the cloud direction for suitable files. The separately located vault remains the authoritative controlled requirements and decisions source. D-554 names [[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|QUINT]] (Quintuple Unified Intelligence Neural Technology) as the intended technology layer powering the MindFleet IaaGS platform; the detailed allocation and interfaces are not decided.

D-556 locks the [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|pre-product experience direction]]: visible Quintuple AI identities, conversational work with structured views, bounded coordination and Founder-controlled QUINT oversight. It is not an approved detailed UI or new access grant. The [[academy-platform-expansion-first-discussion-batch-v0.1|first platform expansion discussion]] examines five connected work groups.

The [[academy-connected-platform-pillar-draft-batch-v0.1|connected platform pillar draft batch]] expands twelve module groupings in eight working groups, with cross-module walkthroughs and open design decisions. D-557 approves the cohort at its stated working scope; it is not a completed detailed design or complete requirements mapping. The [[academy-platform-contracts-data-verification-batch-v0.1|next connected batch]] drafts API, workers, contracts, database, tests and scope trace.

The [[academy-operation-level-platform-design-batch-v0.1|operation-level batch]] expands candidate records, operations and negative checks across eight connected groups and is approved at working scope under D-559. [[academy-contract-integrity-verification-batch-v0.1|Eight further contract and verification items]] are approved at working scope under D-560; [[academy-operation-record-policy-evidence-batch-v0.1|eight operation traces]] are approved at stated working scope under D-561; [[academy-cross-domain-contract-packs-batch-v0.1|eight subsequent contract packs]] are approved at working scope under D-562; [[academy-record-integrity-design-packs-batch-v0.1|eight record-integrity packs]] are approved at working scope under D-563; [[academy-technology-delivery-decision-batch-v0.1|technology/delivery briefs]] are approved at decision-preparation scope under D-564; [[academy-task-and-verification-batch-v0.1|task and verification batch]] is approved at working scope under D-565; [[academy-tech-pmo-task-packs-index-v0.1|eight task packs]] are approved at working scope under D-566; [[academy-decision-readiness-batch-v0.1|eight decision-readiness briefs]] are approved at preparation scope under D-567; [[academy-lifecycle-flows-batch-v0.1|eight lifecycle flows]] are approved at working scope under D-568; [[academy-experience-requirements-batch-v0.1|eight experience briefs]] are approved as discussion inputs under D-569; [[academy-persona-knowledge-source-batch-v0.1|eight persona source-family designs]] are approved at working scope under D-570; [[academy-cross-domain-walkthrough-batch-v0.1|eight walkthroughs]] are approved at working scope under D-571, unexecuted; [[academy-transaction-boundaries-batch-v0.1|eight logical transaction designs]] are approved at working scope under D-572; [[academy-technical-options-batch-v0.1|eight technical comparisons]] are approved at preparation scope under D-573; [[academy-cross-domain-handoff-details-batch-v0.1|eight handoff details]] are approved at working scope under D-574; [[academy-exception-handling-batch-v0.1|eight exception handling packs]] are approved at working scope under D-575; [[academy-communications-event-detail-batch-v0.1|ten communications detail packs]] are approved at working scope under D-576; [[academy-data-lifecycle-batch-v0.1|eight data lifecycle designs]] remain drafts; exact physical designs, tests and full-scope trace remain open. D-558 clarifies role templates and reporting without granting expanded rights.

## 2. Design decomposition and cross-boundary controls

| Layer | Build design responsibility | Essential handoffs / open design |
|---|---|---|
| Apps | Frontend, API and any necessary workers orchestrate approved journeys. | Server-side authority and accessibility; worker timing, retries and failure recovery require detailed design. |
| Modules | Auth, persona, curriculum, learning, organisations, entitlements, payments, assessment, qualifications, communications, governance and support own cohesive business responsibilities. | Define ownership and authorised interfaces; no module gets unrestricted data or powers from its folder location. Formal assessment retains independent human decisions. |
| Packages | Contracts and genuinely shared utilities support explicit interfaces. | Define compatibility and ownership, no hidden circular dependencies or shared bypass. |
| Data and files | One initial PostgreSQL database; reviewed content versions; appropriate cloud files use S3 direction. | Data ownership, physical schema, independent database/file/tool/action controls, minimisation, retention and versioned retrieval remain to design. |
| Infra | Provide appropriate local and cloud environments based on the approved build needs. | AWS services, security boundaries, sizing, costs, observability, backup, recovery, environments and release pipelines remain to decide. |
| Verification | Trace each requirement and risk to planned checks and evidence. | Candidate tests are not executed; include isolation, negative cases, cross-module failures, recovery, human handoffs and release gates. |

## 3. Top-down authoring and execution planning

The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|categorised register]] inventories the proposed work, dependencies, decisions and eventual canonical sequence. The [[academy-tech-pmo-executive-dashboard-v0.1|executive dashboard]] summarises the same categories. Define Academy-wide constraints first, then apps, modules and packages in dependency-aware parallel, followed by infrastructure selection informed by the resulting requirements. Tech PMO authoring runs throughout, not only after the design.

Before seeking approval, trace the whole approved scope into design items and their interfaces; identify genuine open business decisions and legal/operational obligations without re-auditing already closed grouped work. Specify required packages, compatibility and versions, release and test approach and developer handoff. This overview does not yet establish that mapping or completeness.

## 4. Explicit open choices

Frameworks and languages; dependency versions; provider/model and pgvector use; authoring/publishing workflow; database schema and enforcement; retrieval and protected corpus boundaries; AWS service/account topology and data location implementation; local setup; deployment and recovery; precise sequence; ADR authority; costs and operational requirements remain to design and approve. No confidential content or credentials belong in code repositories.

The Founder approval of the completed Tech PMO is the development green flag. Changes to an approved design or sequence, including those identified by test failure, follow the agreed ADR/change procedure. Development and release readiness are separate; optional independent external review is deferred under D-550 while applicable obligations and independent human assessment remain.
