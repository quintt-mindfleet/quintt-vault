---
title: "Academy — Experience Design Work Area"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# Academy experience design — work area

Academy is the first application of the [[quintuple-brand-identity-start-v0.1|company-wide visual identity and approved design studies]]. The Founder directed that frontend design use the approved studies as its baseline; screen design continues with the Founder rather than treating earlier illustrative mockups as finished specifications. Review the [[academy-product-foundation-review-index-v0.1|Academy product foundation]], [[academy-experience-requirements-batch-v0.1|experience discussion briefs]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|D-556 AI-native direction]] and [[academy-frontend-design-craft-discussion-guidance-v0.1|frontend craft guidance]] before agreeing individual screens.

Each future screen review should identify the user and account/context, purpose, content and actions, actual backend state/authority, responsive and accessible behaviour, and open decisions. Approved colours, typography and the QUINT concept are recorded in the linked brand area; individual screens, exact persona appearance and detailed implementation remain open. The separately recorded credit-redemption hold and the Academy build/release gates remain in force. Existing experience and persona documents remain at their current paths; this is navigation and a workspace for future review, not an authority transfer or implementation.

## Screen-by-screen discussion — Founder’s sequence

The Founder selected this **design discussion order**: first the login page; then the B2C learner home and the other screens from the B2C learner perspective; reuse suitable designs for B2B learners while designing the additional organisation-handling screens B2B needs; include platform-user screens; and discuss onboarding design finally. The Founder clarified that **onboarding is the next experience after login for every user type**; designing it last does not put it last in the actual journey. Verification, returning-user and incomplete-onboarding mechanics remain to be designed under existing safeguards. B2C and B2B accounts, emails, records, permissions and applicable experiences remain separately governed; design reuse does not merge them or grant access.

The locked [[academy-experience-identity-onboarding-v1.0|identity and onboarding interaction requirements]] govern account context and email verification; detailed fields, verification and recovery mechanics remain open. For later work, [[academy-experience-learner-home-v1.1|learner-home requirements]] describe authorised no-programme, free-preview, paid, blocked, expiry and unknown states without selecting a layout.

### Login — first visual study

[[academy-login-layout-study.png|View the Founder-approved login layout study]] in `Approved/`. The Founder approved this desktop visual layout after selecting it for review. It uses the selected primary palette and the approved abstract QUINT image as references. The large coloured QUINT form is an AI-generated interpretation: it may change geometry, materials and exact colours and is not an approved final logo or production 3D asset. Generated typography and rendered pixels are illustrative; the image does not establish use of the actual approved font files, exact hex values, accessibility, responsiveness or real functionality.

The visible email field, Continue button, registration and help links are approved as part of this static visual layout; their implementation and underlying flows are not decided by the image. **Continue does not select an authentication method:** password, OTP, SSO, recovery, validation and account-selection behaviour remain to be decided under the existing identity and security requirements. The sample does not show Academy or programme information to an unverified user. Actual states, permissions, accessibility and mobile layout need separate design and validation. Approval of the visual does not authorise implementation or release.

### Persona-led home and page inventory

The Founder directs a persona-led home shared in visual approach by B2C and B2B: users encounter personas first and navigate to relevant areas through them, with direct accessible routes also needing design. Lumi would guide learning, Orbi support, Pris governance/privacy and potentially pricing/account areas, and Nex would be the master controller. The Founder clarified that **all personas are intended to be accessible to all user types**, but the interaction, information and actions depend on each user's role, policy and other conditions. The Founder approved general Lumi navigation and introductions in free preview while teaching remains entitlement-gated. This direction does not grant a persona the user's full authority or bypass separate checks; existing Pris and Nex audience limits and Lumi's free-preview boundary require controlled reconciliation. See the Founder-approved [[academy-frontend-major-pages-and-persona-navigation-v0.1|frontend major-page inventory]] for the source-based destination groups and open decisions.

### Persona home — comparative visual study

At the Founder’s request, two visual concepts of the same persona-led desktop home were offered, with a primary-palette reference to the approved login and typography directions. The Founder selected and subsequently **approved [[academy-persona-home-study.png|this desktop persona-home visual]]**, which is now in `Approved/`. The still suggests a shared persona stage and an Orbi chat overlay; it cannot demonstrate a working modal, authorised navigation, responsive 3D, font accuracy or accessibility.

The generated people are illustrative placeholders, not approved appearances or genders; final personas should be Indian-based and require separate design. The graphic in the Orbi chat header resembles the abstract QUINT concept and must not be interpreted as Orbi's identity. Generated captions, including “You can ask me anything” and the Pris description, do not define persona charters, capability or permissions. The approved image does not clearly show the requested navigation choices inside the chat modal; their detailed design remains open. Palette pixels, typography and visual geometry are illustrative; apply the approved studies rather than treating the image as production specification. Permission-dependent behaviour, mobile design and underlying implementation remain open.

### Persona-led navigation — discussion proposal

The Founder asks how navigation can work without a conventional SaaS sidebar. The proposed model is **persona-led, not persona-exclusive**: clicking Lumi opens the learning guide and relevant destinations for S04–S11, and the home-to-persona transition can use crafted motion. Lumi is the primary guide for those destinations, not the only persona permitted to participate; other personas can visibly join where relevant, subject to independent authority. This is a navigation idea under discussion, not a change to permissions or approval of a particular animation.

**Working recommendation:** from the shared home, select Lumi; use a gentle transition into a Lumi conversation/navigation surface offering both chat and clearly labelled, directly selectable learning destinations. Group the approved inventory into **Explore programmes** (S04), **My learning** (S05–S08), **Assessments and review** (S09–S10), and **Results and certificates** (S11). S07 is Lumi's learning interaction and may remain part of the conversation rather than a separate page. Select a destination to open its own working screen while preserving an obvious way back to Lumi or home. These groups are proposals for discussion, not a fixed menu or new pages.

The available destinations and actions must follow the active user/account, role, programme and entitlement; an available persona does not override a restricted destination. In free preview, Lumi can provide introductions and navigation as the Founder directed, but not paid teaching; details need controlled charter reconciliation. If Orbi, Pris or another persona joins, identify the handoff, share only necessary permitted context and check the receiving persona independently, with user approval where required. Formal assessments and human decisions retain their existing protections. Use a reduced-motion or no-motion equivalent, keyboard/screen-reader access, visible focus, direct navigation and an accessible path that does not require chat or a 3D view. Exact layout, timing, modal behaviour and mobile adaptation remain for review.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Created Academy experience work area and source reading path. | Draft; no screens or implementation approved. |
| Approved-study baseline | Linked the Founder’s approved design-study baseline and retained screen-by-screen review. | Navigation clarification; individual screens and build remain unapproved. |
| Screen discussion | Recorded learner home as a possible first representative screen and linked its existing interaction requirements. | Proposal only at that stage; no screen or layout selected. |
| Login study and design sequence | Recorded the Founder’s login → B2C screens → B2B adaptations and additional screens → onboarding design order; added the selected login visual study. | Discussion sequence approved; image selected for viewing at that stage. No authentication method, build or release approved. |
| Login approval and persona-led inventory | Founder approved the login layout, requested a persona-led shared home direction and a B2C/B2B page inventory before screen design. Moved the approved static image unchanged into `Approved/` and linked the frontend inventory. | Desktop visual approved; behaviour, additional persona authority, responsive design, implementation and release remain separate. |
| Contextual persona access and onboarding | Founder clarified that all user types should access all personas under contextual controls, onboarding follows login even though it is designed last, and platform-user screens must be inventoried. | Direction recorded for discussion; reconcile locked persona charters and design detailed permissions and journeys before implementation. |
| Inventory approval and persona-home study | Founder approved the major-page inventory and confirmed non-teaching Lumi introductions and navigation for free preview; requested comparative persona-home visuals and selected one for viewing. | Inventory and Lumi direction approved at stated scope; the still was not yet home-approved at that stage. |
| Persona-home visual approval and navigation discussion | Founder approved the selected persona-home visual; moved the image unchanged to `Approved/`. Recorded the proposed Lumi-led navigation and multi-persona participation for discussion. | Desktop visual approved; navigation grouping, transitions, cross-persona behaviour, exact persona appearances, implementation and release remain open. |
