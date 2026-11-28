---
title: "Academy and MindFleet — Persona Foundation Discussion Brief"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-mindfleet-persona-foundation-brief-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-product-definition-and-vision-v0.2]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.4]]"
  - "[[academy-tutor-architecture-v1.2]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.3]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/academy-mindfleet-persona-foundation-brief-v1.0.md"
tags: [academy, mindfleet, personas, governance, discussion, draft]
---

# Academy and MindFleet — Persona Foundation Discussion Brief

> **Founder-approved foundation direction, not an approved detailed architecture or release-scope amendment.** Records the Founder's conceptual direction and persona-control principles confirmed in discussion. It does not silently amend the locked Academy vision, scope, tutor, authorization, governance or older corpus contract. Support and Ethics persona functions, interfaces, required release evidence and any scope changes require controlled reconciliation and explicit approval. No code, infrastructure, database, model invocation, vault hosting, repo rename, deployment or release is authorised or claimed here.

## 1. Purpose and relationship

The Founder describes **MindFleet** as the envisioned wider governed AI-native operating system. **Academy** is the first vertical and a bounded production foundation for that larger vision: developing Academy can also establish initial reusable persona, platform identity and governance capabilities. The Tutor is a MindFleet persona, not merely a one-purpose chatbot. The Founder also wants Support and Ethics/governance persona capabilities considered as part of the current Academy production-gate discussion. Their exact functions, boundaries, operating mode and relation to the already locked first-release scope remain to be designed and reconciled; the present brief does not declare new runtime services implemented or approved.

Founder, platform admin and operations admin are platform-level roles as defined in the current authorization architecture, distinct from Academy learner and organisation roles. Future platform roles and additional personas must be explicitly designed; do not grant expanded access merely because a role is platform-level. Masterpod is envisioned as a broader, Founder-authorised coordinating persona, not automatic unrestricted access to all records or organisations.

After Academy production, the Founder envisions expanding the wider vault/persona foundation and eventually additional business personas such as COO, CFO, CTO, CMO, PMO and Sales. Academy customer trust could support later MindFleet offerings; the Founder mentioned a possible milestone of at least 100 B2B customers as context, not an approved launch threshold or guarantee. Campus remains a distinct product direction for educational institutions; business use and Distributor OS integration require separately defined scopes, authority and decisions. No future persona, integration or customer migration is in current release merely by being described here.

The Founder intends the persona capability to live in a separate, more broadly named repository rather than being described as Tutor-only. The currently named tutor repository is the reference point for that future naming discussion. Determine repository name, boundaries and whether a fresh repository or any existing repository is appropriate **after core authoring**, under separately authorised development planning. No repository is renamed, created, modified or assumed reused here; old repositories remain protected under the fresh-build direction.

## 2. Vault as authoring source, production as implemented system

The Founder clarified that the Markdown vault is the present authoring and instruction source and a way to define MindFleet—not an instruction to host the Markdown vault itself as the production tutor's library. Approved written lessons, tutor scripts and other structured content are intended to be converted into governed production records; prepared audio and other file assets are stored separately. Architecture and policy requirements become implemented application behaviour, data structures and controls where appropriate; not every vault document is necessarily a database record or executable rule. Source/version lineage, quality approval, publishing, rollback and access enforcement still need design and testing.

The Founder clarified that references to AWS RDS were examples of suitable AWS services, not a selection of RDS as the only production database. Choose the appropriate production database and other AWS services during separately authorised infrastructure design; RDS and Aurora can be evaluated without assuming reuse of an existing database. S3 remains the intended audio/file-storage direction. A fresh local PostgreSQL database is the selected direction for later separately authorised local development; production service, configuration, migration, continuity, security, residency and cutover remain separate decisions. No database, bucket or live content has been inspected or changed in this work.

An AI model has general capabilities from its training; Academy-approved programme material is the primary teaching foundation for the Tutor. The Tutor may use broader model knowledge to clarify, formulate examples and respond within governed curriculum boundaries, identifying uncertainty and avoiding unsupported claims. This does not grant general access to the internal vault or protected materials. Retrieval of approved production content is distinct from model training; no learner-data training is approved. Models, embedding choices, model deployment and access to external information remain open and subject to existing controls.

## 3. Founder-confirmed persona-control principles

1. **Distinct persona identity:** each persona has its own identity, purpose and defined permissions, even if personas use a shared underlying AI model. Runtime identity and storage design remain open.
2. **Context-specific access:** access is limited to the authorised task, user, organisation, relationship and relevant purpose; default-deny and current account/organisation boundaries remain in force.
3. **Separate authority:** reading, recommending and taking an action are separately authorised. A persona does not gain authority to mutate records merely by being allowed to read them.
4. **Out-of-authority requests:** decline or refer to an appropriately authorised person or process and explain the boundary appropriately; an AI persona may not grant itself an exception.
5. **Controlled governance changes:** personas may propose changes, but cannot change their own rules or permissions independently. Follow authorised human approval, change and execution controls in the locked authorization architecture.

Examples offered by the Founder are Tutor using programme material and scripts; Support using appropriate programme and support information; Ethics using appropriate governance/compliance and programme material; and Masterpod potentially receiving broader Founder-authorised Academy context. These are conceptual examples, **not approved grants**. The actual information, learner consent or other lawful basis, protective limitations, purpose, least privilege and audit for each persona must be defined. Sponsor reporting excludes raw answers, private tutor chats and faculty notes by default; sensitive support access and exceptions follow the approved authorization and governance boundaries.

### Initial Support and Ethics direction

- **Support:** the initial Support persona answers routine Academy support questions and routes complex issues to authorised Quintuple personnel. Free users may use it for support, while free programme lessons continue to exclude the AI teaching Tutor. AI support has a daily usage limit; the quantity, what counts, reset, notice, exhaustion handling, human escalation and operating capacity remain open. Retain the separately approved support-request route and sensitive support access rules; do not imply a working support agent or unrestricted record access.
- **Future commercial options:** platform access is currently free and charges apply to programmes. The Founder wants a later commercial discussion after development about whether purchasable extra usage credits or a premium platform subscription might provide additional allowance. These are ideas, not approved fees, plans, rates, entitlements or purchase flows. Any change to free access requires its own scope and commercial decisions.
- **Ethics/governance:** the initial Ethics persona reviews or flags potential governance concerns and advises authorised humans. Separate system controls enforce permissions. Define the scope, timing, supervision, error handling and evidence; AI advice does not prove compliance or replace human authority or technical enforcement.
- **Transparency and audit:** identify AI personas as AI and make the appropriate support or escalation route clear. Record persona, purpose, relevant scope, data access or action and outcome while minimising sensitive content. Full conversations and all retrieved data are not recorded by default solely for audit; separately governed assessment or other recording requirements still apply. Audit access, fields, retention and privacy/legal review remain open.

For a specific support request, Support may access only the account information necessary for that request after applicable authorisation checks. Sensitive access defaults to learner approval with only the separately approved limited exceptions. No blanket learning-history, private-chat or sponsor access follows. When a free user reaches the daily AI-support limit, explain the limit and retain a route to submit a support request to Quintuple; allowance, reset, human capacity, response timing and urgent-case handling remain open.

Ethics flags potential governance concerns to an authorised human with relevant evidence and uncertainty; it does not independently declare a violation. Ethics must not automatically read all private tutor conversations: access requires a separately authorised, purpose-limited process and applicable privacy rules. Deny attempts by any persona to access information outside its authority, record a minimised security event and route serious or repeated cases for authorised review. Define lawful basis, notices, access controls, incident severity, retention, test evidence and human oversight before operation; do not infer an implemented monitor or permit model self-authorization.

These Founder-approved directions require scope reconciliation; they are **not proof that Support or Ethics is already in the locked first-release architecture**. A controlled amendment and release-gate design remain necessary.

### Collaboration, knowledge and Founder escalation

Masterpod review items should show the requesting persona, purpose, requested scope, reason for denial and relevant context with sensitive details minimised. Full learner conversations and records are not included by default; additional evidence needs appropriate authority. A Founder approval is limited to the specific approved request and scope; persistent permission changes need a separate controlled process. Provide the affected user an appropriate status without revealing sensitive internal security details. Founder approval does not bypass learner approval, organisation scope, privacy or other required controls. Recheck permissions and context before execution if circumstances have changed. Define validity, notices, review, recording, lawful processing and authorised execution; no automated exception or implemented control is implied.

Personas are intended to be **distinct AI identities in Academy**, separate from human users and not just configuration files. Every AI persona has a human reviewer: for the current scope the Founder is the human reviewer for all personas. As domain experts are appointed, a dedicated human reviewer may be assigned to each persona. If a dedicated reviewer is unavailable, the matter goes through Masterpod to the Founder as the human reviewer/approver. Exact reviewer assignment, oversight frequency and whether any ordinary interaction requires pre-response review are not yet decided. An AI persona does not replace its human reviewer. Personas must be able to collaborate through governed requests. For example, Support may ask Tutor for help with a programme question. A request does not transfer the sender's permissions to the recipient: each persona, the context, the request and any reply must satisfy the applicable permissions, purpose, organisation, learner privacy and content boundaries. Tutor may share where authorised or deny where not. Define identity, task-scoped delegation, data exchange, notice, traceability and safe handling in later design; no tool or agent capability is claimed to exist.

The Founder directs that **all denied persona requests go to Masterpod for Founder decision**, and the Founder holds access to Masterpod. Denial remains effective while awaiting a separately authorised decision; escalation does not automatically override privacy, organisation isolation, learner approval, the locked high-risk policy approval/execution rules or other applicable controls. Every denied persona request goes to Masterpod for Founder decision. Without Founder approval, the denied request is rejected and access or action is not allowed; a review item may remain pending, but pending is not approval or permission to proceed. A dedicated reviewer does not independently approve a denied request in place of the Founder. Repeated automatic attempts for the same request may be grouped into one review item while retaining each individual event; grouping must not erase or merge unrelated requests. Access remains denied pending decision. If the request is urgent and the Founder is unavailable, keep restricted access denied and route the underlying user issue to authorised human support where possible; Masterpod or another persona cannot automatically approve it. Define precisely what counts as a request, safe event content, correlation, delivery, availability, authority and human review capacity. Do not silently exclude categories or infer the Founder can lawfully approve every request.

Tutor receives relevant approved programme teaching content for the learner's context, including earlier material where rules permit, and uses broader AI knowledge for explanation within grounding and uncertainty boundaries. Support uses approved Academy support information and currently authorised account facts and admits uncertainty rather than inventing policy. If published teaching has a material error, obtain authorised review/approval, update the applicable production content and assess affected learners and versions. Release checks should sample allowed and denied persona requests, including cross-organisation and protected-assessment cases; test design and criteria remain open and sampling does not prove complete protection.

The Founder plans **unlimited Tutor access for entitled learners**, with the programme price taking AI token cost into account; observed usage could inform possible later platform-subscription pricing. This is a planning direction, not an already operating service or final commercial promise. The first two free lessons still do not include the teaching Tutor. Define eligibility, service availability, safety/abuse handling, cost, capacity and commercial terms, and reconcile locked scope before release. Do not assume a numeric cap or a premium subscription has been selected. Measure aggregate Tutor usage and model costs by programme and relevant entitlement to inform later commercial decisions, without recording complete conversations merely for cost tracking. Define metrics, attribution, privacy and retention; this measurement is not a usage cap or platform charge.

## 4. Conceptual access flow and safeguards

A request is associated with the requesting person or service, persona, purpose, organisation, relationship and relevant programme context. A governed platform service validates identity and authorisation, retrieves or acts on only permitted data, invokes the appropriate model with the necessary context, and applies the required controls and evidence. This is a **conceptual requirement**, not a selected implementation or proven enforcement mechanism.

The Founder described the AI model as an API-key-like actor accessing data through policy. The design should preserve that intent without assuming the model or a prompt alone can enforce access: Amazon Bedrock Mantle is a model-access path, not itself the PostgreSQL authorization layer. Service/database credentials, persona identity, task-scoped authorization and model invocation are distinct design concerns. The historical audit's signed Mantle request does not prove the currently deployed routing. Different personas may use different models or share a model; the production routing, SDK/HTTP method, permissions, data flow, model terms, India processing target and security tests require separate decisions.

External governance and compliance guardrails are intended to limit and supervise persona behaviour; an AI Ethics persona must not be assumed sufficient as the sole enforcement or final legal authority. Human oversight, technical policy enforcement, data isolation, prompt-injection handling, incident response and appropriately minimised audit records require separately approved design. No learner-data model training is approved. Treat the US/EU exception only as approved for fictional educational project processing, not learner records or review conversations.

## 5. Reconciliation and next work

- The Founder-approved [[academy-corpus-persona-knowledge-boundary-amendment-proposal-v0.1|corpus amendment]] is incorporated in [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus and Persona Knowledge Boundary v1.1]]. Continue individual review of the related legacy decisions; their status is not changed by that revision.
- Assess whether the Founder's Tutor/Support/Ethics and platform-foundation direction requires a controlled revision of [[academy-product-scope-and-first-release-boundary-v0.4|first-release scope]], [[academy-product-definition-and-vision-v0.2|vision]], or other locked sources. Approval of this brief does not itself amend those sources.
- Define each current-scope persona's purpose, authorised users, governed knowledge and operational data, actions, escalation, safeguards, supervision and measurable release evidence. Persona authoring in the vault is planned alongside Academy readiness; the wider vault redesign is a post-Academy-production direction and needs separate scope and approval.
- Define content conversion and approval lineage, tenant and learner separation, access policies, operational audit, model/provider processing, policy changes and incident handling in later authorised requirements work. Do not assume database access is safe or a persona operates correctly because the files exist.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Recorded Founder explanation of Academy as first MindFleet foundation, structured production content and five confirmed persona identity and authority principles. No architecture or release-scope amendment implied. |
| v0.1 | 2026-11-23 | Recorded initial routine Support, free-user daily AI-support limit, deferred extra-credit/premium options, advisory Ethics, AI identification and minimised persona audit directions. |
| v0.1 | 2026-11-23 | Recorded scoped Support information access and post-limit human-request route; Ethics flags to authorised humans, private-chat limits and denied-access event handling. |
| v0.1 | 2026-11-23 | Recorded context-permitted inter-persona collaboration, Founder-directed Masterpod review of denied requests, planned unlimited entitled Tutor usage, grounded knowledge, controlled correction and release-test principles. |
| v0.1 | 2026-11-23 | Recorded all-denial Masterpod review, automatic retry grouping with retained events, blocked access during pending or urgent cases, and aggregate Tutor usage/cost measurement. |
| v0.1 | 2026-11-23 | Recorded Masterpod decision evidence minimisation, request-specific approvals, user status, independent privacy checks and execution-time revalidation. |
| v0.1 | 2026-11-23 | Corrected production database language: AWS service selection is open. Recorded distinct AI identities, a human reviewer for each persona, Founder as current reviewer and no denied request proceeding without Founder approval. |
| v1.0 | 2026-11-23 | Founder approved the foundation direction; specific persona architecture, release-scope reconciliation and operational controls remain open. |
