---
title: "Academy and MindFleet — Persona Foundation Architecture"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-operating-architecture-v0.1]]"
  - "[[academy-mindfleet-persona-foundation-brief-v1.0]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.2]]"
  - "[[academy-authorization-architecture-v1.1]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.1]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[academy-persona-function-interaction-matrix-v0.1]]"
  - "[[academy-persona-naming-rationale-and-guidelines-v1.0]]"
  - "[[academy-foundational-architecture-inventory-and-gap-assessment-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-persona-foundation-architecture-v0.1.md"
tags: [academy, mindfleet, personas, governance, foundation, draft]
---

# Academy and MindFleet — Persona Foundation Architecture

> **Draft for Founder review.** Defines conceptual persona identity, authority and collaboration for Academy and potential future MindFleet reuse. It does not amend locked authorization, governance, Tutor, corpus or other sources, approve the detailed interaction matrix or charters, select systems/models or authorise code, repositories, infrastructure, deployment or release. Resolve conflicting authorities through separate controlled amendments.

## 1. Purpose and architectural level

A persona is a **distinct AI identity** with a defined purpose, human reviewer and bounded authority. It is more than a model setting or conversational name, but is not a human employee, independent legal authority or a substitute for platform-enforced controls. A persona may use an approved model and approved tools within a particular authorised task; a model, service credential, human user and persona identity are different concepts. The precise implementation and identity representation remain for later design.

Academy is the first concrete vertical for these principles. Common capabilities may later be reused in other MindFleet verticals, but no persona automatically receives a new vertical's information or authority. Applying both shared safeguards and applicable Academy rules is required. If they conflict, block the affected access and seek human review; missing vertical or organisation context must be established before dependent access. The proposed [[academy-operating-architecture-v0.1|Academy Operating Architecture]] locates these principles in the Academy-wide operating model.

## 2. Current-scope identities and human accountability

| Persona | Role and purpose | What it does not determine |
|---|---|---|
| **Lumitor (Lumi)** | Entitled programme Tutor: explain approved teaching, guide appropriate practice, request authorised handoffs and help a learner within the approved sequence. | No free-lesson teaching Tutor, autonomous curriculum redesign, access to protected keys, independent formal assessment or certification. |
| **Orbitor (Orbi)** | Routine Academy AI Support: explain approved information, request authorised account facts and route or submit a human-support request when asked. | No automatic refund, account change, unrestricted learner record or Tutor-entitlement workaround. Free users have a daily AI-support limit still to be defined. |
| **Prismor (Pris)** | Advisory Ethics: request task-authorised policy and specific material, flag concerns and uncertainty, and advise on designated disclosures or authorised audits. | Does not self-grant information, independently enforce permissions, make binding legal findings, impose penalties or monitor all private conversations. |
| **Nexor (Nex) / Masterpod** | Coordinate persona governance and prepare every denied persona request for Founder decision with minimised evidence. | Does not approve requests in place of the Founder, inherit other personas' permissions, self-activate the kill switch or bypass independently enforced checks. |

The Founder is the human reviewer for all current-scope personas. A human may review multiple personas; later a dedicated domain reviewer can be assigned. If a dedicated reviewer is unavailable, route through Masterpod to the Founder. Human reviewers' own access is independently checked for purpose, privacy and organisation scope. Routine responses already within approved authority do not require prior human approval individually; use sampling, escalation and appropriate oversight. Formal assessment, denied requests and other reserved decisions retain their separate human requirements.

Names and conversational short forms are approved in [[academy-persona-naming-rationale-and-guidelines-v1.0|Naming Guidelines]]; brand and availability checks remain outstanding. A short form is the same persona, not a separate identity or permission. Clearly identify each as AI and show its role; no impersonation.

## 3. Scope and authority principles

1. **Task-scoped, default-deny:** assess persona, requesting user, purpose, applicable account, organisation, programme, relationship, entitlement and data classification. A persona receives only authorised information needed for the task.
2. **Independent enforcement:** governed platform controls, not an AI prompt or the persona's confidence, decide and enforce access. Check when information is accessed or an action is performed. A temporarily unavailable required check does not permit protected access.
3. **Separate acts:** reading, advising, requesting and acting require distinct authority. The ability to answer a question or view an account does not itself authorise a refund, account change, policy change or other action. Sensitive actions require appropriate human approval and separately authorised execution.
4. **No self-governance:** personas can propose improvements but cannot change their own rules, charter, permissions or tool grants. Human-controlled approval, impact analysis, testing and version history apply.
5. **Independent recipient:** a handoff conveys the minimum authorised context, not the sender's authority. The receiving persona's identity, purpose and permissions are checked separately. Tell the user about the handoff without exposing sensitive internal security details.
6. **Current context:** entitlement or organisational access ending during a session stops further access dependent on it; independently authorised access is preserved. Recheck prior to execution, particularly after delay, approval or recovery.
7. **Existing legal and human boundaries:** learner approval for sensitive support access is the default with only controlled exceptions under locked sources; separate B2C/B2B accounts, sponsor limits and relevant assessment rights remain intact. Human support exceptions do not automatically grant an AI persona access.

## 4. Knowledge and memory

Lumi uses relevant approved Academy teaching content as its primary source, while general model knowledge can support explanation and examples within curriculum boundaries. Model knowledge is not automatically approved Academy policy, permission to use external sources or access to the internal vault. Orbi uses approved policies and request-relevant account facts; if it cannot confirm a policy answer it says so. Pris may consult only task-authorised governance/legal material and specifically approved programme material for a defined audit. Access to confidential or privileged material requires its own authority and review.

Optional learning memory is relevant, revisable context—not a diagnosis or the full conversation by default. Learners can inspect and request correction/removal of applicable saved context and should be able to stop optional personalisation memory. Do not automatically store sensitive circumstances or share memories across personas or personal/organisation accounts. Existing assessment evidence, progress and audit records have distinct purposes and lawful retention requirements. Apply [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]], Tutor and governance authorities; detailed notice, retention, lawful basis and memory workflow remain open.

## 5. Collaboration and denied requests

Conceptual exchange: **persona identifies a task → platform checks the request and scope → permitted recipient receives minimum necessary context → recipient responds within its independently checked authority → authorised controls govern any resulting access/action → a minimised trace links the interaction.** This is a requirements model, not a specific service or tool implementation.

For example, Lumi may ask Pris about sensitive programme-metadata disclosure. Pris advises allow/deny or uncertainty; independent controls decide and enforce. Public programme information follows approved publication and disclosure rules and the current scope's email-verification requirement; it does not automatically make lessons public. A purpose- and lesson-scoped Ethics audit begins with an authorised human or approved process, and material is separately authorised for Pris. Pris reports concerns and uncertainty to authorised humans, without silently changing content.

**Every denied persona request goes to Nex/Masterpod for Founder decision.** It stays denied while pending. Nex prepares the request, denial reason and needed context; the Founder can approve that specific request, reject it or request more information. A dedicated reviewer does not replace that Founder decision. Related automatic retries for the same request can be grouped but individual events remain; unrelated requests stay distinguishable. Founder approval is request-specific, not a standing grant, and cannot override privacy, consent, organisation or other controls. A separately authorised process rechecks current context before execution. If the user withdraws the underlying request, stop action based on it while preserving the denial's Founder review and required trace. Urgent underlying problems may be routed to authorised human support without granting denied access.

The definition of a denial versus missing context or check failure, queue capacity, urgency, user notices, safe recovery and review turnaround need design. A technical failure must not be used to exclude an actual denied persona request. If there is a conflict between this scope direction and a locked rule, record it and propose a controlled amendment rather than silently overriding either.

## 6. Tools, models and operational safeguards

A persona may request only tools approved for its role and task. Tools independently check relevant authority and return only authorised necessary information. Platform service credentials are managed separately; personas are not given passwords or unrestricted database credentials. Tool contracts, action-specific human approvals, validation, duplicate handling and outcome confirmation come later; a persona reports confirmed, pending or uncertain outcomes honestly.

Different personas may use different models subject to suitability, privacy, location, quality, cost and approval. A fallback must itself be approved and meet applicable controls. Send only task-needed authorised context; no learner-data model training is approved. India remains the learner-data storage and AI-processing target, and the limited US/EU fictional-project exception does not automatically apply to learner records or review conversations. No production model, provider or database is chosen here; LiteLLM for local testing is not a production selection. Legacy inference, vector and retrieval ADRs and inherited canon must be individually reconciled before technical decisions.

Record every persona interaction as a minimised, linked event containing appropriate participants, purpose, permission decision and outcome; a trace is not automatically a full conversation. Authorised access is purpose-limited; personas cannot silently alter or delete their own audit events. Define evidence, accuracy, retention, lawful deletion, trace failure and permitted safe alternatives with qualified review. No alternative to required tracing or Founder denial review is approved here.

The Founder-directed kill switch can pause a capability, a persona or all Academy personas. The Founder may separately authorise named people to pause; restart requires Founder approval after review. Stop safely stoppable in-flight actions, flag completed or unstoppable actions, inform affected users appropriately and recheck authority when returning. Define capacity, recovery, support continuity and tests; no operational switch is claimed.

## 7. Lifecycle, oversight and release gates

Each persona requires a charter covering purpose, supported users, responsibilities, prohibitions, approved interactions, human reviewer and escalation. Charters, permissions, models and tools change through human-controlled review, impact assessment, tests and version history. The four charters and detailed tool specifications are not approved by this architecture draft.

Use mock or synthetic data for initial testing wherever possible. Before release test both allowed and denied requests, cross-organisation access, protected assessment, required traces and kill-switch behaviour. Required failed safety or permission tests keep the affected capability unavailable until resolved, retested and approved. An authorised human reviews evidence; the Founder is current persona reviewer and specialist input may be required. Tests are evidence, not proof of complete safety. Incident reports can come from learners, staff or personas; a flag is not a final finding. Serious concerns reach an authorised human for containment and notification assessment.

## 8. Open decisions and reconciliation

- Complete the [[academy-persona-authorization-governance-source-review-v0.1|draft authorization/governance source review]] and assess whether scoped amendments are needed, including human support exceptions versus Founder review of denied persona requests. No locked source is amended here.
- Review relevant learning, Tutor, assessment and content foundations against the approved scope and resolve specific conflicts; retain learner privacy, human decisions and approved programme content.
- Establish detailed persona/function matrix, four charters, audit categories, legal/privacy handling, free Support limit, queue capacity, incident routes, user notices, release criteria and operational human capacity.
- Determine separately whether any Support or Ethics foundation is genuinely missing after source reconciliation; do not assume a separate foundation is necessary or ruled out.
- Repository name and boundaries, component/system architecture, interfaces, data design, model/provider and infrastructure decisions follow core authoring and separate approvals. No runtime, data access, service, tests or deployment is implied by this draft.

The Founder envisages approved persona charters translated into enforceable PostgreSQL-centred policies, not merely stored text. The [[academy-aws-infrastructure-and-credit-evidence-v0.1|draft infrastructure reference]] captures this AWS-first direction. Independent controls remain necessary at tools, service and file boundaries; policy implementation and service identity design follow the foundation gate.

## 9. Founder review

Review identity and role boundaries, collaboration and Founder oversight, task-limited knowledge, human support exceptions, traceability, kill switch and future vertical separation together with [[academy-operating-architecture-v0.1|Academy Operating Architecture]]. Approval of either draft does not approve the other, the detailed matrix, other locked-source amendments or the final A11 gate.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted shared persona foundation from approved scope and Founder directions for batch review. |
| v0.1 | 2026-11-23 | Linked Founder PostgreSQL-centred enforceable-policy direction; implementation remains open. |
