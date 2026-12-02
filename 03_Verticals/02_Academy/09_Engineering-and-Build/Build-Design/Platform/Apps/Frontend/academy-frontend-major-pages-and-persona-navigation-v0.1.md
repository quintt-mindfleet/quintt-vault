---
title: "Academy Frontend — Major Pages and Persona Navigation"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# Academy frontend — major pages and persona navigation

**Purpose:** Founder discussion inventory of major user-facing destinations, informed by Academy Build-Design and approved interaction requirements. This is a **draft navigation map**, not a decision that every row is a separate URL or screen, a comprehensive requirements trace, a technical design, an approved release scope or permission to build. Related destinations can become tabs, panels, conversational transitions or separate pages when their screens are discussed. Existing locked authorities and later decisions prevail.

## 1. Founder’s direction and working model

The Founder approved the [[academy-login-layout-study.png|desktop login visual]] and wants the Academy home to be a **persona page**, not a conventional SaaS dashboard: users encounter personas as the primary way to interact and reach their respective destinations. B2C learner designs should be reused where suitable for sponsored B2B learners; B2B additionally needs organisation-handling areas. Include platform-user areas for the Founder, Platform Super Admin and Platform Operations Admin. Agree the major pages first, then design screen by screen; discuss onboarding design last.

**Onboarding clarification:** the Founder states that onboarding is the next experience after login for each user type, but wants to design it after the other pages so the full experience is understood. The applicable identity and email-verification restrictions still apply. Exactly how verification, returning sign-ins, completed or interrupted onboarding and re-entry work requires design; this statement does not invent those mechanics.

The Founder’s initial examples are Lumi for learning, Orbi for support, Pris for governance/privacy and potentially pricing and user/account areas, and Nex as master controller. The Founder clarified the intended model: **all personas should be accessible to all user types**, but each user's interaction, information and available actions vary with the user’s role, policies, account, scope and other dependencies. For example, the same Nex should serve the Founder, an organisation owner/admin and a B2B or B2C learner differently. This is the Founder’s stated direction for discussion, not a promise of unrestricted persona access or new action privileges. A persona may guide users to a destination without independently owning or executing its actions. Maintain an accessible, direct way to reach authorised tasks without depending on 3D, animation or a conversation; identify AI as AI.

**How the existing authorization model applies:** [[academy-authorization-architecture-v1.6|Authorization v1.6]] checks identity, role, scope, relationship, attributes, policy, entitlement and conditions, and separately checks the **persona actor**, purpose and each read, advice, request, handoff or action. A user's role is important but does not automatically grant the persona the user’s complete authority or private data. Restrictions, privacy and separate reserved human decisions still apply. The Founder may have broader platform authority, but no role alone creates blanket access to private learner content. QUINT is distinct from Nex and independent controls enforce permissions; routine permitted responses do not require manual human approval of every response.

**Charter reconciliation:** the current [[academy-lumi-persona-charter-v1.0|Lumi]] charter limits teaching to entitled learners (no teaching Tutor in free preview), and [[academy-orbi-persona-charter-v1.0|Orbi]] has bounded support authority. The current [[academy-pris-persona-charter-v1.0|Pris]] charter limits its audience to authorised governance requesters, and the [[academy-nex-persona-charter-v1.0|Nex]] charter limits its audience to the Founder, other personas and authorised support in defined tasks. The Founder’s universal-access direction is broader than those stated audiences and needs a **controlled reconciliation** of the charters and related requirements before implementation. It does not silently amend the existing locked documents or remove their safeguards. The permitted non-teaching interaction, page navigation and specific data/action scope for each persona and context remain to be designed.

### Illustration: the same Nex, different contexts

These examples explain the direction, not newly granted permissions or a complete matrix. Each persona request and actual action still requires checks at the relevant boundary.

| Active user | Illustrative permitted context, subject to checks | Does not imply |
|---|---|---|
| Founder | Ask for authorised platform or oversight information; receive appropriately minimised denial-review context; make reserved decisions where required. | Unrestricted private learner conversations, bypass of consent or automatic execution of a denied action. |
| Platform Super Admin | Ask about authorised platform operations and request actions within approved administrative delegation. | Founder-only decision rights or blanket access to private content. |
| Platform Operations Admin | Ask about duty-scoped operational cases and request permitted support work. | Super Admin, Founder or general audit privileges. |
| Organisation owner/admin | Ask about authorised operations, seats or reporting for their own organisation and role. | Personal accounts, another organisation's data or a learner's private tutor conversations by default. |
| B2B or B2C learner | Ask for information or guidance relevant to their active account, learning and permitted actions. | Organisation management, another learner's information or a bypass of programme or Tutor entitlement. |

## 2. Entry and shared learner destinations

These are candidate major **destination groups** for direct B2C and, where entitled, sponsored B2B learners. A group's states do not automatically need distinct pages.

| ID | Major page / destination | Purpose and relevant states | Source / scope |
|---|---|---|---|
| S01 | **Login / registration / account recovery** | The approved login visual is the starting reference; new-user registration and safe recovery can be related journeys. Distinguish personal vs organisation context without disclosing account existence. | [[academy-experience-identity-onboarding-v1.0|Identity interaction requirements]]; actual authentication and recovery mechanisms are open. |
| S02 | **Email verification and invitation entry** | Pending, verified, expired or interrupted verification; sponsored invitation entry and safe recovery when relevant. | Identity requirements and [[academy-application-operations-invitation-v0.1|invitation operations]]; emails and accounts remain separate. |
| S03 | **Persona home / navigation** | Post-authentication, context-appropriate entry to available personas and permitted destinations; show truthful next steps for no programme, preview, paid, expiry or unavailable state. Direct accessible navigation is also needed. | [[academy-experience-learner-home-v1.1|Learner-home requirements]] and [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|D-556]]; layout and persona access remain to be designed. |
| S04 | **Programme discovery and programme details** | Explore permitted Academy and AG/FDE information, prerequisites, free lessons and eligible paths. | [[academy-experience-catalogue-purchase-v1.0|Catalogue and purchase]]; email verification precedes Academy/programme information and free lessons. |
| S05 | **My programmes / learning path** | Authorised programme, next eligible lesson, progress, current access and expiry; distinguish preview, paid, blocked and unknown states. | [[academy-experience-learner-home-v1.1|Learner home]]; no cross-account transfer. |
| S06 | **Lesson and prepared audio** | Authorised written lesson, prepared English audio and progress; include free-preview and unavailable states. | [[academy-experience-lesson-delivery-v1.0|Lesson delivery]]; first two AG and FDE lessons are free under the approved rules, without teaching Tutor. |
| S07 | **Learning interaction with Lumi** | Entitled learners ask questions, request explanations and receive guided learning support alongside approved content. This could be a surface within S06 rather than a separate page. | [[academy-experience-tutor-memory-v1.0|Tutor and memory]]; no Tutor teaching in free preview and no AI certification. |
| S08 | **Practice and FDE scenario work** | Formative practice and feedback, and relevant FDE scenario-pack selection and work instructions, as permitted by the programme. | [[academy-learning-assessment-connected-design-v0.1|Learning/assessment connected design]] and [[academy-experience-lesson-delivery-v1.0|lesson delivery]]; external/local work is distinct from an Academy-hosted coding agent. |
| S09 | **Assessment and evidence submission** | Readiness, disclosed instructions, eligible submissions, actual recorded status and interrupted/review-pending cases; protect assessment material. | [[academy-experience-assessment-certification-v1.0|Assessment requirements]]; assigned human authority and programme rules apply. |
| S10 | **Professional Review** | Explain the designated formal AI-conducted recorded interaction and its evidence use; handle eligibility, acknowledgement, interruption and human review honestly. | [[academy-experience-assessment-certification-v1.0|Assessment requirements]]; this is not a claim that AI makes the final decision. |
| S11 | **Results, feedback and certificates** | Show authorised human outcomes, feedback, any applicable review/reassessment route and certificate status; distinguish verified completion from certificate issuance. | [[academy-experience-assessment-certification-v1.0|Assessment requirements]]; earned certificates remain accessible under applicable rules after paid access expires. |
| S12 | **Support and request status** | Orbi-led routine questions, help, authorised support request and factual status, with an appropriate human route and minimised handoff when needed. | [[academy-orbi-persona-charter-v1.0|Orbi charter]] and [[academy-experience-support-notices-continuity-v1.0|support/continuity requirements]]; support access, capacity and free allowance remain bounded. |
| S13 | **Account, preferences and optional memory** | Appropriate account/context, profile or correction requests, preferences and inspection/correction/removal of optional personalisation. | [[academy-experience-identity-onboarding-v1.0|Identity]] and [[academy-experience-tutor-memory-v1.0|memory]]; exact fields and routes open. No account merge. |
| S14 | **Privacy, governance and notices** | Appropriate privacy information, relevant permissions/choices, policies and notices; provide routes for privacy requests and help. | [[academy-experience-support-notices-continuity-v1.0|Notices and continuity]] and applicable privacy/authorisation sources; Founder intends contextual access to Pris, with its exact authority and charter reconciliation open. |
| S15 | **Faculty Qualification Programme (FQP) candidate pathway** | When eligible and applicable: application/nomination, programme entry, study and truthful qualification status. | [[academy-experience-faculty-qualification-work-v1.0|FQP requirements]]; AG FQP study needs verified full AG completion, and qualification is not assignment. The experienced FDE FQP entry is a distinct pathway. |
| S16 | **Guided onboarding** | The Founder directs this as the next experience after login for each user type; purposeful introduction and needs guidance tailored to context. Fields, recommendation method and re-entry remain open. | [[academy-experience-identity-onboarding-v1.0|Onboarding requirements]] and the Founder’s clarification; design it last while observing verification and other gates. |

## 3. B2C-specific commercial destinations

These belong to a **personal direct account**; a sponsored learner does not automatically see or use personal purchase flows. Prices, payment method details and terms are not decided by this inventory.

| ID | Major page / destination | Purpose and relevant states | Source / scope |
|---|---|---|---|
| C01 | **Plans, pricing and direct programme selection** | Show approved terms when available, AG or the eligible AG + FDE bundle; link from discovery or persona navigation. | [[academy-experience-catalogue-purchase-v1.0|Catalogue/purchase]]; no standalone FDE learner sale. The Founder suggests Pris as a route; its specific scope requires charter reconciliation. |
| C02 | **Checkout and payment status** | Direct purchase, verified/pending/uncertain payment and actual access activation; do not claim success based only on a redirect. | [[academy-application-operations-payment-v0.1|Payment operations]]; no invented price, provider decision or repayment request. |
| C03 | **Purchase, access and renewal status** | Relevant orders and programme access, paid validity/expiry and an available renewal path when separately specified. | [[academy-experience-learner-home-v1.1|Home/progress/expiry]] and [[academy-commercial-lifecycle-detailed-design-v0.1|commercial lifecycle]]; renewal terms remain open. |

## 4. B2B additions — organisation representative

B2B sponsored learners reuse appropriate shared learner destinations in their own organisation-scoped account. The following are **additional destinations for an independently authorised organisation representative**, not permissions granted to every sponsored learner.

| ID | Major page / destination | Purpose and relevant states | Source / scope |
|---|---|---|---|
| B01 | **Organisation registration and verification** | Organisation details, representative authority, evidence requests, pending/verified status and authorised corrections. | [[academy-experience-organisation-verification-v1.0|Organisation verification]]; no automatic approval after a timeout. |
| B02 | **Organisation persona home / workspace** | Appropriate persona-led entry to permitted organisation actions, current verification and factual next steps. | [[academy-user-experience-and-journeys-v0.5|User journeys]] §4 and current account/role checks; shared design does not merge accounts or expose learner-private material. |
| B03 | **Seat and programme entitlement purchase / quote** | Select learner seats and applicable programmes, request quote when appropriate, view approved commercial terms and payment/verification status. | [[academy-experience-organisation-seats-invitations-v1.0|Seats and invitations]]; new requests up to 25 use standard-rate route, above 25 use a quote; no invented rates. |
| B04 | **Seat, entitlement and invitation management** | Available/reserved/allocated seats, issue/queue, pending, acceptance, expiry, cancellation and appropriate next actions. | [[academy-application-operations-invitation-v0.1|Invitation operations]]; invitation is not acceptance, with 168 elapsed hours from issue/queue. |
| B05 | **Sponsored learners and authorised reporting** | Permitted learner enrolment, progress and applicable outcomes; role-scoped drill-in and no unrelated account data. | [[academy-experience-sponsored-learner-reporting-v1.0|Sponsored reporting]]; no private tutor chats, raw answers or faculty notes by default. |
| B06 | **Suspension, removal and programme credit** | Distinguish suspension and formal removal, show the factual programme-specific outcome or pending review where permitted. | [[academy-experience-organisation-seats-invitations-v1.0|Seats and credits]] read with [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]]: affected time-limited redemption stays **on hold** until expiry-at-commit is enforceable. Do not imply redemption is available. |
| B07 | **Faculty nominations and pathway status** | Eligible organisation nomination, allowance and authorised high-level status; link to a candidate's own FQP journey. | [[academy-experience-faculty-qualification-work-v1.0|Faculty qualification]]; nomination does not appoint a faculty member or assessor. |
| B08 | **Organisation account, representatives and support** | Appropriate organisation settings, authorised representative context and organisation-specific help or notices. | [[academy-experience-organisation-verification-v1.0|Organisation verification]] and [[academy-application-operations-identity-v0.1|identity operations]]; no authority follows merely from a role selector or persona choice. |

## 5. Platform users — Founder, Super Admin and Operations Admin

These are **candidate destination groups**, not a grant of access to every platform role. The same persona-led home can adapt to the active platform role and scope, but each item and action must be evaluated against [[academy-authorization-architecture-v1.6|Authorization v1.6]] and [[academy-l2-platform-administration-and-sensitive-access-v1.0|platform administration and sensitive access]]. Founder, Platform Super Admin and Platform Operations Admin are distinct roles; one person may hold more than one role, checked independently.

| ID | Major page / destination | Working purpose | Access and design boundary |
|---|---|---|---|
| P01 | **Platform persona home / work overview** | Role-relevant persona entry, pending work and factual notices. | Display only information and actions permitted in the active context; no universal admin dashboard or blanket persona privileges. |
| P02 | **User, organisation and account operations** | Search permitted account/organisation records, view minimum status and handle authorised access-support requests. | Search/status does not authorise private learner content or disclose credentials. |
| P03 | **Organisation verification review** | Review submitted organisation and representative evidence, request missing information and record authorised outcomes. | Only appropriately authorised reviewers; pending or timeout is not verification. |
| P04 | **Roles, delegations and access** | Relevant appointments, assignments, scoped grants and revocations, including current policy context. | Founder appoints Super Admin and Auditor; Founder or Super Admin may appoint Operations Admin as the source permits. A role or recommendation does not self-grant authority. |
| P05 | **Programme access and exceptions** | Authorised entitlement status, controlled access actions, support exceptions and individual extension requests. | Apply each matrix row, approved evidence, time and scope; Founder or Platform Super Admin may approve a special extension individually. No blanket override. |
| P06 | **Commercial, payments and reconciliation** | Scoped order/payment evidence, uncertain payment review, sponsored credits and related operations. | Actual provider evidence, terms, assigned responsibilities and refund authority remain controlled; affected time-limited credit redemption remains on hold. |
| P07 | **Support cases and sensitive-access requests** | Triage support, request necessary consent or an approved exception, follow up and show factual status. | Learner approval is the default for sensitive support access, subject to separately controlled exceptions; a ticket or admin title is not blanket access. |
| P08 | **Programmes and content operations** | Appropriate curriculum/content authoring, versioning, review and publication work where separately authorised. | Faculty, author, reviewer and publisher privileges are independently assigned; do not infer all platform admins can change approved content. |
| P09 | **Faculty, assessment and qualification operations** | FQP applications and nominations; assign or review faculty/assessor work where authorised, with separate assigned assessment workspaces. | Qualification is not assignment; formal outcomes belong to the appropriately assigned human assessor. Platform admin status alone is not assessor authority. |
| P10 | **Governance, privacy, policy and audit** | Relevant governance issues, privacy requests, controlled policy review and permitted audit evidence. | Founder approval and separately authorised execution apply to high-risk policy changes; audit visibility is role/purpose limited and does not automatically expose private content. |
| P11 | **Persona oversight and denied-request review** | Nex-supported preparation of actual denied requests, permitted queue/status and Founder-specific decisions. | Actual denials stay denied and go to Founder; no routine manual approval of every response, and any later execution needs fresh independent checks. |
| P12 | **Persona safety and operational continuity** | Permitted pause, incident, trace-failure and recovery work; truthful states and authorised next steps. | Founder may pause; separately named people may be authorised to pause; restart requires Founder approval. Availability, mechanism and incident processes remain open. |
| P13 | **Operational reporting and communications** | Duty-scoped operational reports and approved notices/dispatch status relevant to work. | Reporting is not a right to underlying private chats or all manager data; sent, delivered and completed are distinct facts. |

**Role interpretation:** the Founder has the reserved governance and decision rights recorded in the authorization sources. A Platform Super Admin has broad but conditional operational rights; a Platform Operations Admin has delegated, duty-limited operations. Even the Founder does not receive unrestricted private learner material solely from role title. The inventory identifies necessary areas, not the detailed per-action permission matrix or a deployed interface.

**Separate assigned roles:** faculty and assessors may need their own assigned teaching, review and evidence workspaces alongside P09. A person who has a platform role does not automatically gain these assignments. Auditor access is a separate, read-only role and should be designed according to its approved scope, not assumed for every platform admin. [[academy-experience-faculty-qualification-work-v1.0|Faculty qualification/assigned review requirements]] and the authorization matrix remain authoritative.

## 6. Page boundaries and later design checks

- **Not extra pages by default:** loading, empty, unverified, blocked, pending, denied, expiry, offline/unavailable, safe retry, support and success/failure are states that the relevant destinations must handle. A ticket exists only after confirmed creation; no unauthorised or unverified success should be shown.
- **Persona entry points are not permissions:** the Founder intends all four personas to be available to all user types, with each interaction checked against user and persona scope, policy and applicable context. Reconcile the current charters before implementation. Minimise handoffs; formal assessment and reserved Founder decisions remain human responsibilities, while routine permitted AI responses do not require manual approval one by one.
- **Two account contexts:** a person's B2C and each B2B account use separate emails and records. A screen component may be shared, but content and permitted actions depend on the actual account, relationship and role. B2B organisation administration is not the same as sponsored learner access.
- **No programme information before email verification:** the login and verification journeys are distinct from the verified catalogue and free lessons.
- **Faculty and Academy operations:** candidate FQP and B2B nomination are included; platform operations and Founder review are listed above. Faculty/assessor and auditor work requires its own scoped design, not assumed platform-administrator privileges.
- **Study, not validation:** exact navigation, page count, interactive behaviour, use of 3D, mobile design, copy, colours in each state, accessibility and performance still require individual review and testing. Static login approval is not proof of functionality or conformance.

## 7. Review questions

1. Is the expanded platform-user destination list complete enough for major-page review, and are any areas better combined before screen design?
2. For the same persona, how should interaction differ between Founder, platform admins, organisation owner/admin and individual learners? Which actions are advice, requests or execution, and which information is permitted for each context?
3. Should a persona open a dedicated conversation space, navigate directly to pages, or provide both? How should accessible direct navigation coexist with the persona-led experience?
4. What exact non-teaching interaction should be available with Lumi in free preview, and which Pris/Nex roles or audience changes require controlled charter amendments? Existing restrictions remain until reconciled.
5. For onboarding after login, how should new, returning and interrupted users encounter it, and when does verification occur? Do not assume a bypass of the existing verification requirement.

## Sources reviewed

- Build-Design: [[academy-lifecycle-flows-batch-v0.1|cross-domain lifecycle flows]], [[academy-commercial-lifecycle-detailed-design-v0.1|commercial connected design]], [[academy-learning-assessment-connected-design-v0.1|learning and assessment connected design]], [[academy-build-api-boundaries-operations-v0.1|API boundaries]] and the linked identity, invitation and payment operation candidates. These are working inputs, not proof of live operation.
- Approved interaction sources: [[academy-experience-interaction-batch-v1.0|interaction batch]] and linked identity, learning, assessment, commercial, organisation, support and faculty documents above, read with later decisions.
- Experience and persona foundations: [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|D-556]], the four linked Academy persona charters and [[academy-product-scope-and-first-release-boundary-v0.8|product and release scope]].
- Platform roles and actions: [[academy-authorization-architecture-v1.6|Authorization v1.6]] §§2–4, 6 and 8; [[academy-l2-platform-administration-and-sensitive-access-v1.0|platform administration and sensitive access]]; [[academy-experience-organisation-verification-v1.0|organisation verification]]; [[academy-experience-faculty-qualification-work-v1.0|faculty qualification and review]].

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Compiled candidate shared learner, B2C commercial and B2B organisation destinations from existing build-design and interaction material; captured the Founder’s persona-home direction and charter reconciliation points. | Draft for Founder discussion; no new persona permission, UI, implementation or release approved. |
| Contextual access and platform users | Recorded the Founder’s direction for all user types to access all personas under contextual controls; clarified onboarding follows login while its design is last; added Founder, Super Admin and Operations Admin destination groups. | Founder’s direction recorded for discussion; reconcile affected locked charters and detailed authority before implementation. Page inventory remains draft. |
