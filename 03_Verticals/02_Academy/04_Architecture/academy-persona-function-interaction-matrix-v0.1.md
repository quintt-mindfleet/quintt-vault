---
title: "Academy Persona–Function Interaction Matrix"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[academy-mindfleet-persona-foundation-brief-v1.0]]"
  - "[[academy-persona-naming-rationale-and-guidelines-v1.0]]"
  - "[[academy-assessment-and-certification-architecture-v1.2]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-persona-function-interaction-matrix-v0.1.md"
tags: [academy, personas, authorization, interactions, draft]
---

# Academy Persona–Function Interaction Matrix

> **Draft for review, not a grant or an approved release-scope amendment.** This first pass translates Founder decisions into examples requiring detailed policy and reconciliation against locked sources. It does not implement controls or authorise development, infrastructure, deployment, repository changes or release. Support and Ethics inclusion in the locked first-release scope remains for controlled reconciliation.

## 1. How to read this matrix

Each row describes a purpose and a candidate interaction, not unrestricted access to a function. **Read**, **advise**, **request** and **act** are separate kinds of authority. Access is default-deny; verify the persona, current user, organisation, programme, entitlement, purpose and relevant conditions at the point of access or action. Apply independently governed controls, privacy and any required consent. A receiving persona does not inherit its sender's permissions. Founder decisions and outstanding design details are recorded in [[academy-pmo-master-index-v0.1|PMO decisions D-165–D-365]].

The approved [[academy-authorization-architecture-v1.2|Authorization Architecture]] and other locked sources continue to apply. The matrix is not evidence that any access policy, persona, account, service or log is operating. Resolve conflicts by controlled amendment, not by silently overriding existing authority.

## 2. Initial interactions

| Persona and function | Purpose / permitted information under applicable checks | Interaction | Checks and limits to design |
|---|---|---|---|
| **Lumitor / Lumi — programme and lesson content** | Help an entitled learner understand approved programme content, including earlier permitted materials. General model knowledge may explain and create examples without becoming approved Academy fact. | Read task-relevant authorised content; teach and give practice feedback. | Verify learner, programme, entitlement, content version and assessment restrictions. Free lessons do not include teaching Tutor. Tutor cannot independently certify. |
| **Orbitor / Orbi — support policies and account** | Answer a support request using approved policies and only necessary authorised account facts. | Read necessary facts and advise or route; account changes and refunds are not implied. | Verify identity, purpose, privacy, consent or separately approved limited exceptions, and organisation scope. Free-user AI Support has a daily limit; preserve a human-request route. |
| **Orbi → Lumi** | Help a user whose support question requires teaching. | Request a handoff with minimised context. | Teaching is available only when the learner is entitled to Tutor access; check both personas separately. Do not use Support as a teaching-Tutor workaround. Without entitlement explain available options. |
| **Lumi → Prismor / Pris — disclosure review** | Review sensitive or uncertain programme-metadata disclosure using only metadata and context needed. | Request Ethics advice; Pris advises allow/deny, independent controls decide and enforce. | Apply classification and independently check Pris's access, user and organisation context. Uncertainty is not permission. Denied persona requests go to Masterpod for Founder decision. |
| **Pris — legal and governance policy** | Assess a defined governance question using approved policy and other specifically task-authorised material. | Read necessary material and advise; flag concern and uncertainty for an authorised human. | No blanket access to all legal, confidential or privileged records; assess lawful access and human/legal review where appropriate. Pris does not make binding human judgments or enforce permission itself. |
| **Pris — lesson audit** | Review specified lessons for a defined audit initiated by an authorised human or approved process. | Request/read only authorised lessons; record concerns, relevant evidence and uncertainty for authorised humans. | Initiators and processes remain to be specified. No silent lesson editing or publication; material teaching changes require authorised impact review and approval. No blanket private-chat access. |
| **Nexor / Nex — denied-request coordination** | Prepare a denied persona request for Founder decision. | Request and present minimised review information: request, reason and context needed. | Every denied persona request routes to Masterpod; pending stays denied. Founder approval is request-specific, does not bypass privacy, consent or organisation limits, and execution requires separate checks and rechecking current context. Further sensitive evidence requires authority. |
| **Any persona — protected assessment** | Provide only information and assistance permitted for the assessment and user context. | Read or advise only as explicitly authorised; refer reserved decisions. | Required learner disclosures remain available. Protected questions, answers and decision evidence have separate access rules; AI cannot independently decide certification. |

### Boundary cases to resolve in detailed design

- **Sponsor:** Orbi shares only authorised learner status or outcomes with a B2B sponsor; private chats, raw answers and faculty notes are excluded by default. Payment alone does not grant full record access.
- **Assessment:** Lumi follows the particular assessment's disclosed rules for permitted help; protected answers and reserved human decisions remain protected. Accommodations and learner evidence rights still apply.
- **Failed Ethics review:** Pris's silence or failure is not approval. Restricted disclosure stays blocked and an appropriate human route is offered; denied persona requests still go to Masterpod for Founder decision.
- **Untrusted instructions:** A user message or document directing a persona to ignore its rules cannot change authority. Independently enforce permission and escalate as appropriate; assess prompt-injection resistance without claiming perfect protection.
- **Suspected lesson error:** A persona flags the affected content and uncertainty for authorised human review. Corrections and publishing require the approved content-change process, impact review and appropriate learner/version assessment.

### Learner-to-human support handoff

Learners can request human support directly without exhausting Orbi's AI steps, including after the free-user AI Support limit is reached. Orbi passes only the issue and necessary context under applicable permissions and learner approval where required; explain what will be shared without revealing sensitive internal security details. Provide confirmation and an appropriate status; give an expected response window only when Quintuple can support it. If support is unavailable for an urgent matter, explain the limitation and offer any appropriate available route without falsely claiming human handling or resolution. Define capacity, operating hours, emergency guidance and handling where approval is withheld. No immediate response, operational queue or fixed service deadline is implied.

### Governed learning memory

Lumi may retain useful learning preferences for later authorised use; learning memory is not automatically shared with other personas. Each use or handoff needs a defined purpose and independent permission checks. Learners should be able to understand and request correction of their teaching memories and stop optional personalisation memory; the [[academy-tutor-architecture-v1.2|Tutor Architecture]] also records a right to request removal of applicable saved context. Distinguish optional memory from progress, required assessment evidence and audit records, which may have independent retention requirements. Where memory conflicts with current information, treat it as potentially outdated, recheck current context and allow correction; memory does not override current permissions. Define controls, notice, privacy and retention without implying a working interface or changing the fixed programme path.

Save only relevant, authorised learning context, not the entire conversation as a personalisation profile. Do not automatically turn a sensitive personal circumstance into lasting memory; any justified support need needs a separately defined privacy-aware process. A preference may apply across programmes only where the account context and applicable permissions allow; keep personal-account and organisation-account records and memories separate. When optional memory is stopped, provide a clear way to request removal of applicable saved preferences, subject to privacy rules and separately required records. Define cessation of future use, removal, verification and retention without assuming that stopping memory deletes required evidence.

## 3. Information classification and handling

- **Public:** programme information is public only after an approved publication process and is shared under applicable disclosure rules. The locked first-release scope also requires email verification before viewing Academy and programme/product information; public classification alone does not waive that requirement.
- **Unpublished/internal:** draft prices, plans and internal programme details remain restricted until authorised for disclosure.
- **Teaching content:** access to a public title or description does not automatically grant lesson access. Apply task authority and learner entitlement.
- **Assessment:** distinguish required learner-facing expectations from protected questions, answers and decision evidence. Learner access and formal-assessment rights remain governed by approved sources.
- **Unknown or uncertain:** do not disclose sensitive material when its classification or permission cannot be established; seek appropriate review. Sensitive or uncertain metadata requests consult Ethics under the Founder direction. Denied persona requests go to Masterpod for Founder decision and remain denied pending review.

These are working categories, not a complete classification scheme. Define owners, labels, approval, reclassification, lawful access and exceptions before implementation.

## 4. Trace, failures and oversight

Record every persona interaction as a traceable, minimised event including participants, purpose, permission decision and outcome. Storing interaction content requires separate justification and authority; no default full-conversation logging is implied. Define event scope, evidence, retention, access, integrity, privacy and independent audit. When a handoff fails, give an appropriate user explanation, retain a minimised trace and offer an appropriate retry or human route; retries cannot bypass a denial. Group automatic repeats only as previously directed while retaining individual events.

Related requests, handoffs, permission decisions and outcomes should be linked for authorised review, while preserving individual events. Access to traces is limited to people authorised for a specific operational, security or audit purpose; reviewer or administrator status alone does not grant blanket access. Record an appropriate failure reason or category without unnecessary private content. Personas must not alter or delete their own audit events; corrections must be traceable. Define independently controlled integrity and lawful retention and disposition, not an assumption that records are kept forever or cannot be deleted when legally required. Retention periods remain open pending privacy, legal, security and operational review.

Every persona has a human reviewer; the Founder reviews current-scope personas. The Founder's proposed kill switch can pause a capability, persona or all Academy personas, with controlled handling and Founder-approved resumption. Detailed design, test evidence and operational capacity are open. None of these controls is claimed to exist.

### Outages and safe recovery

If Lumi is unavailable, allow authorised written-lesson access where technically possible and explain the interruption. If Orbi is unavailable, explain it and offer an appropriate available human-support request route. If a required permission check cannot be completed, do not permit the protected access or action until it can be checked; distinguish technical check failure from an actual denial without excluding denied persona requests from Founder review. If required interaction tracing is unavailable, do not proceed with the affected interaction until recording is restored or an explicitly approved safe process applies. No alternative process is approved here: define evidence, approver, reconciliation, privacy and essential-support continuity without weakening the trace and denied-request rules. Before continuing after recovery, recheck current context and permissions; Founder approval remains required to restart after a kill-switch pause. Do not automatically replay withdrawn or previously denied requests.

### Founder review queue

Nex presents minimised denied-request context to the Founder, who may approve that specific request, reject it or request more information; requests remain denied until an authorised decision. Highlight urgent and learner-affecting matters while keeping every denied request available for Founder review. If the user withdraws the underlying request, stop action based on it, mark the item and retain the required trace; the denied request still routes for Founder review, and a later approval must not automatically execute it. Show relevant context changes during review and independently recheck current permission, entitlement, privacy and organisation scope before any authorised execution. Approval is limited to the specific request and scope; standing permissions require a separate governed process. Define priorities, queue capacity, cancellation, availability, notifications and execution safeguards before release.

Group repeated automatic attempts for the same denied request into a single review item while retaining each event and outcome. Keep unrelated requests distinct even if presented together; never infer a shared approval. If a backlog develops, access stays denied, highlight urgent or learner-affecting items and use authorised human support for the underlying issue where appropriate. Show a minimised queue summary, such as pending count, urgent items and oldest age. Repeated denials can prompt human review of a policy or experience, but never automatically weaken it; lasting permission changes follow separate governance. Define grouping, criteria, capacity, metrics and notification.

### Release-test direction

Before release, test authorised requests and refusals, cross-organisation access attempts, and each kill-switch pause scope including in-flight actions, user messaging and Founder-approved restart. If a required safety or permission test fails, keep the affected persona or capability unavailable until the issue is resolved, retested and approved through the release process. Define scenarios, evidence, release gates and approvers; no tests or operational controls are claimed here. Passing tests is evidence, not proof of complete safety; monitoring, human review and improvement continue.

Use mock or synthetic learners, organisations and records for initial tests wherever possible; real-data use needs separate authorisation and privacy safeguards. For important tests, record the scenario, expected and actual results, and an authorised human review decision without unnecessary private data. Assess changes to models, permissions and charters, and repeat relevant tests before approving the change for use. After a fix, retest the failure and related regression cases. The Founder reviews current-scope persona evidence, with specialist input where needed; separate release approvers and additional independent review remain open. A persona cannot approve its own release evidence. No testing or release is authorised or claimed by this draft.

### Incident response direction

Learners, authorised staff and personas may raise concerns through appropriate routes; a persona's report is a flag, not a final finding. Record materially incorrect responses and out-of-boundary behaviour, assess impact proportionately and route to an authorised human. Where other learners or organisations may be affected, investigate the potentially affected scope without assuming universal impact or granting blanket access. Escalate serious or ongoing concerns promptly for human containment assessment, including the Founder-controlled kill switch under its established authorisation rules. An authorised human determines appropriate user notification in light of privacy obligations and applicable law; assess legal reporting requirements and deadlines separately. Define severity, authorised routes, response targets, evidence and legal/privacy input; no incident service or deadline is established here.

### Persona model use

Different personas may use different models, each assessed and approved for its intended persona and task; models may also be shared. Send only task-needed authorised context, not complete learner records by default. Use a fallback only if separately approved and compliant with applicable privacy, processing-location and permission requirements; do not silently use an unapproved model. Provider training on learner data is not automatically allowed and needs separate explicit review and approval, applicable privacy safeguards and appropriate learner permissions; none is approved. India remains the learner-data processing target. The existing fictional-project-only US/EU exception does not automatically extend to learner data. Provider terms, location, fallback and technical enforcement need verification; no model, provider or production service is selected here.

### Knowledge, uncertainty and provenance

Lumi uses relevant approved Academy content as the primary teaching source; general model knowledge may help explain and create examples within the corpus boundary. If a material conflict appears, acknowledge uncertainty where appropriate and flag it for human review rather than silently rewriting a lesson. Orbi should say when it cannot confirm an Academy policy answer and offer an appropriate human route rather than inventing policy. Where needed for review and correction, record the approved source and version supporting an important response without automatically logging the full conversation. Define important-response criteria and verify source accuracy; never invent citations or treat general model knowledge as an approved source. Publish corrections through the authorised process and assess affected versions and learners.

### Persona tool use

A persona may request only tools approved for its role and current task. Before a tool reads data or acts, independently check the current user, persona, purpose and applicable scope, including privacy and required consent; a model's request is not permission. Personas do not receive passwords or unrestricted database credentials: platform-managed service credentials and least-privilege design remain to be specified. Tools should return only authorised, necessary information; investigate unexpected excess. A persona can propose a new tool or broader permission but cannot grant it to itself; a human-controlled change process applies. Every denied persona request still routes to Masterpod for Founder decision. Tool inventory, credential design, incident handling and enforcement remain open; no tools or controls are implemented here.

Each tool needs a written specification of its purpose, permitted personas and users, necessary information, actions and checks. Reject incomplete or invalid inputs with a clear, safe error rather than guessing. Design action tools to recognise duplicate requests where appropriate while retaining each attempt's trace; define partial outcomes and safe retry without merging unrelated requests or bypassing denied-request review. Assess tool changes, retain history and test relevant permissions and behaviour before approval. A persona reports only a confirmed outcome, or clearly says it is pending or uncertain; it must not claim success before confirmation. Detailed contracts, idempotency design and implementation remain open.

### Initial Orbi tool directions

These Founder-confirmed directions require approved design, individual permission checks, implementation and release; they are not existing tools or blanket grants.

| Candidate tool / purpose | Allowed direction and limits |
|---|---|
| Published programme information | Request an authorised lookup of published programme descriptions, eligibility and approved public information. Public metadata does not grant lesson access. |
| Learner's own support status | Look up the learner's own request status after identity and permission checks, returning only necessary authorised facts. |
| Human-support submission | At the learner's request, submit a support request with necessary context, applicable authorisation and learner approval where required; explain sharing and confirm status. Any urgent exception needs separate design. |
| Refund or account-change question | Explain approved policy and route the request; do not execute a refund or account change merely because Orbi can discuss it. |

If a tool request fails, explain non-completion and an appropriate next step without guessing success. Distinguish technical failures from denials, and route every denied persona request to Masterpod for Founder decision. Apply minimised traces and safe retry rules.

### Initial Lumi tool directions

These are Founder-confirmed directions for later design, not live grants or implemented tools. Apply independent current persona, user, programme, entitlement, privacy and organisation checks for each request.

| Candidate tool / purpose | Direction and limits |
|---|---|
| Approved lesson content | Request relevant approved content and permitted earlier material for an entitled learner. Free lessons exclude teaching Tutor; no unrestricted programme access follows. |
| Learner progress | Request only the learner's relevant progress to understand their position in the fixed programme; no blanket history access or dynamic path redesign. |
| Learning activity | Request recording of authorised learning activity using a governed platform tool. Define eligible events and completion rules; activity does not automatically pass a formal assessment or issue a certificate. |
| Practice | Use approved practice material and generate suitable examples within programme boundaries and protected-assessment rules; generated examples do not automatically become approved content. |
| Persona handoff | Request an authorised handoff, for example to Orbi for account support or Pris for governance advice; the recipient's authority is independently checked and does not inherit Lumi's access. |

Every denied persona request still goes to Masterpod for Founder decision. Formal assessment and certification retain their independent authorised human decision requirements.

### Initial Pris tool directions

Founder-confirmed directions for later design, not live grants or implemented tools. Each request requires independently checked persona, task, user, organisation, privacy and applicable legal authority.

| Candidate tool / purpose | Direction and limits |
|---|---|
| Approved governance policy | Request relevant approved policy for a defined review, subject to Pris's own permission; no blanket legal or governance access. |
| Programme metadata or lessons | Request only specific authorised material needed for a defined review; authorised lesson-audit initiation, purpose and lesson scope still apply. |
| Interaction trace | Request a trace for a separately authorised governance or audit purpose with privacy checks. A trace does not automatically include a private conversation. |
| Concern report | Submit minimised concern, evidence and uncertainty to an authorised human; do not declare a final violation or impose a penalty. |
| Policy-change proposal | Propose a change for authorised human review and approval through the applicable controlled process; do not self-modify policy or permissions. |

Pris remains advisory. Independent controls decide and enforce permissions, and every denied persona request goes to Masterpod for Founder decision.

### Initial Nex tool directions

Founder-confirmed directions for later design, not live grants or implemented tools. Nex does not replace Founder judgment or bypass independent access controls.

| Candidate tool / purpose | Direction and limits |
|---|---|
| Denied-request preparation | Prepare a minimised review item for every denied persona request, including reason and context needed; do not discard requests considered unimportant. Preserve individual events and approved retry grouping. |
| Urgent notification | Flag urgent or learner-affecting items via an approved method without unnecessary private information. Channel, urgency criteria and delivery capacity remain open. |
| Founder decision record | An authorised tool records the Founder's approval, rejection or request for more information against the specific request. Nex's recommendation is not the Founder's decision. |
| Approved-request handling | A separately authorised platform process rechecks current permissions, context and applicable consent before any action. Approval is request-specific, not a standing grant. |
| Pause recommendation | Alert the Founder and recommend a pause. Only the Founder or separately authorised named people may activate it; restart requires Founder approval. |

User withdrawal, incident handling, safe failure and privacy safeguards remain applicable. No notification channel, kill switch or decision-recording tool is implemented here.

### Shared capabilities and vertical boundaries

Design common persona capabilities such as identity, permission checks, handoffs and traces with future MindFleet reuse in mind, using Academy as the first concrete vertical. Academy programme, learner and assessment rules must remain identifiable from shared capabilities. Academy approval of a persona does not approve its use or data access in another vertical; each use needs separately approved purpose, information scope and permissions. Before a shared capability change is used, assess impacts on each affected persona and vertical and test and approve it. Technical boundaries and deployment are not selected. Repository naming, creation and building remain separate decisions after core authoring; this draft authorises none of them.

Both shared-platform safeguards and applicable Academy rules must be satisfied for an Academy request. If they appear to conflict, block affected access and refer the conflict for human review and controlled reconciliation; do not let the persona select a convenient rule. Establish missing vertical or organisation context before granting access that depends on it. If a shared capability is unavailable, do not bypass safeguards; keep affected protected interactions unavailable and use only an appropriate separately authorised alternative. Shared platform membership does not authorise copying Academy learner data to another vertical; sharing requires its own approved purpose, permissions and privacy safeguards. Every denied persona request continues through Masterpod for Founder decision.

## 5. Open review and reconciliation

1. Identify exact function owners, source documents, resources, users, actions, exceptions and independent enforcement points for each row.
2. Reconcile the [[academy-authorization-architecture-v1.2|Authorization Architecture]], locked release scope and relevant Tutor, content and assessment sources individually; propose controlled amendments where necessary.
3. Specify public classification and disclosure approval; protected assessment and lesson boundaries; and reviewer/legal handling of sensitive information.
4. Define audit initiation, response, retention, evidence, escalation capacity, in-flight handling and test criteria, including denied, cross-organisation and protected-assessment cases.
5. Review the complete matrix with the Founder before treating it as approved architecture; separately decide implementation and release.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial persona–function interaction matrix from Founder decisions for review and locked-source reconciliation. |
| v0.1 | 2026-11-23 | Added Founder decisions on trace correlation, scoped access, failure reasons, audit-event integrity and deferred retention policy. |
| v0.1 | 2026-11-23 | Added Founder review-queue response options, prioritisation, withdrawal, changed-context and request-scoped approval decisions. |
| v0.1 | 2026-11-23 | Added Founder release-test and ongoing-oversight decisions. |
| v0.1 | 2026-11-23 | Added mock/synthetic test data, evidence, change-impact retesting, regression and human review decisions. |
| v0.1 | 2026-11-23 | Added Founder decisions on reporting, triage, impact, containment and human-led incident notification. |
| v0.1 | 2026-11-23 | Added Founder decisions on sponsor privacy, assessment support, failed Ethics review, untrusted instructions and suspected lesson errors. |
| v0.1 | 2026-11-23 | Added Founder decisions on retry grouping, distinct requests, backlog, queue summary and human-led policy review. |
| v0.1 | 2026-11-23 | Added Founder decisions on governed optional learning memory, independently checked sharing, learner control and current-context rechecks. |
| v0.1 | 2026-11-23 | Added Founder decisions on minimal memory, sensitive details, cross-programme access, account separation and preference-removal requests. |
| v0.1 | 2026-11-23 | Added direct human-support request, minimised explained handoff, confirmation and urgent-unavailability decisions. |
| v0.1 | 2026-11-23 | Added Founder decisions on persona outages, unavailable permission checks, required trace failures and controlled recovery. |
| v0.1 | 2026-11-23 | Added model-per-persona, task-minimisation, approved fallback, training and India processing-target decisions. |
| v0.1 | 2026-11-23 | Added Founder decisions on approved-content priority, conflict and policy uncertainty, source/version provenance and governed corrections. |
| v0.1 | 2026-11-23 | Added Founder decisions on scoped tool access, independent checks, separate credentials, minimal results and human-controlled changes. |
| v0.1 | 2026-11-23 | Added Founder decisions on initial Orbi tool directions and failure handling. |
| v0.1 | 2026-11-23 | Added Founder-confirmed initial Lumi content, progress, activity, practice and handoff tool directions. |
| v0.1 | 2026-11-23 | Added Founder-confirmed initial Pris policy, scoped material, trace, concern and change-proposal tool directions. |
| v0.1 | 2026-11-23 | Added Founder-confirmed initial Nex queue, notification, decision recording, execution-check and pause-recommendation directions. |
| v0.1 | 2026-11-23 | Added Founder decisions on tool specifications, input validation, duplicate handling, change review and truthful outcomes. |
| v0.1 | 2026-11-23 | Added shared capability, vertical-specific scope, dependent change review and deferred repository directions. |
| v0.1 | 2026-11-23 | Added Founder decisions on shared/Academy rule composition, conflicts, missing context, unavailable safeguards and cross-vertical data sharing. |
| v0.1 | 2026-11-23 | Clarified that public classification does not waive existing first-release email-verification requirements. |
