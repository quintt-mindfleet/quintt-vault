---
title: "Academy — Corpus and Persona Knowledge Boundary"
type: vertical-kb
status: locked
version: v1.3
supersedes: "Prior approved v1.2 revision; earlier versions are retained in Git history."
last_updated: 2026-12-20
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-tutor-architecture]]"
  - "[[academy-authorization-architecture]]"
  - "[[academy-programme-and-content-architecture]]"
  - "[[academy-assessment-and-certification-architecture]]"
  - "[[academy-governance-ethics-privacy-security-requirements]]"
  - "[[academy-mindfleet-persona-foundation-brief]]"
  - "[[academy-corpus-persona-knowledge-boundary-amendment-proposal]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/01_Foundational-Architecture/academy-corpus-and-persona-knowledge-boundary.md"
tags: [academy, corpus, tutor, personas, knowledge-boundary, locked]
---

# Academy — Corpus and Persona Knowledge Boundary

> **Founder-approved and locked.** D-524 applies the [[academy-corpus-routine-persona-review-controlled-amendment-proposal|approved routine-review correction]] and supersedes the prior v1.1 revision, which is retained in Git history. Its earlier approved amendment and historical corpus contract remain part of the lineage in Git history. This defines requirements and boundaries, not an implemented access mechanism, a live service, legal compliance or permission to ingest, build, migrate or release. Other locked ADRs and inherited canon require separate reconciliation and are not silently superseded.

## 1. Purpose, teaching foundation and source-to-production

Keep a fail-safe boundary between approved teaching knowledge and protected or internal material. The Tutor is **Academy-grounded and broadly capable**: approved Academy programme content is its primary teaching source; the underlying model may use broader general knowledge to explain, form examples and help within the curriculum. Distinguish curriculum, learner-supplied facts, illustrative reasoning and uncertainty. Do not present unsupported claims as Academy policy or change the required path. A model's general knowledge is not identical to Academy's authorised production data.

The vault is an authoring and instruction source; do not assume the Markdown vault will be hosted as the production Tutor library. Approved lessons, scripts and structured material are intended to become governed production records; prepared audio and file assets are stored separately. Architecture and policy become designed system behaviour and controls, not necessarily one database record or executable rule per Markdown file. Trace approval, source version, conversion, release and corrections. No learner-data model training, automatic ingestion, provider selection or modification of model weights is authorised here.

## 2. Knowledge and access requirements

| Existing contract topic | Approved direction | Boundary / work remaining |
|---|---|---|
| **Teaching corpus and general model knowledge** | Supply the Tutor approved relevant programme material for the learner and task, including earlier content where entitlement and programme rules allow. Permit the model's general capability to explain and create examples without misrepresenting general claims as Academy authority. | Not unrestricted internet access or permission to expose the internal vault. Specific source selection, citations, accuracy evaluation and current external information remain open. |
| **Admission and exclusion** | Only explicitly approved, appropriate material may enter a persona's governed teaching or support knowledge. Unknown approval, classification or access is denied pending review. Separate learner-facing content from protected assessment keys, private assessor guidance, internal governance, private chats and unrelated organisation/learner data. | A document label alone is not sufficient assurance; define controlled approval, conversion, provenance and enforceable access. Existing `agent_scope` and vault-canon obligations are not silently weakened; any necessary canonical or ADR changes require their own controlled review. |
| **Storage and representations** | Use governed production content records and file assets consistent with approved architecture; AWS services will be selected during infrastructure design; RDS and Aurora are examples, not a preselected production database. S3 remains the intended audio/file-storage direction. The vault itself is not automatically a runtime data source. | Exact storage schema, index, retrieval, embedding model, service, conversion and identity design are open. No Nomic, Ollama, pgvector, RDS, Aurora or S3 deployment is assumed. The fresh local PostgreSQL direction and separate production/cutover decisions remain intact. |
| **Roles and persona knowledge** | Define distinct AI identities, purposes, permissions and context for Tutor, Support, Ethics and other authorised personas, separate from human user identities. Every persona has a human reviewer; the Founder is the reviewer for all personas in the current scope. A dedicated domain reviewer may be assigned later; when unavailable, route the matter through Masterpod to the Founder. Support uses approved Academy support information and scoped account facts; Ethics advises or flags concerns for authorised humans. Personas may collaborate through individually authorised requests, not by inheriting another persona's privileges. | Persona examples are not automatic grants; their exact purposes, data, actions, consent, reviewer assignment, ordinary-response review frequency and release-scope amendments remain open. Sponsor privacy and B2C/B2B organisation isolation remain in force. |
| **Protected assessment** | Exclude protected answer keys and private assessor material from ordinary Tutor teaching knowledge; use separately authorised assessment processes for relevant evidence and standards. Formal outcomes remain with an assigned approved human. | Access must be enforced per purpose and role, not inferred merely from a folder, model prompt or file label. No architecture can guarantee a model never produces a similar answer; verify controls against realistic leakage cases. |
| **Denied requests and Masterpod** | Keep denied persona requests blocked and send every denied request to Masterpod for Founder decision. Without Founder approval a denied request is rejected: pending review does not permit access or action. Related automatic retries may be grouped while retaining each event. A dedicated reviewer cannot independently approve a denied request in place of the Founder. Scope approvals to a specific request; recheck authority and privacy before execution. | Founder review does not bypass learner approval, organisation boundaries, privacy or high-risk approval/execution controls. Define notification, identity, data minimisation, correlation, queue capacity, urgency, human fallback and legal basis separately. No automatic access grant follows. |
| **Corrections and withdrawals** | Authorised humans review and approve material content corrections. Update the applicable production content, disable or withdraw a materially wrong item from future use where appropriate, and assess affected learners, scripts, audio and versions. | Define enrolled-version continuity, necessary corrections, notification, rollback and verification. A report or AI suggestion does not silently rewrite curriculum. |
| **Evidence and testing** | Maintain appropriately scoped evidence of approved, excluded and rejected content and test representative permitted and denied requests, including cross-organisation and protected-assessment cases, under applicable release gates. | Define exact manifests, cases, pass criteria, responsibility, audit privacy, retention and incident handling. Representative tests are not proof of complete protection or a waiver of security, legal, human-review or other gates. |

## 3. Preserved boundaries and legacy reconciliation

Preserve the earlier contract's protective purpose: deny unauthorised inclusion, keep protected content separate from ordinary Tutor teaching, trace published material and test the boundary. Its earlier three-corpus structure, sole `agent_scope` gate, specific embedding/vector products, path checks, storage and pipeline parameters are historical details requiring individual reconciliation with current authorities—not proof of implementation or a blanket authorisation to remove protections. Existing vault `agent_scope` and classification requirements remain applicable pending controlled amendment. Physical or logical separation, prompts or a source citation alone are not guarantees of perfect security.

The locked [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]], [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] and [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] and inherited canon may contain different technical requirements. This revision does not silently amend or supersede them; identify specific conflicts and resolve them under their own approval process before selecting or implementing relevant technical designs. Fresh development is not a blanket supersession of approved documents.

## 4. Open work and release boundary

Define content admission and publication, representations, source/version lineage, scoped retrieval and operational data, persona identities, human reviewer assignment, collaborative request handling, denied-request review, incident handling, data minimisation, retention and lawful processing, test evidence and provider/regional controls. Founder is the human reviewer for all personas in the current scope; future dedicated reviewers may be assigned, with Masterpod routing to Founder when a reviewer is unavailable. Routine persona responses within approved authority may proceed without individual prior human approval, subject to independent controls, human sampling and escalation. Requests requiring human review wait or use an authorised urgent-support route; actual denied persona requests remain blocked for Founder decision. Formal assessment and other reserved human decisions remain separately governed. Sampling frequency, review capacity and operational arrangements remain open. No AI persona gains authority from an instruction alone.

The support and Ethics persona directions may require controlled first-release scope or other architecture amendments; this document does not itself make those changes. The separately approved Academy programme content, tutor, authorization, assessment and governance authorities remain applicable. Release, AI/provider operations, infrastructure, databases, S3, user-data processing and product development need their own decisions and evidence.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Founder approved controlled corpus amendment: Academy-grounded broadly capable teaching, governed structured content, persona access and human oversight, and preservation of legacy protections and dependencies. |
| v1.2 | 2026-11-23 | D-524 approved the exact routine persona review wording in §4; Corpus v1.1 and all other substantive clauses remain preserved. |
| v1.3 | 2026-12-20 | Consolidated the approved v1.2 content under a stable unversioned filename and retained its earlier lineage in Git history. No knowledge-boundary decision changed. |
