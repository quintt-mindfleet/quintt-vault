---
title: "Academy — First-Release Persona Scope Amendment Proposal"
type: vertical-kb
status: archived
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23]]"
  - "[[academy-authorization-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23]]"
  - "[[academy-tutor-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[academy-mindfleet-persona-foundation-brief-v1.0]]"
  - "[[academy-persona-function-interaction-matrix-v0.1]]"
  - "[[academy-architecture-reconciliation-register-v0.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/Approved-Proposals/academy-first-release-persona-scope-amendment-proposal-v0.1.md"
tags: [academy, personas, first-release, scope, amendment, approved]
---

# Academy — First-Release Persona Scope Amendment Proposal

> **Founder-approved proposal, archived after incorporation into [[academy-product-scope-and-first-release-boundary-v0.2-superseded-2026-11-23]].** This approval does not approve the persona matrix, amend other locked authorities, or authorise implementation, infrastructure, repository changes, deployment or release. Related locked architectures must be assessed and amended separately where necessary.

## 1. Why this proposal is needed

The locked [[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23|Product Scope v0.1]] includes a paid text Tutor, human support and governance, but does not explicitly include Orbi, Pris or Nex as first-release AI persona capabilities. Its §4.1 says the first two AG and FDE lessons are free, in text and prepared English audio, **without AI tutor access**, and free users can raise a support request. Its §9.4 says paid users may use the Tutor for simpler support and free and paid users can raise an in-Academy support request, with email follow-up where appropriate. The Founder wants a controlled proposal for a distinct, routine AI Support persona, advisory Ethics and Masterpod review coordination, while preserving those free-learning and human-support safeguards.

This is a proposed **product-scope change**, not evidence these personas exist or a declaration that the whole MindFleet operating system or future verticals are in release. The first concrete vertical remains Academy. The [[academy-persona-function-interaction-matrix-v0.1|interaction matrix]] is a draft used to inform detailed requirements, not an approved permission grant.

## 2. Proposed controlled changes to Product Scope v0.1

The following is proposed wording and scope for Founder review. On approval, incorporate the approved text into a new controlled version; preserve the prior scope document and approved proposal. Resolve wording with the source context rather than deleting existing requirements.

### A. First-release summary — add persona capabilities to §2

> First-release Academy scope includes Lumitor (Lumi), the paid programme Tutor; Orbitor (Orbi), a distinct AI Support persona for routine Academy questions; Prismor (Pris), an advisory Ethics persona for defined governance consultations and authorised audits; and Nexor (Nex), the Masterpod persona capability for preparing denied persona requests for Founder review. These are distinct AI identities with purpose- and task-limited authority, human oversight, independently enforced permissions and traceable interactions. Exact functions, implementation and release evidence require approved detailed requirements and testing.

Lumi's paid entitlement, disclosed assessment controls, independent human assessment and existing programme boundaries remain unchanged. Names and short forms are approved in [[academy-persona-naming-rationale-and-guidelines-v1.0|Persona Naming Guidelines]]; brand and availability checks are not complete.

### B. Free experience — clarify §4.1 without adding a teaching Tutor

> Email-verified free users may use Orbi for routine Academy support subject to an AI-support daily usage limit. The first two AG and two FDE lessons remain free in text and prepared English audio **without teaching Tutor access**. Orbi must not use Lumi or otherwise provide teaching as a workaround for the Tutor entitlement. Free users can request human support, including when the AI-support limit is reached; explain the limit and offer an appropriate support-request route.

**Open:** exact limit, what counts, reset, notice, fair operation, urgent handling and capacity. This proposal does not approve paid extra credits, a premium platform subscription or any new charge. It does not waive §3.1's existing requirement for email verification before viewing Academy and programme/product information or starting free lessons. Public classification is not a waiver of that existing access requirement.

### C. Support and human route — clarify §9.4

> Orbi answers routine Academy support questions using approved policies and request-relevant authorised information. It may explain policy and help submit a human-support request when asked, subject to independent permissions, privacy and applicable learner approval. It does not automatically gain authority to change accounts or issue refunds. Paid learners retain the Tutor access already defined by scope and entitlement; define the division of routine support between Lumi and Orbi in detailed requirements without removing existing support capabilities. Free and paid users may request human support directly without exhausting AI steps. Provide confirmation and an appropriate status; set response windows only when operationally supportable.

Human support is a **release requirement**, not a promise of immediate response. Its staffing, availability, urgent cases, secure handoff, capacity and realistic communications must be specified and evidenced. Sensitive support access defaults to learner approval and minimum necessary scope, with only controlled exceptions and other requirements in [[academy-authorization-architecture-v1.1-superseded-2026-11-23|Authorization Architecture §4.2]] and [[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23|Governance Requirements]].

### D. Ethics and denied-request coordination — add to governance scope in §9

> Pris provides advisory governance review for defined, authorised tasks, including consultation on sensitive or uncertain programme-metadata disclosures and purpose- and lesson-scoped audits initiated by an authorised human or an approved process. Pris may flag concerns, relevant authorised evidence and uncertainty to an authorised human. It does not enforce permissions, make binding legal or human decisions, self-grant access, automatically monitor private Tutor conversations, silently amend lessons or impose penalties. Independent platform controls decide and enforce permission.
>
> Every denied persona request is routed through Nex/Masterpod for Founder decision. Nex prepares a minimised item; the Founder may approve the specific request, reject it or ask for more information. The request stays denied pending an authorised decision. Repeated automatic attempts for the same request may be grouped, but individual events are retained and unrelated requests remain distinct. Founder approval does not bypass learner approval, privacy, organisation boundaries, entitlement or separate current-context and execution checks. If the underlying user request is withdrawn, stop action based on it and mark the item; the denied request still goes for Founder review. Urgent matters may use an appropriate authorised human-support route without granting denied access.

**Open:** exact first-release audit/consultation triggers, approved initiation processes, denial definitions, queue capacity, priority, evidence, review turnaround, urgent support availability and failure recovery. No automatic approval or fixed response deadline is proposed. A queue outage or unrecordable interaction must not silently bypass controls; any safe alternative needs separate approval and must preserve traceability and Founder review of every denial.

### E. Scope-level safeguards and release readiness — clarify §§9–10

> All four personas identify themselves as AI. Reading, advising, requesting and acting require separately scoped authority; each receiving persona is checked independently. Persona interactions have minimised, traceable events, with access and retention governed separately. The Founder has a designed kill-switch capability to pause a persona, a capability or all Academy personas; separately named people may be authorised to pause, while restart requires Founder approval. No persona can approve its own permissions or release evidence.
>
> Before release, use mock or synthetic data wherever possible to test permitted and denied requests, cross-organisation boundaries, protected-assessment cases, interaction traceability and each kill-switch scope, including in-flight actions and recovery. Required failed safety or permission tests keep the affected capability unavailable until fixed, retested and approved through the release process. An authorised human reviews evidence; the Founder is the current-scope persona reviewer. Testing is evidence, not proof of complete safety. Operational release requires separate authorisation.

The intended free Support limit, end-to-end queue, human-support capacity, AI provider terms, privacy and legal obligations, location verification, cost and safety controls, realistic test evidence and incident/retention policies are **open release dependencies**, not demonstrated capabilities. India remains the target for learner-data storage and AI processing; the fictional-project-only US/EU exception does not automatically extend to learner data or review conversations. No specific production model, database, infrastructure service or fallback is selected here.

## 3. Locked-source impact and required reconciliation

| Source | Existing authority and impact | Controlled follow-up |
|---|---|---|
| [[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23|Product Scope §§2, 3.1, 4.1, 9–10]] | Describes paid Tutor, verified free experience, human support and significant-event audit, but not these named first-release AI Support, Ethics and Nex capabilities. | This proposal requests a controlled product-scope amendment only. Preserve all other clauses and the earlier version; confirm exact replacement/addition text before promotion. |
| [[academy-authorization-architecture-v1.1-superseded-2026-11-23|Authorization Architecture]] | Default-deny, human roles, B2B separation, sensitive support approval and specific exceptions remain binding. Persona tool and denied-request directions require explicit interaction with these controls. | Conduct a clause-level comparison and propose a separate amendment if needed. Founder review cannot override privacy, consent, applicable legal obligations or execution checks. |
| [[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23|Governance Requirements]] | Privacy, legal review, support access and incident obligations remain binding; source does not establish an implemented Ethics persona. | Assess persona-specific oversight, notices, trace retention and scope; propose a controlled amendment where needed, with legal/privacy input. |
| [[academy-tutor-architecture-v1.1-superseded-2026-11-23|Tutor Architecture]] and [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] | Define Tutor behaviour, governed memory, approved curriculum grounding and knowledge boundaries. | Compare Support/Tutor handoffs, provenance and model boundaries; propose any needed scoped amendment separately. Do not alter approved lessons or scripts. |
| [[academy-persona-function-interaction-matrix-v0.1|Draft interaction matrix]] | Collects initial Founder-directed examples and open technical controls; it is not locked architecture or a live grant. | Review the matrix and trace each role, function, data class and test to controlling sources. Its publication or this proposal does not approve it. |
| [[academy-architecture-reconciliation-register-v0.1|Reconciliation Register]] and inherited technical ADRs | Approved register is a starting point, not proof that all historical ADRs are reconciled. | Review legacy technical authorities individually; document conflicts and propose separate amendments where required. No blanket supersession or code reuse. |

## 4. Decisions not made by this proposal

- No numeric free AI-support allowance, reset, operational staffing, service-level target, price, premium plan or Tutor cap.
- No provider, model, production database, infrastructure, implementation, repository name or repository action.
- No change to written lessons, scripts, prepared-audio requirements, free Tutor exclusion, programme order, assessment rules, B2B separation or independent human certification decisions.
- No blanket monitoring of private conversations, unrestricted legal access, retention period, legal conclusion or permission to use learner data for model training.
- No assurance that tests have run, audio exists, prior systems have been checked, compliance has been independently reviewed or production is safe.

## 5. Decision requested

The Founder approved the proposed product-scope amendment; it is incorporated into [[academy-product-scope-and-first-release-boundary-v0.2-superseded-2026-11-23|Product Scope v0.2]]. Approval does **not** automatically amend other locked sources or authorise building, deployment or release. Detailed matrix, affected architectures, operational gates, privacy/legal review and tool contracts still require their own review and approval.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted the controlled first-release scope amendment proposal after Founder authorised preparation; no locked source changed. |
| v0.1 | 2026-11-23 | Founder approved proposal; incorporated in Product Scope v0.2 and archived without amending other locked authorities. |
