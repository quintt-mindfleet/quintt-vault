---
title: "Academy — System and Component Architecture"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-system-and-component-architecture-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-foundation-closure-and-a11-entry-proposal]]"
  - "[[academy-operating-architecture]]"
  - "[[academy-persona-foundation-architecture]]"
  - "[[academy-authorization-architecture]]"
  - "[[academy-product-scope-and-first-release-boundary]]"
  - "[[academy-corpus-and-persona-knowledge-boundary]]"
  - "[[academy-governance-ethics-privacy-security-requirements]]"
  - "[[academy-aws-infrastructure-and-credit-evidence]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/academy-system-and-component-architecture.md"
tags: [academy, architecture, system, components, a11, locked]
---

# Academy — System and Component Architecture

> **Founder-approved initial A11 logical architecture (D-425); legacy applicability corrected by D-435.** The Founder approved the logical map and responsibility model. Old Academy legacy sources are historical by default for the fresh build; independently approved current Academy and applicable non-legacy canonical requirements remain. This approval does not select products, approve a schema or API, grant permissions, authorise a build or deployment, or establish working security. One logical component is not necessarily one service or database.

## 1. The mental model

Academy is the first bounded proof of MindFleet's governed AI workforce. Humans and separately identified AI personas request work; independent controls determine what each may do for the actual learner, organisation and task. Approved content and records supply the relevant context. AI can perform meaningful teaching and other authorised work; reserved formal decisions remain with independently authorised humans. A linked, minimised trail explains the permission decision and outcome. The vault is an authoring source, not automatically the hosted runtime.

**Conceptual flow:** user or authorised process → identity and context → request and policy decision → approved Academy capability → permitted data, tools or AI model → result and trace → human oversight where required. Each handoff and protected access/action is checked independently. A component diagram describes responsibility, not proof of enforcement.

## 2. Logical component map

| Logical responsibility | What it does | Boundary and unresolved design |
|---|---|---|
| **Experience** | Presents learner, organisation, faculty, support and Founder experiences, written lessons, prepared audio and statuses. | Client claims are not authority; disclose AI and handoffs. Device/accessibility, screens and contracts follow later. |
| **Identity and context** | Establishes human, persona/agent and service identities and the applicable account, organisation, user and task context. | B2C and each B2B organisation use separate accounts/emails; personas are actors, not automatically tenants. Cognito pool arrangement and service identity design are open. Do not pass unrestricted credentials to models. |
| **Authorization and policy** | Evaluates identity, purpose, role, relationship, scope, entitlement and other required conditions before protected reads or actions. | Default deny; independent enforcement at each data, tool and service boundary. Founder-approved charters translate into enforceable rules with human-controlled change. Applicable approved data policies must be enforced in PostgreSQL where PostgreSQL holds the protected data, alongside independent controls at other data and action boundaries; prompts alone are never enforcement. |
| **Persona workforce and coordination** | Supports Lumi, Orbi, Pris and Nex and controlled, independently authorised delegation. | Model, persona, delegated agent and technical service identity are distinct. Handoffs convey minimum authorised context, never inherited permissions. Wider MindFleet actors and exact hierarchy are future work. |
| **Learner, organisation and programme** | Manages accounts, verified organisations, invitations, assignments, entitlements, seat/credit state and learning progress under approved rules. | No implicit record merging or transfer; sponsor reporting is scoped. Purchase, entitlement, access and qualification are separate. Exact data structures, payment interfaces and recovery rules are later work. |
| **Content and delivery** | Makes approved, versioned structured lessons/scripts and prepared audio available to authorised users; maintains lineage from approved sources. | Vault is not presumed live. First two AG/FDE lessons are free in text/audio without teaching Tutor; paid FDE study beyond preview requires verified full AG completion. No unrestricted ingestion or automatic model training. |
| **Learning and AI assistance** | Coordinates authorised Tutor interactions, approved content retrieval, practice and suitable AI model use. | Models receive minimal permitted context; untrusted material cannot change policy. No production model, retrieval stack, gateway or provider selected. |
| **Assessment and qualification** | Routes disclosed evidence to explicitly assigned Quintuple-approved humans for independent formal decisions and approved certificate processes. | Protect keys, assessor material, evidence and private conversations; AI assistance is advisory and cannot independently certify. AG FQP and experienced-entry FDE FQP remain distinct. |
| **Support, denial review and incident response** | Enables direct human support, routine Orbi assistance, Nex preparation of denied persona requests and authorised incident handling. | Every denied persona request remains blocked and goes to Founder via Nex; retries may group without losing events. Human support exceptions remain distinct. Capacity and denial-versus-outage definitions are open. |
| **Trace, oversight and pause** | Links minimised events, scoped review, human-approved change and pause/recovery responsibilities. | Record actor, relevant purpose, permission and outcome; no automatic full-conversation audit. A Founder-directed pause may cover a capability, persona or all personas; separately authorised operators may pause, Founder approves restart. No operational switch is claimed. |
| **Storage, integration and operations** | Provides governed storage and approved access to files, data, model and external service interfaces, recovery and monitoring. | AWS-first and PostgreSQL-centred direction does not prohibit other justified services. S3 intended for audio/files; fresh local PostgreSQL direction. RDS versus Aurora and other production choices are open. Audit, security, residency and backup must be designed and tested. |

## 3. Trust boundaries and representative flows

1. **FDE preview versus study:** authorised free users can view the first two written/prepared-audio FDE lessons without teaching Tutor. Beyond preview, the platform checks bundle entitlement and verified full AG completion, including applicable formal requirements. A pending certificate does not block verified completion. No external-credential or prior-learning substitute is approved for now. Verification evidence and transition rules remain open.
2. **Lumi teaching:** authenticate the user and establish applicable account and programme; check entitlement, persona purpose and content permission; return only approved needed context; disclose AI; trace the request and outcome. Model output does not independently grant access or alter approved lessons.
3. **Persona handoff:** Orbi, Lumi, Pris or Nex may request another authorised actor's help; the recipient is separately identified and checked for its own purpose, data and action scope. Link minimised events. A denied persona request remains denied and routes to Nex/Founder; approval is request-specific and never waives privacy, consent, organisation boundaries or a fresh execution check.
4. **Formal assessment:** disclose the relevant rules and evidence collection; protect evidence and keys; assign a qualified authorised human who decides independently. AI-assisted input does not independently grant a pass or issue a certificate.
5. **Unavailable check or trace:** block the affected protected access or interaction when a required permission or trace fails; do not invent a bypass. Provide safe status and an available human route. Recheck on recovery; Founder approves restart after a kill-switch pause. Preserve independently available authorised content where technically possible.

These flows are architecture examples, not complete specifications or evidence of running controls. A user's withdrawal stops work based on that request while the established denied-request review and lawful trace remain; urgent support does not grant denied access.

## 4. Existing AWS direction and choices not yet made

The Founder wants to assess existing AWS resources for reuse and use eligible credits where appropriate. The supplied credit report is not a live inventory; see [[academy-aws-infrastructure-and-credit-evidence|AWS evidence]]. Candidate options include Cognito for human identity, suitable service identity mechanisms for agents, managed PostgreSQL, S3 and Bedrock accessed through an approved service. A single PostgreSQL foundation is a possible starting design, **not a one-database mandate**. Examine other services or data stores when justified by requirements, risk and cost. No Cognito pool design, RDS/Aurora product, model, API, location configuration or other production choice is approved here.

India learner-data storage and AI processing remain the governing target; the US/EU exception applies only to fictional educational project processing, not automatically to learner records or review conversations. Verify actual model availability, data flow, terms, residency, credit eligibility and cost before use. No AWS resource has been inspected or changed by this architecture.

## 5. Fresh-baseline authority and next-layer gates

Under [[academy-fresh-build-legacy-applicability-decision|D-435]], old Academy legacy ADRs and the historical data/RLS model are historical references, not fresh-build requirements by default. Their former status does not automatically select a model, gateway, vector store, retrieval threshold, identity mechanism or privileged lane. A legacy idea may become a current requirement only through explicit appropriate fresh approval.

Use the current approved Academy foundations and specifications: independently enforce PostgreSQL policies on applicable protected data and independently protect other data and action boundaries; apply current identity, permission, assessment, corpus and privacy requirements. Applicable non-legacy canonical obligations continue to govern. No source link, charter or model output grants permission. Genuinely open technical choices and affected current obligations must be assessed and approved separately.
The following review sections develop relationships, authority and failure handling without prematurely choosing services. Specifications, data models, interface contracts, persona charters, privacy/retention review, cost/region assessment, evidence and implementation follow separately. The foundation gate and the later initial A11 approval do not approve future technical decisions.

## 6. System responsibility and boundary register

This table is the A11 integration view. The [[academy-system-specification-batch-index|approved initial system batch]] has the individual boundaries and first-pass requirements. The **primary responsibility** is logical ownership of the rule or record, not a team appointment, runtime service, privilege or database ownership. A consuming system must still independently enforce access to the data or action it controls.

| System | Primary responsibility | Essential relationships and boundary |
|---|---|---|
| SYS-01 — Identity and access | CMP-01 human sign-in; CMP-02 attributable persona/agent/service identity and task context; CMP-03 independent authorization. | Receives current account/relationship context from SYS-03 and entitlement from SYS-04; checks access at data, service and tool boundaries, not just sign-in. Distinguish user, organisation, persona, agent, model and service identity. |
| SYS-02 — Persona workforce | CMP-11 individual persona and reviewer lifecycle; CMP-12 task coordination and handoff. | SYS-01 checks each actor and handoff; SYS-06 supplies teaching, SYS-08 support and governance, SYS-09 trace and pause. Four initial individual charters and seven logical tool contracts are approved; human-controlled changes, actual permissions and implementation remain separate. |
| SYS-03 — Learner and organisation | CMP-04 distinct accounts, organisation verification and relationships; CMP-05 invitations, cohorts and assignments. | SYS-01 uses current context; SYS-04 controls seat and entitlement state. Organisation cannot create or appoint Quintuple faculty/assessors in SYS-07. A personal account is not a view into sponsored records. |
| SYS-04 — Programme and entitlements | CMP-06 programme enrolment and validity; CMP-07 seats and programme-specific credits; CMP-08 verified AG completion for later FDE study. | Takes verified payment outcome from SYS-10, invitation and context from SYS-03, completion evidence from SYS-07. Supplies access facts, not a blanket authorisation; SYS-05/06 independently check actual access. |
| SYS-05 — Content and delivery | CMP-09 approved content and lineage; CMP-10 written/audio delivery and progress; CMP-26 learner, organisation, faculty and Founder experiences. | Uses SYS-01/04 for access, SYS-11 for approved storage, SYS-06 for authorised Tutor and SYS-07 for assessment. The vault authors material; controlled publishing provides runtime content. This responsibility does not predetermine a UI technology. |
| SYS-06 — AI teaching and knowledge | CMP-13 authorised Tutor interaction and optional learner context; CMP-14 scoped content retrieval. | SYS-02 establishes persona context; SYS-01 authorises; SYS-05 supplies approved content; SYS-11 supplies approved model interfaces; SYS-09 records interaction. AI output is not authority to alter content or decide formal results. |
| SYS-07 — Assessment, faculty and certification | CMP-15 formal evidence and assessor assignment; CMP-16 faculty/FQP qualification; CMP-17 certificates and learner challenge. | Consumes relevant programme and learner context; returns verified completion to SYS-04. Quintuple assigns qualified humans; AI advice is not a formal decision. Protect evidence, keys and faculty notes from unauthorised viewers. |
| SYS-08 — Support and governance review | CMP-18 Orbi and human support; CMP-19 Pris advice and Nex/Founder denied-request review. | SYS-02/01 supply task and independent checks; SYS-09 supplies scoped evidence. A support request, Pris advice or review of a denial does not create permission. Human support remains independently accessible. |
| SYS-09 — Trace, safety and oversight | CMP-20 minimised linked events and scoped review; CMP-21 pause/restart and incident response. | All persona interactions require appropriate evidence; each system remains accountable for its own controls. Trace failure stops the affected interaction absent an approved safe alternative. Pause scope, safe stop and human-approved restart apply across systems. |
| SYS-10 — Payments and communications | CMP-22 trusted payment confirmation/dispute handling; CMP-23 authorised notices. | Payment status is supplied to SYS-04, not taken from a browser claim. SYS-03/01 govern recipients and context; communication status is not proof of entitlement or formal completion. |
| SYS-11 — Infrastructure and operations | CMP-24 protected data, files and approved model interfaces; CMP-25 monitoring, security, backup and recovery. | Supplies independently enforced boundaries for all systems; not an independent authority to disclose or process data. Existing resources, exact services and operational controls require evidence and separate approval. |

## 7. Cross-system authority and data boundaries

| Boundary / record | Authoritative responsibility | Who may request / consume | Enforcement and architectural consequence |
|---|---|---|---|
| Human and AI identity / current context | SYS-01; SYS-03 supplies account and organisation facts | A system processing an authenticated request, within its approved purpose | Verify identities and current context; client claims or persona text cannot grant access. Persona identity remains attributable even where infrastructure or models are shared. |
| Organisation membership, invitation and delegation | SYS-03 | SYS-01/04 and other explicitly authorised processes | B2C and each B2B account remain separate. Scope must be current and checked; a sponsor does not receive learner chats, raw answers or faculty notes by default. |
| Seat, programme and learning eligibility | SYS-04 | SYS-01 and access-enforcing SYS-05/06 | Check the relevant entitlement, validity and study gate at use; payment, invitation, assignment and completion are different facts. Stop entitlement-dependent access if entitlement changes, not unrelated authorised work. |
| Approved lesson, script and audio versions | SYS-05 | SYS-05 delivery and SYS-06 retrieval only for authorised content | Version and preserve lineage; English written lessons are authoritative. Metadata visibility does not imply lesson or assessment access. No silent rewrite by AI. |
| Assessment material, evidence, human decisions and certificates | SYS-07 | Assigned qualified human and only separately authorised operations | Separate practice/advice from formal decision; protect answer keys and evidence. Communicate verified completion to SYS-04 without unnecessarily copying private evidence. |
| Persona configuration, model and tools | SYS-02; specific interfaces in SYS-06/08/11 | Distinct approved persona/agent for a scoped task | Charter is not a credential; tool and data access require independent enforcement. Handoffs have no inherited authority. Models and fallbacks require independent privacy/location approval. |
| Trace and incident evidence | SYS-09 | Scoped authorised reviewers and human oversight | Correlate participants, purpose, permission and outcome, minimising data. Content requires separate justification. No persona may edit/delete its own events; lawful correction/disposal must be traceable. Retention is not yet decided. |
| Payment and notice state | SYS-10 | SYS-04 for verified payment facts; authorised recipient for messages | Provider verification and idempotency design are required; a notification or model assertion is not proof of payment. No new refund or price policy is implied. |

PostgreSQL is a required independent enforcement point for applicable protected data stored there: approved policy must translate into real database-enforced controls, with separately checked service, file, tool and action boundaries as appropriate. Exact policy implementation, administrative bypass controls, other stores, service topology and test evidence belong to the detailed data/security specifications. If a required check cannot be completed, affected protected access stays blocked; no outage bypass is assumed.

## 8. End-to-end journeys and failure ownership

The following describe intended boundaries and outcomes, **not** implemented workflows, selected APIs, or exhaustive test cases. Current foundations and individual approved initial system designs govern details.

1. **Entry and free learning:** SYS-01 establishes email verification and identity; SYS-03 establishes account/organisation context; SYS-04 supplies the applicable free-access rule; SYS-05 serves permitted written content and prepared audio. The first two free AG and FDE lessons do not include teaching Tutor. Inaccessible audio must not unnecessarily prevent permitted reading; prepared audio remains required for release. Email verification is required to view Academy/product and programme information or begin those free lessons (D-007); specify the exact sign-up and onboarding order without weakening that boundary.
2. **Sponsored invitation and departure:** an authorised and verified organisation actor uses SYS-03 to invite within delegated scope; SYS-04 reserves the applicable seat and programme entitlements, releasing the reservation on cancellation/expiry. Acceptance, activation, validity and formal removal are distinct events. Apply the approved programme-specific credit thresholds at formal removal, not temporary suspension. On departure preserve independently retainable earned certificates, without merging accounts or transferring organisation learning records. Payment and delivery do not automatically appoint faculty.
3. **Purchase and activation:** SYS-10 verifies provider payment status; SYS-04 determines the relevant programme and entitlement state; SYS-03 establishes the account context. A payment success with delayed activation is not a reason to ask for payment again: communicate known status and route to human investigation. Repeat messages and callbacks must not duplicate a financial or access effect; exact reconciliation contract is later work.
4. **FDE eligibility:** free first two written/prepared-audio FDE lessons are accessible under applicable free rules without teaching Tutor. For later study SYS-04 checks verified full Quintuple AG completion, including formal requirements, as well as the relevant entitlement. A certificate may be pending; bundle purchase is not completion and no external substitute is approved. SYS-07 supplies verified evidence; how to resolve missing or conflicting legacy evidence remains open.
5. **Lumi session:** SYS-01/04 check identity, context, entitlement and purpose; SYS-02 establishes Lumi's scoped authority; SYS-06 retrieves only authorised content/context via SYS-05, uses an independently approved model interface in SYS-11 and discloses AI. SYS-09 records minimised trace. Learner memory is limited to relevant authorised preferences, inspectable/correctable/removable, and optional personalisation may be stopped; progress and assessment records are separate. The Tutor may use permitted general knowledge for explanation and must flag possible content errors for human review rather than rewrite approved material.
6. **Practice, formal assessment and certificate:** SYS-05/06 may support practice and AI advice. SYS-07 protects formal evidence and assigns an independently authorised human, who determines the outcome under published standards. Challenge, accommodation and conflicts are handled with preserved evidence; interruption is not automatic failure and timely pre-expiry submissions may be assessed later. AG FQP qualification and the distinct experienced-entry FDE FQP practical pre-check are not interchangeable; FDE certification requires at least one actual run/test and no mandatory live demo. Certificate issuance may follow verified completion.
7. **Help, denial and handoff:** Orbi handles authorised routine requests; direct human support is available without exhausting AI. A persona request actually denied stays denied and goes via Nex to Founder; related retries can be grouped while retaining each event and unrelated requests remain distinct. Handoff requires independent permission and minimal context. A request-specific Founder approval is not execution authority by itself: recheck current privacy, consent, organisation, context and action permissions before separately authorised execution. Distinguish missing context and check outage from actual denial without losing any denied request; queue and outage process need detailed design.
8. **Pause and recovery:** Founder may pause a capability, persona or all personas; only separately authorised operators may also pause, none appointed by this document. Safely stop work that can be stopped, flag completed or unstoppable actions and inform affected users. On required permission or trace failure block the affected work, not independently available authorised functions. Recovery rechecks controls and requires Founder approval to restart after a kill-switch pause. Orbi outage retains a human route; Lumi outage should leave authorised reading available where possible.

## 9. Source-based coverage and unresolved technical dependencies

The table groups **where to check** decisions; it is not a completed mapping of every D-series decision to requirements. Source clause links point to current authority; 11 system documents contain the initial details. The [[academy-authoring-completeness-and-readiness-register-v0.1|Completeness Register]] tracks the missing line-by-line trace and implementation-level authoring.

| Group to verify | Primary authority and sections | A11 systems affected | Remaining check |
|---|---|---|---|
| Scope, accounts, invitation, commercial boundaries | [[academy-product-scope-and-first-release-boundary|Product Scope]] §§3–5, 9; [[academy-authorization-architecture|Authorization]] §§2–5, 8–9 | SYS-01, 03, 04, 10 | Trace all active decision rows and exact account, clock, invitation, credit and organisation exceptions into testable specs. |
| Learning and Tutor | [[academy-learning-experience-architecture|Learning Experience]] §§4–12; [[academy-tutor-architecture|Tutor]] §§3–12 | SYS-05, 06, 07, 09 | Trace seven behaviour families, 16 styles, uncertainty, memory, relevant programme distinctions and learner controls. |
| Content, scripts and corpus | [[academy-programme-and-content-architecture|Programme and Content]] §§3–9; [[academy-corpus-and-persona-knowledge-boundary|Corpus Boundary]] §§1–4 | SYS-05, 06, 11 | Check lesson/script and prepared-audio lineage, content admission, proprietary material limits, localisation and change approval against approved programme sources. |
| Formal evidence, faculty, FQP, certification | [[academy-assessment-and-certification-architecture|Assessment and Certification]] §§3–11; [[academy-operating-architecture|Operating Architecture]] §§3–5 | SYS-04, 07, 08 | Check AG/FDE and both FQP sources individually; define review, challenge, qualification and evidence lifecycle. |
| Persona identity, handoff, tools and oversight | [[academy-persona-foundation-architecture|Persona Foundation]] §§2–8; Authorization §6; [[academy-governance-ethics-privacy-security-requirements|Governance Requirements]] | SYS-01, 02, 06, 08, 09, 11 | Trace denial routing, tool checks, pause/restart and individual persona limitations to charters, enforcement and candidate tests. |
| Infrastructure, current technical decisions and evidence | [[academy-fresh-build-legacy-applicability-decision|D-435 applicability]]; Infrastructure specification (next controlled version); [[academy-aws-infrastructure-and-credit-evidence|AWS evidence]] | SYS-01, 06, 09, 11 | Trace current approved requirements and assess open choices against applicable privacy, location, security and cost obligations. Legacy-only reconciliation is not a prerequisite; credit report is not an inventory. |

**Current detailed-source status:** The initial 75 approved gap IDs have been integrated into detailed specifications or crosswalked to existing coverage; see [[academy-gap-integration-progress-count|scoped progress count]]. Current reference points include [[academy-identity-account-access-detailed-specification|Identity v1.7]], [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.3]], [[academy-content-learning-delivery-detailed-specification|Content v1.2]], AI Teaching (next controlled version), [[academy-assessment-faculty-certificate-detailed-specification|Assessment v1.8]], [[academy-support-governance-trace-safety-detailed-specification|Support v1.8]], [[academy-payments-communications-detailed-specification|Payments v1.1]] and [[academy-persona-workforce-coordination-detailed-specification|Persona Coordination v1.0]] (D-427). Those approvals and the initial A11 approval do not prove full source coverage, working enforcement, executed tests or build readiness. The [[academy-fqp-qualification-source-clause-review|AG/FDE FQP source review]] remains a draft review; its review is not a source amendment.

**ADR treatment:** D-435 makes old Academy legacy files historical by default for the fresh build. Do not carry forward legacy P003 numerical gates or other legacy mandates merely because they appear in an old ADR. Independently approved current obligations remain; assess each genuinely open choice and any applicable non-legacy canonical requirement without selecting a stack merely to complete the diagram.

## 10. Approval scope and genuinely open choices

**Approved initial A11 scope:** these logical boundaries and integration responsibilities are accepted, subject to current foundations taking precedence and controlled corrections for discovered conflicts. Keep deployment topology and product selection open. An initially simpler shared implementation may be cost-efficient, but only if each trust boundary can be independently enforced, tested and operated; separating services by diagram alone does not guarantee isolation.

The following need evidence or later detailed decisions, not reopening approved rules:

- **Completion evidence and existing accounts:** which existing records can prove full AG completion and safely establish account continuity? Recommend authorised human verification and no automatic account merge; legacy data inspection/migration require separate permission.
- **Denial queue and support:** define missing-context/check-outage handling, grouped retries and queue recovery while preserving every actual denial for Founder review. Choose free Orbi limit/reset only with support-capacity evidence; retain direct human support.
- **Technology and data governance:** use current approved Academy requirements and assess existing AWS resources read-only when separately authorised; assess model location and terms, data retention, operational recovery and costs. Qualified privacy/security review is needed before implementation decisions and release.
- **Human operations:** verify qualified assessors, support coverage and review capacity; no response time, staffing appointment or service availability is promised by this draft.

Founder approval of the initial logical architecture does not approve unwritten component detail, resolve the items above, establish compliance, or authorise implementation, database access, migration, production deployment or release. Downstream deliverables and gate evidence remain in the Completeness Register.


## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial A11 logical system, component and trust-boundary map after Founder-approved foundation closure; technical ADR decisions remain separately controlled. |
| v0.1 | 2026-11-23 | Expanded A11 for Founder review with system/component responsibility, cross-boundary flows, failure handling, grouped source coverage and open choices. |
| v0.1 | 2026-11-23 | Clarified the D-007 verified-email boundary for Academy information and free lessons during detailed identity trace. |
| v0.1 | 2026-11-23 | Updated draft A11 review context to distinguish four approved initial charters and seven logical contracts from ungranted permissions; linked current detailed specifications and scoped progress without claiming completeness or approval. |
| v1.0 | 2026-11-23 | Founder approved the initial logical architecture with the integrated review conditions (D-425); draft preserved byte-for-byte. Source coverage, ADR reconciliation, detailed design, tests and separate authority remain open. |
| v1.1 | 2026-11-23 | Applied approved D-435 fresh-baseline reference corrections under [[academy-fresh-baseline-legacy-reference-controlled-correction-proposal|controlled proposal]] (D-437); other approved requirements and unexecuted checks retained. |
