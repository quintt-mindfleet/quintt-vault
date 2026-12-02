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

The Founder approved the [[academy-login-layout-study.png|desktop login visual]] and wants the Academy home to be a **persona page**, not a conventional SaaS dashboard: users encounter personas as the primary way to interact and reach their respective destinations. B2C learner designs should be reused where suitable for sponsored B2B learners; B2B additionally needs organisation-handling areas. Agree the major pages first, then design screen by screen; discuss onboarding design last. This is the **design discussion order**, not a change to the actual onboarding journey.

The Founder’s initial examples are Lumi for learning, Orbi for support, Pris for governance/privacy and potentially pricing and user/account areas, and Nex as master controller. These are a navigation concept for discussion. A persona can guide users to a destination without independently owning or executing the destination's actions. Maintain an accessible, direct way to reach authorised tasks without depending on a 3D model, animation or a conversation; identity, account, permissions and entitlement are enforced independently. AI must be identified as AI, not a human.

**Important charter reconciliation:** [[academy-lumi-persona-charter-v1.0|Lumi]] is the entitled programme Tutor (not available as a teaching Tutor in free preview); [[academy-orbi-persona-charter-v1.0|Orbi]] supports routine Academy questions and may route account/payment issues without independently executing account changes or refunds. [[academy-pris-persona-charter-v1.0|Pris]] is currently an advisory ethics persona for **authorised governance requesters**, not generally approved as a learner-facing account, pricing or privacy agent. [[academy-nex-persona-charter-v1.0|Nex]] coordinates bounded work and denied-request preparation for Founder review; its current audience does **not** include all learners. The Founder’s new suggestions warrant discussion and, where they extend these charters or audiences, controlled amendment before treating those changes as authorised. Do not present Nex as an unrestricted controller or manual human reviewer of every response; QUINT is distinct from Nex and independent controls enforce permissions.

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
| S14 | **Privacy, governance and notices** | Appropriate privacy information, relevant permissions/choices, policies and notices; provide routes for privacy requests and help. | [[academy-experience-support-notices-continuity-v1.0|Notices and continuity]] and applicable privacy/authorisation sources; Pris access/ownership requires separate decision. |
| S15 | **Faculty Qualification Programme (FQP) candidate pathway** | When eligible and applicable: application/nomination, programme entry, study and truthful qualification status. | [[academy-experience-faculty-qualification-work-v1.0|FQP requirements]]; AG FQP study needs verified full AG completion, and qualification is not assignment. The experienced FDE FQP entry is a distinct pathway. |
| S16 | **Guided onboarding** | Purposeful introduction and needs guidance, with fields, recommendation method and re-entry still open. | [[academy-experience-identity-onboarding-v1.0|Onboarding requirements]]; design discussed last, not necessarily performed last. |

## 3. B2C-specific commercial destinations

These belong to a **personal direct account**; a sponsored learner does not automatically see or use personal purchase flows. Prices, payment method details and terms are not decided by this inventory.

| ID | Major page / destination | Purpose and relevant states | Source / scope |
|---|---|---|---|
| C01 | **Plans, pricing and direct programme selection** | Show approved terms when available, AG or the eligible AG + FDE bundle; link from discovery or persona navigation. | [[academy-experience-catalogue-purchase-v1.0|Catalogue/purchase]]; no standalone FDE learner sale. The Founder’s suggestion of Pris as a route is open, not a charter amendment. |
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

## 5. Page boundaries and later design checks

- **Not extra pages by default:** loading, empty, unverified, blocked, pending, denied, expiry, offline/unavailable, safe retry, support and success/failure are states that the relevant destinations must handle. A ticket exists only after confirmed creation; no unauthorised or unverified success should be shown.
- **Persona entry points are not permissions:** Lumi, Orbi and any authorised future entry to Pris/Nex can guide or offer actions only within approved scope, using minimised handoffs and independently checked rights. Formal assessment and reserved Founder decisions remain human responsibilities; routine permitted AI responses do not require manual approval one by one.
- **Two account contexts:** a person's B2C and each B2B account use separate emails and records. A screen component may be shared, but content and permitted actions depend on the actual account, relationship and role. B2B organisation administration is not the same as sponsored learner access.
- **No programme information before email verification:** the login and verification journeys are distinct from the verified catalogue and free lessons.
- **Faculty and Academy operations:** candidate FQP is included where relevant, and B2B nomination is included. Assigned faculty/assessor work and internal Quintuple finance, operational support, governance and Founder review have separate restricted requirements; list and design them as a later role-specific inventory rather than treating them as learner or organisation pages. Nothing here excludes their approved release responsibilities.
- **Study, not validation:** exact navigation, page count, interactive behaviour, use of 3D, mobile design, copy, colours in each state, accessibility and performance still require individual review and testing. Static login approval is not proof of functionality or conformance.

## 6. Review questions

1. Does this set of destination groups cover the B2C learner and organisation journeys at the right level, or should any be combined or added before screen design?
2. Should a persona open a dedicated conversation space, navigate directly to pages, or provide both? How should an accessible direct-navigation route coexist with the persona-led experience?
3. For Pris, does the Founder intend general learner-facing guidance for privacy, pricing and account navigation? If so, define its exact audience and advisory scope and review the charter change; routing to a page does not by itself grant access to pricing drafts or account actions.
4. For Nex as “master controller,” what should be visible to an ordinary learner versus available only to authorised staff/Founder? Existing charter limits remain until specifically amended.

## Sources reviewed

- Build-Design: [[academy-lifecycle-flows-batch-v0.1|cross-domain lifecycle flows]], [[academy-commercial-lifecycle-detailed-design-v0.1|commercial connected design]], [[academy-learning-assessment-connected-design-v0.1|learning and assessment connected design]], [[academy-build-api-boundaries-operations-v0.1|API boundaries]] and the linked identity, invitation and payment operation candidates. These are working inputs, not proof of live operation.
- Approved interaction sources: [[academy-experience-interaction-batch-v1.0|interaction batch]] and linked identity, learning, assessment, commercial, organisation, support and faculty documents above, read with later decisions.
- Experience and persona foundations: [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|D-556]], the four linked Academy persona charters and [[academy-product-scope-and-first-release-boundary-v0.8|product and release scope]].

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Compiled candidate shared learner, B2C commercial and B2B organisation destinations from existing build-design and interaction material; captured the Founder’s persona-home direction and charter reconciliation points. | Draft for Founder discussion; no new persona permission, UI, implementation or release approved. |
