---
title: "Academy — Persona Authorization and Governance Source Review"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-foundational-architecture-inventory-and-gap-assessment-v1.0]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.3-superseded-2026-11-23]]"
  - "[[academy-authorization-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23]]"
  - "[[academy-persona-function-interaction-matrix-v0.1]]"
  - "[[academy-architecture-reconciliation-register-v0.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-persona-authorization-governance-source-review.md"
tags: [academy, personas, authorization, governance, reconciliation, draft]
---

# Academy — Persona Authorization and Governance Source Review

> **Draft analysis, not a controlled amendment or a complete audit.** This first pass compares specific clauses of the two locked sources with the Founder-approved first-release persona scope and selected later decisions. It identifies compatible requirements, coverage gaps and issues needing decisions; it does not change either source, confer access, establish legal compliance or authorise development or release. Legal/privacy obligations and operational evidence need appropriate specialist review.


**Subsequent status:** Founder-approved persona additions are incorporated in [[academy-authorization-architecture|Authorization v1.2]] and [[academy-governance-ethics-privacy-security-requirements-v0.2-superseded-2026-11-23|Governance Requirements v0.2]]. The analysis below is a historical draft snapshot; detailed privacy, operational and other source reconciliation remain open.

## 1. Review basis

Following the [[academy-foundational-architecture-inventory-and-gap-assessment-v1.0|Founder-approved working inventory]], review the [[academy-authorization-architecture-v1.1-superseded-2026-11-23|Authorization Architecture v1.1]] and [[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23|Governance Requirements v0.1]] against [[academy-product-scope-and-first-release-boundary-v0.3-superseded-2026-11-23|Product Scope v0.2]], especially §§2, 4.1 and 9.1. Refer to [[academy-persona-function-interaction-matrix-v0.1|the draft interaction matrix]] for examples, not as an approved permission grant. The [[academy-architecture-reconciliation-register-v0.1|starting reconciliation register]] remains locked historical evidence, not a completed audit. This focused review does not claim to cover every other architecture, programme document or inherited ADR.

## 2. Authorization Architecture comparison

| Source and existing rule | Persona scope / assessment | Required follow-up |
|---|---|---|
| §§2–3: default-deny, role, scope, relationships and conditions; role table names human roles. | **Coverage gap, not proven conflict:** scope v0.2 identifies four distinct AI personas with task-limited authority. Human role matrices do not by themselves define how persona identities and tool/handoff checks are represented. | Identify conceptual persona authority, independent enforcement and how user, organisation, purpose and entitlement are checked. Propose a targeted amendment if review confirms the gap; do not give personas human roles by implication. |
| §§4.1–4.2 and §8: sensitive support access is conditional, minimum necessary and defaults to learner approval; specified human actors may grant controlled support exceptions. | **Reconciliation needed:** Orbi is a separate persona, not a standing human support role. Every denied *persona request* must go through Nex to the Founder. Existing human support exceptions must not be silently recast as blanket AI permissions or as automatic Founder approval. | Identify precise relationship between persona denial review, separately authorised human support exception, lawful basis, learner approval, time limitation and execution. Founder approval never waives privacy or other required controls. Distinguish denial from missing context/check outage without excluding actual denials. |
| §4.1 and §8: high-risk authorization policy changes need Founder approval and separately authorised execution; no self-grants. | **Compatible direction / coverage detail:** personas may propose changes but cannot grant themselves permissions; request-specific Founder decisions are not standing policy changes. | Document the split between proposal, decision, durable policy amendment and independently authorised execution. No automatic exception or model enforcement is implied. |
| §4.1 and §8: ordinary roles cannot modify/delete audit history; sensitive reads and privileged changes require evidence. | **Compatible direction / scope extension to examine:** persona interactions require minimised traceable events; personas cannot alter/delete their own audit events. | Define event coverage, independently protected corrections, access, lawful retention and disposition. This does not mean permanently retaining everything or logging full conversations. |
| §6: Tutor can assist learning but cannot independently grant access, change entitlement, override governance or issue/revoke certificates. | **Compatible; expansion requires review:** Lumi retains these boundaries, while Orbi, Pris and Nex have distinct roles. | Extend conceptual coverage where necessary without weakening independent human assessment or implying all personas are Tutors. |
| §§7–8: demonstrate isolation, default-deny, sensitive access controls and negative/cross-boundary tests. | **Compatible; further detail needed:** proposed persona checks cover cross-organisation access, tool use and rechecking context; kill-switch and trace tests are now first-release directions. | Define evidence and affected scope via later requirements and test plans; a scope decision is not proof of a working control. |

## 3. Governance Requirements comparison

| Source and existing rule | Persona scope / assessment | Required follow-up |
|---|---|---|
| §3: purpose/necessity, learner privacy, separate accounts, revisable learning memory and no automatic learner-data training. | **Compatible, detailed privacy review open:** optional learning memory, scoped persona data and no default full-conversation logging continue to apply. | Define notices, lawful basis, learner rights, sensitive information, retention and providers with qualified review; no blanket cross-persona or cross-account memory sharing. |
| §4: sensitive support access needs learner approval by default, minimum necessary scope and controlled exceptions; significant events are audited, not all ordinary private chats as general audit data. | **Clarification needed, not necessarily conflict:** scope v0.2 calls for minimised events for every persona interaction, not automatic full-conversation content. Orbi is subject to existing support privacy requirements. | Distinguish event metadata from conversation contents, identify what can be recorded and who can review it, and assess a targeted wording amendment if needed. Define retention and legal handling; no complete conversation capture by default. |
| §5.1–3: AI disclosure, Tutor limitations, human assessment and evidence-versus-inference distinction. | **Coverage expansion:** scope v0.2 names all four personas and makes Pris advisory; current language is chiefly Tutor-specific. | Review disclosure, uncertainty, human reviewer and evidence rules per persona; preserve separate human assessment and prohibition on independent AI certification. |
| §5.4–6 and §9: representative AI tests, human issue response, model/provider assessment and release evidence. | **Compatible; further release scope needed:** test permitted/denied requests, isolation and kill switch; required failures block affected capability until fixed and approved. | Specify controls, failure handling, test ownership, specialist involvement and evidence; no testing, provider due diligence or production readiness is implied. |
| §7: India learner-data storage and AI-processing target; fictional-project-only US/EU exception; verify providers and data flows. | **Compatible:** multiple or fallback models require assessment and approval; learner-data training is not approved. | Validate actual provider terms, data flows and geography before use. No specific model, provider or production database selected. |
| §8: promptly assess serious incidents and contain safely; capability disablement may be appropriate. | **Coverage detail:** the Founder-directed kill switch covers a capability, persona or all Academy personas; Founder or separately authorised named people may pause; restart needs Founder approval. | Define authority, notifications, in-flight handling and restart; reconcile wording where necessary. No operating kill switch or specific response deadline exists. |

## 4. Preliminary conclusion and next action

The reviewed clauses broadly support the direction, but they are primarily human- and Tutor-oriented; several persona-specific identity, permission, denial-review, audit and kill-switch details require explicit design or controlled clarification. **This review does not yet prove a direct contradiction or settle that every listed item requires a source amendment.** Examine exact proposed additions and impacts with the Founder before drafting scoped amendment proposals. In particular, do not conflate existing human support exceptions with Founder review of all denied persona requests, or conflate per-interaction event traces with unrestricted private-chat monitoring.

Additional review is still needed for learning, Tutor, programme/content, assessment and lesson documents, other Academy domains and inherited technical ADRs. The Academy Operating Architecture and Persona Foundation Architecture remain to be authored and approved; system/component architecture (A11) follows the agreed foundation gate. Scope inclusion is not a live deployment or release approval.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted a focused clause-level comparison of locked authorization and governance requirements against approved persona scope. |
| v0.1 | 2026-11-23 | Added subsequent approval and source-revision status; preserved original analysis. |
