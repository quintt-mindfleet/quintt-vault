---
title: "Quintuple Academy — Operating Architecture"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-operating-architecture-v1.0-superseded-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related:
  - "[[academy-product-definition-and-vision-v0.2]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.3]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.1]]"
  - "[[academy-authorization-architecture-v1.1]]"
  - "[[academy-learning-experience-architecture-v1.1]]"
  - "[[academy-programme-and-content-architecture-v1.2]]"
  - "[[academy-assessment-and-certification-architecture-v1.1]]"
  - "[[academy-persona-foundation-architecture-v1.0]]"
  - "[[academy-foundational-architecture-inventory-and-gap-assessment-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-operating-architecture-v1.1.md"
tags: [academy, architecture, operating-model, iaags, foundation, locked]
---

# Quintuple Academy — Operating Architecture

> **Founder-approved and locked; not an implemented system or an amendment to other locked sources.** This is the Academy-wide foundational map requested in the approved [[academy-foundational-architecture-inventory-and-gap-assessment-v1.0|working inventory]]. It links existing authorities and identifies tensions rather than resolving them silently. It is not the A11 system/component architecture, database schema, API contract, infrastructure selection, deployment or release approval.

## 1. Purpose and boundary

Quintuple Academy is the education arm of Quintuple Technology: a governance-first, AI-native learning and qualification platform that helps people develop how they think and act—not just what they know. Academy is the first concrete vertical and a foundation for the envisioned wider governed MindFleet AI-native OS. Campus and other verticals are separate product directions; shared principles do not grant cross-vertical access or imply that other products or integrations are in scope.

The architecture connects approved programme ownership, learners and organisations, teaching, practice, assessment, AI personas and human governance. It expresses **responsibilities and relationships**, not a technical service map. Product vision and [[academy-product-scope-and-first-release-boundary-v0.3|scope v0.2]] remain controlling for their domains. Other approved architectures remain in force; any material conflict requires a scoped amendment and Founder approval, not an automatic hierarchy imposed by this architecture.

## 2. Academy's operating principles

1. **Learning with purpose:** capability development combines authoritative teaching, appropriate practice and evidence; content viewed is not proof of competence.
2. **Defined curriculum, personalised help:** Quintuple approves the required programme order; AI may adapt explanations and practice, not silently redesign the path.
3. **Humans retain reserved authority:** Quintuple owns the current AG/FDE curriculum, faculty and assessment. AI may assist within approved rules but an independently approved assigned human makes formal assessment decisions; AI does not independently certify.
4. **Different relationships, separate boundaries:** B2C and organisation-sponsored B2B accounts and emails are separate; funding does not confer access to private chats, raw answers or faculty notes by default.
5. **Governance is part of the experience:** identity, entitlement, purpose, privacy, scope, accountable decisions and review apply throughout—not only after teaching.
6. **Evidence follows purpose:** distinguish private conversation, optional learning memory, learning activity, formal assessment evidence and minimised audit events; access, notice and retention differ.
7. **Fresh authoring, protected heritage:** approved teaching and decisions remain authoritative; old MVP repositories and audits are historical evidence, not a presumed fresh-build blueprint. No blanket supersession or code reuse follows.

## 3. Architectural domains and responsibilities

| Domain | Responsibility / relationships | Principal authority or boundary |
|---|---|---|
| Product and programme governance | Define programme purpose, ownership, learning and qualification rules; maintain approved versions and impact-review meaningful changes. | [[academy-programme-and-content-architecture-v1.2|Programme and Content Architecture]] and programme sources; AG and FDE first, not the whole future portfolio. |
| Learners and organisations | Establish verified identities, separate B2C/B2B relationships, authorised organisation roles and scope. | [[academy-authorization-architecture-v1.1|Authorization Architecture]]; verification, delegation and recovery rules remain applicable. |
| Entitlements, seats and payment decisions | Determine access and programme validity; one learner seat may carry multiple programme entitlements; programme-weighted credits and separate programme clocks. | Product scope and authorization; preserve applicable payment confirmation, seat-credit rules and open commercial decisions. No payment integration design is selected here. |
| Teaching, learning and practice | Present the complete authoritative English written lesson, prepared English audio and relevant activities. Lumi provides governed paid text tutoring; the learner follows the approved sequence and may revisit where permitted. | [[academy-learning-experience-architecture-v1.1|Learning Experience]], [[academy-tutor-architecture-v1.1|Tutor]] and [[academy-lesson-and-tutor-delivery-decision-v1.1|Delivery Decision]]. Prepared audio is not live conversational voice. |
| Assessment and certification | Disclose formal assessment rules and evidence use; assigned approved humans review evidence, decide outcomes and issue credentials through authorised processes. | [[academy-assessment-and-certification-architecture-v1.1|Assessment and Certification Architecture]]. Protect answer keys; provide appropriate feedback, challenge, accommodations and handling of interruptions. |
| Faculty and qualification | Quintuple selects and qualifies faculty/assessors, assigns work and manages conflicts. FQP study, qualification and assignment are distinct. | Applicable AG/FDE FQP programme sources and scope; verified completion of all AG requirements including formal assessment precedes AG FQP study, though certificate issuance may follow. |
| Support and incidents | Orbi supports routine questions; users retain an appropriate human-support request route. Human staff handle authorised complex issues and incidents. | Scope v0.2 and [[academy-governance-ethics-privacy-security-requirements-v0.1|Governance Requirements]]; applicable support-access checks and learner approval remain in force. |
| Personas and governance | Lumi, Orbi, Pris and Nex are distinct AI identities. Pris advises; independent controls enforce. Nex prepares denied persona requests for Founder review. | [[academy-persona-foundation-architecture-v1.0|Persona Foundation Architecture]] and current locked sources; every denied persona request remains blocked and is routed to Masterpod for Founder decision. |
| Evidence, privacy and oversight | Maintain purpose-appropriate evidence, permitted disclosure, traceability, human review and governed corrections. | Authorization and governance sources; per-interaction trace does not mean unrestricted full-conversation audit. Legal, privacy and retention review remains open. |

## 4. Relationships across the learner journey

**Approved content → authorised access → learning and support → practice → disclosed formal evidence → independent human decision → authorised certificate or other outcome.**

- Email-verified users can access the approved free experience: the first two AG and FDE lessons in written and prepared-audio form, without teaching Tutor. Free users may request human support and use Orbi subject to an as-yet-undecided daily AI-support limit. Orbi must not work around Tutor entitlement.
- Paid programme access and Lumi use follow relevant entitlement and programme rules. One seat may carry multiple programme entitlements; each programme's activation and access period are separate. Sponsorship and programme purchase do not independently establish completion, FQP qualification or faculty assignment.
- Formal assessments need advance disclosure of permitted support, evidence and human review. A valid pre-expiry submission may be reviewed afterward without automatically extending general course access. A B2B learner may retain an earned certificate independently after sponsorship ends, without transfer of organisation learning records.
- FDE learners work locally using VS Code/OpenCode and submit ZIP and evidence; the qualification path requires evidence of at least one actual run/test. AI-assisted review and scores are advisory, with an independent approved human decision. No Academy-hosted coding agent or mandatory live demo is assumed.
- Experience continuity, support, evidence access and notifications remain subject to approved boundaries, operational capacity and further specification. No current service or delivery promise is implied.

## 5. Governance and control relationships

The Founder is accountable for current-scope persona review and decisions reserved to the Founder. Other human roles operate within explicit delegation and assignments; Quintuple rather than organisations appoints current programme faculty and assessors. Persona recommendations do not replace human responsibility or independently grant authority. Every denied persona request is routed to Nex/Masterpod for Founder decision and stays denied while pending; Founder approval is request-specific and cannot bypass privacy, consent, organisation scope or separate execution checks. Human support exceptions remain governed by their existing locked rules, not automatically converted into persona permissions.

The Founder-directed pause can cover a capability, persona or all Academy personas. Separately authorised named people may pause; restart requires Founder approval. Trace events are minimised, access-limited and protected from silent alteration; exact evidence, retention, urgent routes and implementation remain open. If required permission checks or tracing are unavailable, affected interactions must not proceed unless a separately approved safe process applies; no alternative is approved here.

## 6. Knowledge, production and future expansion

[[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] makes approved Academy programme content the Tutor's primary teaching foundation; general model knowledge may assist explanation and examples without claiming it is approved Academy policy. Protected assessment, internal IP, private chats and other organisations' data are not automatically available. The vault is the authoring and instruction source, not a presumed hosted Markdown runtime. Approved lessons and scripts become governed production content; prepared audio and files are handled separately with version lineage and controlled correction.

Design common identity, governed collaboration and trace concepts so they may later support MindFleet, but Academy and any future vertical apply their own authorised purposes and boundaries. Shared infrastructure or persona identity does not grant access across verticals. Production model, database, processing services and system decomposition remain unselected; AWS-first, India learner-data storage/processing target, S3 intended for audio/files and fresh local PostgreSQL direction remain as previously recorded. The fictional-project-only US/EU exception does not automatically extend to learner records or review conversations.

The Founder has requested an AWS-first, PostgreSQL-centred enforceable-policy direction and assessment of existing services for safe reuse. The [[academy-aws-infrastructure-and-credit-evidence-v0.1|draft AWS infrastructure and credit reference]] records the supplied usage evidence and open choices; it does not select production services, prove isolation or authorise changes.

## 7. Dependencies, unresolved questions and next layer

- The [[academy-persona-authorization-governance-source-review-v0.1|draft source review]] identifies targeted authorization and governance questions, including human support exceptions versus Founder review of denied persona requests, trace privacy and kill-switch authority. No other locked source is amended here.
- The Founder selected verified full AG completion before FDE study beyond the first two free preview lessons, with no certificate issuance required once completion is verified and no external-credential or prior-learning substitute approved for now. Scope and Programme and Content Architecture incorporate the controlled change; verification process, evidence and transition need specification. This is separate from the approved AG FQP study gate and FDE FQP experienced-entry route.
- Review learning, Tutor, content, assessment and lesson sources against the new persona scope; preserve applicable approved programme and script content. The [[academy-foundational-architecture-inventory-and-gap-assessment-v1.0|inventory]] and [[academy-architecture-reconciliation-register-v0.1|starting register]] are not proof every issue is closed.
- The free AI Support allowance, human review capacity, notification, privacy/legal retention, provider terms, audio production, service and cost requirements remain to be decided. The intention of unlimited Tutor access for entitled learners is subject to later service, safety, cost and commercial terms; no new cap or charge is chosen here.
- Individually reconcile historical inference, vector and retrieval ADRs and inherited canon before relevant technical decisions. Do not infer that any product or pipeline has been selected or that historic deployment claims are live.
- After required foundations and reconciliation receive Founder acceptance, A11 system/component architecture may decompose these responsibilities; specifications, data/contracts and build guidance follow the PMO sequence. No implementation, repository rename, infrastructure, migration, deployment or release is authorised by drafting or approval alone.

## 8. Founder approval and remaining gate

The Founder approved this Academy-wide operating foundation and the [[academy-persona-foundation-architecture-v1.0|Persona Foundation Architecture]]. Approval does not approve the interaction matrix, any other locked-source amendment or the final A11 readiness gate; outstanding reconciliation remains.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Academy-wide foundational operating architecture from approved sources and Founder directions for batch review. |
| v0.1 | 2026-11-23 | Linked Founder AWS-first direction and temporary infrastructure evidence; production choices remain open. |
| v1.0 | 2026-11-23 | Founder approved and locked the reviewed foundation; the v0.1 draft is preserved, with reconciliation and A11 gate still open. |
| v1.1 | 2026-11-23 | Incorporated Founder-approved AG completion before FDE study beyond the free preview; prior version preserved, verification implementation remains open. |
