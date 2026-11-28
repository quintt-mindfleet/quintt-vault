---
title: "Academy and MindFleet — Persona Foundation Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-persona-foundation-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-operating-architecture-v1.0]]"
  - "[[academy-mindfleet-persona-foundation-brief-v1.0]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.2]]"
  - "[[academy-authorization-architecture-v1.1]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.1]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[academy-persona-function-interaction-matrix-v0.1]]"
  - "[[academy-persona-naming-rationale-and-guidelines-v1.0]]"
  - "[[academy-foundational-architecture-inventory-and-gap-assessment-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-persona-foundation-architecture-v1.0.md"
tags: [academy, mindfleet, personas, governance, foundation, locked]
---

# Academy and MindFleet — Persona Foundation Architecture

> **Founder-approved and locked.** Defines conceptual persona identity, authority and collaboration for Academy and potential future MindFleet reuse. It does not amend locked authorization, governance, Tutor, corpus or other sources, approve the detailed interaction matrix or charters, select systems/models or authorise code, repositories, infrastructure, deployment or release. Resolve conflicting authorities through separate controlled amendments.

## 1. Purpose and architectural level

A persona is a **distinct AI identity** with a defined purpose, human reviewer and bounded authority. It is more than a model setting or conversational name, but is not a human employee, independent legal authority or a substitute for platform-enforced controls. A persona may use an approved model and approved tools within a particular authorised task; a model, service credential, human user and persona identity are different concepts. The precise implementation and identity representation remain for later design.

Academy is the first concrete vertical for these principles. Common capabilities may later be reused in other MindFleet verticals, but no persona automatically receives a new vertical's information or authority. Applying both shared safeguards and applicable Academy rules is required. If they conflict, block the affected access and seek human review; missing vertical or organisation context must be established before dependent access. The approved [[academy-operating-architecture-v1.0|Academy Operating Architecture]] locates these principles in the Academy-wide operating model.

### Foundational mental model: a governed AI workforce

MindFleet is envisioned as an AI-native operating system in which AI personas and, potentially, delegated agents carry out meaningful work under human governance. Academy is the first bounded proof of that direction: the Tutor is an active teaching workforce capability, not merely a static chatbot or a requirement to staff a conventional cohort-training centre. This is a conceptual foundation, not proof of a live system, staffing model, economies of scale or release readiness.

Think of a governed work request as **who → for whom and why → may do what → using which resources → who reviews → what happened**:

- **Who:** an identifiable AI persona or separately identifiable delegated agent acts, distinct from the model, a service credential and the human requester. A shared model or service must not erase the ability to attribute actions to the actual authorised actor.
- **For whom and why:** the user, purpose, task and applicable vertical, organisation and other context define the boundary. An actor is not itself automatically a tenant; a tenant identifies an applicable customer boundary. Shared infrastructure does not share authority or learner records.
- **May do what:** a human-approved charter defines purpose, responsibilities and limits; approved requirements are translated into enforceable rules and checked independently at the relevant data, tool and action boundaries. Read, advise, request and act are separate. An instruction or charter text alone is not the enforcement mechanism.
- **Using which resources:** approved content, tools, services and models provide task-limited capabilities. A persona does not receive unrestricted credentials or authority from a handoff; recipients and each operation are independently checked. Production identity and infrastructure choices remain open.
- **Who reviews:** a named accountable human reviews according to the risks and rules; routine authorised responses need not each be preapproved. Human reserved decisions remain human, including independent authorised formal assessment and certification. AI may teach, support practice and offer advisory assessment input; it does not independently decide formal outcomes or certify.
- **What happened:** record minimised linked evidence of the actor, relevant context and purpose, permission decision and outcome, including protected data access or action as appropriate. Handoffs must link the sender and recipient without inheriting privileges. Separate audit visibility, conversation content and retention are governed by purpose and privacy.

**Example:** A learner asks Lumi for an explanation. The platform establishes the learner and Lumi, checks the programme entitlement and purpose, and permits only appropriate lesson access. Lumi teaches within its charter. If Lumi asks another agent for help, the recipient is checked separately and receives only needed context. A denied persona request stays denied and goes to Nex for Founder review. Records link the participating identities, decision and outcome without automatically preserving the whole conversation. This describes required behaviour, not an implemented workflow.

### Growth and existing persona source material

The Founder envisions **13 personas, 117 leads** (including orchestrators, personas and specialists), and **615 ground-worker specialists** for the wider MindFleet workforce. These figures express future vision; their relationships, overlap, allocation, identity granularity and deployment are not yet defined or approved. Academy's four named personas are its present scope, not a commitment to build the wider workforce now. Extend common identity, permission, oversight, trace and lifecycle principles to future actors only under separately approved scope; no automatic cross-vertical access follows.

The vault already has **13 persona directories** in `04_Personas/`, with scope, prompt and routing material: [[masterpod-Scope-v1.0|masterpod]], [[researchpod-Scope-v1.0|researchpod]], [[ctopod-Scope-v1.0|ctopod]], [[chropod-Scope-v1.0|chropod]], [[cfopod-Scope-v1.0|cfopod]], [[salespod-Scope-v1.0|salespod]], [[cmopod-Scope-v1.0|cmopod]], [[pmopod-Scope-v1.0|pmopod]], [[legalpod-Scope-v1.0|legalpod]], [[supportpod-Scope-v1.0|supportpod]], [[designpod-Scope-v1.0|designpod]], [[ethicspod-Scope-v1.0|ethicspod]] and [[coopod-Scope-v1.0|coopod/Thaarai]]. Their frontmatter statuses differ, and some content contains historical operational claims or internal status wording that needs verification. They are legacy source material for the redesign, not proof of running agents or automatic Academy charters. Preserve their existing statuses and authorities; review each relevant document and reconcile any conflicts before reuse or amendment. No automatic one-to-one mapping of Lumi, Orbi, Pris or Nex to an older persona is established here.

### From foundation to later work

This foundation articulates the shared mental model and non-negotiable boundaries. After required foundational acceptance and reconciliation, **A11 system/component architecture** can define the identity, authorization, trace and integration approach; specifications, data structures, executable rules and contracts follow. Individual persona charters and agent designs can be developed as a coordinated persona workstream aligned with those layers, if subsequently agreed; this architecture does not create a new formal PMO phase or settle its sequence. Review existing legacy sources before defining each persona; decisions about repositories, models, services and deployment remain separate.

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

Each persona requires a charter covering purpose, supported users, responsibilities, prohibitions, approved interactions, human reviewer and escalation. Charters, permissions, models and tools change through human-controlled review, impact assessment, tests and version history. The four charters and detailed tool specifications are not approved by this architecture.

Use mock or synthetic data for initial testing wherever possible. Before release test both allowed and denied requests, cross-organisation access, protected assessment, required traces and kill-switch behaviour. Required failed safety or permission tests keep the affected capability unavailable until resolved, retested and approved. An authorised human reviews evidence; the Founder is current persona reviewer and specialist input may be required. Tests are evidence, not proof of complete safety. Incident reports can come from learners, staff or personas; a flag is not a final finding. Serious concerns reach an authorised human for containment and notification assessment.

## 8. Open decisions and reconciliation

- Complete the [[academy-persona-authorization-governance-source-review-v0.1|draft authorization/governance source review]] and assess whether scoped amendments are needed, including human support exceptions versus Founder review of denied persona requests. No locked source is amended here.
- Review relevant learning, Tutor, assessment and content foundations against the approved scope and resolve specific conflicts; retain learner privacy, human decisions and approved programme content.
- Establish detailed persona/function matrix, four charters, audit categories, legal/privacy handling, free Support limit, queue capacity, incident routes, user notices, release criteria and operational human capacity.
- Determine separately whether any Support or Ethics foundation is genuinely missing after source reconciliation; do not assume a separate foundation is necessary or ruled out.
- Repository name and boundaries, component/system architecture, interfaces, data design, model/provider and infrastructure decisions follow core authoring and separate approvals. No runtime, data access, service, tests or deployment is implied by this architecture.

The Founder envisages approved persona charters translated into enforceable PostgreSQL-centred policies, not merely stored text. The [[academy-aws-infrastructure-and-credit-evidence-v0.1|draft infrastructure reference]] captures this AWS-first direction. Independent controls remain necessary at tools, service and file boundaries; policy implementation and service identity design follow the foundation gate.

## 9. Founder approval and remaining gate

The Founder approved this Persona Foundation and the [[academy-operating-architecture-v1.0|Academy Operating Architecture]]. Approval does not approve the detailed matrix, individual charters, other locked-source amendments or the final A11 gate; outstanding reconciliation remains.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted shared persona foundation from approved scope and Founder directions for batch review. |
| v0.1 | 2026-11-23 | Linked Founder PostgreSQL-centred enforceable-policy direction; implementation remains open. |
| v0.1 | 2026-11-23 | Articulated the governed AI workforce mental model, future vision, traceable identity and legacy persona review boundaries. |
| v1.0 | 2026-11-23 | Founder approved and locked the reviewed foundation; the v0.1 draft is preserved, with reconciliation and A11 gate still open. |
