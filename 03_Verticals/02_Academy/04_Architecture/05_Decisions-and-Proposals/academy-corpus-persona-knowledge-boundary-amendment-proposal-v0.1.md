---
title: "Academy — Corpus and Persona Knowledge Boundary Amendment Proposal"
type: vertical-kb
status: archived
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]"
  - "[[academy-tutor-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-authorization-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-assessment-and-certification-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-programme-and-content-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23]]"
  - "[[academy-mindfleet-persona-foundation-brief-v0.1-archived-2026-11-23]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/Approved-Proposals/academy-corpus-persona-knowledge-boundary-amendment-proposal-v0.1.md"
tags: [academy, tutor, corpus, persona, knowledge-boundary, amendment, draft]
---

# Academy — Corpus and Persona Knowledge Boundary Amendment Proposal

> **Founder-approved proposal, archived after incorporation into [[academy-corpus-and-persona-knowledge-boundary-v1.1]].** This proposed a controlled revision of the former [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23|legacy Corpus Boundary and Ingest Contract]]. Relocation to a legacy-reference folder did not change its status. The approved amendment is incorporated into v1.1; this proposal does not authorize data ingestion, implement an AI service, change release scope, delete the vault, access AWS or prove compliance. Other legacy ADRs are not automatically superseded.

## 1. Purpose and preserved boundaries

Keep a fail-safe boundary between approved teaching knowledge and protected or internal material. The Founder clarified that the Tutor is **Academy-grounded and broadly capable**: approved Academy programme content is its primary teaching source, while the underlying model may use broader general knowledge to explain, form examples and help within the curriculum. The Tutor distinguishes curriculum, learner-provided facts, illustrative reasoning and uncertainty; it does not present unsupported claims as approved Academy policy or change the required learning path. A model's existing knowledge is not the same thing as Academy's authorised data store.

The vault is an authoring and instruction source; the Founder does **not** direct hosting the Markdown vault as the production tutor library. Approved lessons, scripts and other structured material are intended to be converted to governed production records; prepared audio and other files are stored separately. Architecture becomes system behaviour, policies and configuration as designed, not necessarily a one-to-one code or database representation of every Markdown file. Source versions, approvals, conversion, release and correction must be traceable. Do not imply model training, model weights modification or automatic ingestion; no learner-data training is approved.

## 2. Proposed changes to the locked contract

| Existing contract topic | Proposed direction | Boundary / work remaining |
|---|---|---|
| **Teaching corpus and general model knowledge** | Supply the Tutor approved relevant programme material for the learner and task, including earlier content where entitlement and programme rules allow. Permit the model's general capability to explain and create examples without misrepresenting general claims as Academy authority. | Not unrestricted internet access or permission to expose the internal vault. Specific source selection, citations, accuracy evaluation and current external information remain open. |
| **Admission and exclusion** | Only explicitly approved, appropriate material may enter a persona's governed teaching or support knowledge. Unknown approval, classification or access is denied pending review. Separate learner-facing content from protected assessment keys, private assessor guidance, internal governance, private chats and unrelated organisation/learner data. | A document label alone is not sufficient assurance; define controlled approval, conversion, provenance and enforceable access. Existing `agent_scope` and vault-canon obligations are not silently weakened; any necessary canonical or ADR changes require their own controlled review. |
| **Storage and representations** | Use governed production content records and file assets consistent with approved architecture; AWS services will be selected during infrastructure design; RDS and Aurora are examples, not a preselected production database. S3 remains the intended audio/file-storage direction. The vault itself is not automatically a runtime data source. | Exact storage schema, index, retrieval, embedding model, service, conversion and identity design are open. No Nomic, Ollama, pgvector, RDS, Aurora or S3 deployment is assumed. The fresh local PostgreSQL direction and separate production/cutover decisions remain intact. |
| **Roles and persona knowledge** | Define distinct AI identities, purposes, permissions and context for Tutor, Support, Ethics and other authorised personas, separate from human user identities. Every persona has a human reviewer; the Founder is the reviewer for all personas in the current scope. A dedicated domain reviewer may be assigned later; when unavailable, route the matter through Masterpod to the Founder. Support uses approved Academy support information and scoped account facts; Ethics advises or flags concerns for authorised humans. Personas may collaborate through individually authorised requests, not by inheriting another persona's privileges. | Persona examples are not automatic grants; their exact purposes, data, actions, consent, reviewer assignment, ordinary-response review frequency and release-scope amendments remain open. Sponsor privacy and B2C/B2B organisation isolation remain in force. |
| **Protected assessment** | Exclude protected answer keys and private assessor material from ordinary Tutor teaching knowledge; use separately authorised assessment processes for relevant evidence and standards. Formal outcomes remain with an assigned approved human. | Access must be enforced per purpose and role, not inferred merely from a folder, model prompt or file label. No architecture can guarantee a model never produces a similar answer; verify controls against realistic leakage cases. |
| **Denied requests and Masterpod** | Keep denied persona requests blocked and send every denied request to Masterpod for Founder decision. Without Founder approval a denied request is rejected: pending review does not permit access or action. Related automatic retries may be grouped while retaining each event. A dedicated reviewer cannot independently approve a denied request in place of the Founder. Scope approvals to a specific request; recheck authority and privacy before execution. | Founder review does not bypass learner approval, organisation boundaries, privacy or high-risk approval/execution controls. Define notification, identity, data minimisation, correlation, queue capacity, urgency, human fallback and legal basis separately. No automatic access grant follows. |
| **Corrections and withdrawals** | Authorised humans review and approve material content corrections. Update the applicable production content, disable or withdraw a materially wrong item from future use where appropriate, and assess affected learners, scripts, audio and versions. | Define enrolled-version continuity, necessary corrections, notification, rollback and verification. A report or AI suggestion does not silently rewrite curriculum. |
| **Evidence and testing** | Maintain appropriately scoped evidence of approved, excluded and rejected content and test representative permitted and denied requests, including cross-organisation and protected-assessment cases, under applicable release gates. | Define exact manifests, cases, pass criteria, responsibility, audit privacy, retention and incident handling. Representative tests are not proof of complete protection or a waiver of security, legal, human-review or other gates. |

## 3. Historical technical decisions and conflicts

The earlier contract describes three corpora, a sole `agent_scope` gate, physical exclusions, a particular vector store and embedding model, path rules, an assessment-engine separation, and a named index-build sequence. It also makes absolute claims that separation makes leakage impossible. Those details are historical design and must be reconciled with the approved fresh-build, programme and persona directions. Preserve their **purpose**—deny unauthorised inclusion, separate protected content, trace published material and test the boundary—without assuming a specific old implementation or claiming perfect security.

The earlier [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]], [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] and [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] and any inherited canon may themselves contain locked technical decisions. Approval of this proposal would not silently amend or supersede those documents; identify precise conflicts and handle them individually under their own controlled review before the relevant design or use. Do not interpret a change to this contract as a blanket permission to disregard vault classification or access rules.

## 4. Controlled publication if approved

On Founder approval, prepare a controlled revised locked version of the corpus boundary contract reflecting the directions above, preserve the earlier v1.0.2 text and lifecycle history, and update links without silently changing other locked sources. The revised contract should specify requirements and open design boundaries rather than invent a database schema or perform a data migration. Review any new source-to-runtime workflow and the impact on approved personas and first-release scope separately. No model, database, bucket, corpus or live access is created by document approval.

## 5. Decision requested

Approve the scoped corpus-boundary amendment, request changes, or reject it. This proposal is **not** approval of the separate Academy–MindFleet persona foundation brief, a new Support/Ethics release scope or any future persona.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted controlled review of the locked historical corpus boundary against the Founder's Academy-grounded broadly capable Tutor, structured-content and governed persona directions. |
| v0.1 | 2026-11-23 | Corrected production AWS-service selection and clarified per-persona human reviewer, Founder as current reviewer and mandatory Founder approval for denied requests. Remains draft. |
| v0.1 | 2026-11-23 | Founder approved the controlled corpus amendment; incorporated into v1.1, with earlier contract preserved. |
