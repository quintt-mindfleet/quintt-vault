---
title: "Academy — End-to-End Experience Coverage and Handoff Review"
type: vertical-kb
status: draft
version: v0.1
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-frontend-major-pages-and-persona-navigation-v0.1]]", "[[academy-experience-design-start-v0.1]]", "[[academy-connected-organisation-platform-experience-v0.1]]", "[[quintuple-experience-first-iteration-method-v0.1]]", "[[quintuple-visual-foundation-batch-review-v0.1]]"]
tags: [academy, frontend, experience, coverage, handoff, draft]
---

# End-to-end experience coverage and handoff review

> **Status: draft, requested by the Founder for review.** This maps the approved major destination groups to representative static visuals, identifies significant gaps and preserves a future handoff. It is a selected experience-level comparison, **not a clause-by-clause requirements audit, design-completeness certificate, implementation approval, security/accessibility test or release gate**. Publication is not approval of this review. Sources and locked decisions retain their authority; the Founder remains the decision-maker.

## 1. Executive assessment

The planned visual sequence has reached the major destinations for **direct learning, sponsored learning, organisation operations, Quintuple platform operations and onboarding**. Each of the S01–S16, direct-commercial C01–C03, organisation B01–B08 and platform P01–P13 destination groups has at least a relevant approved representative reference in the selected mapping below. **Representative does not mean complete:** an image may show only a single pending state or a navigation entry rather than the complete journey. Additional states, corrections, permissions, product behaviour and validation remain open.

The strongest common foundation is the persona-led experience, shared learner patterns and connected handoffs. The principal near-term risks are the gaps between those stills: **identity and verification order; complete commercial and renewal flows; sponsorship/seat state transitions; private learning versus formal evidence; per-role/per-persona authority; and accessibility, recovery and editable assets**. Treat these as a prioritised design and governance backlog, not evidence that systems are operational.

The visual foundation batch remains draft: six theme/backdrop studies, the theme specimen and persona brief are **not approved as final assets**. The Founder approved the discussed starting context-to-theme direction, the two palette studies and typography at their stated scopes. The specific treatment, a production theme selector, final personas/QUINT, responsive assets and code-friendly package remain open. Infrastructure and package choices belong in the separate future discussion requested by the Founder.

## 2. Coverage map — shared learner destinations

**Reading the table:** 'Reference' means the named image(s) or review contains an approved static example; 'Open' names important missing areas, not every acceptance criterion. The S06/S07 identification follows the locked inventory: the Founder previously called the lesson group S07, while the inventory calls it S06 and uses S07 for Lumi interaction. Do not renumber silently. See [[academy-experience-design-start-v0.1|experience design record]] for individual visual approvals, source links and defects.

| ID / destination | Representative reference | Important remaining work |
|---|---|---|
| S01 Login, registration, recovery | [[academy-login-layout-study.png|Approved login]] | Registration, account-safe recovery, authentication method, validation and returning-user states are not designed end to end. |
| S02 Email verification and invitation entry | [[academy-s16-onboarding-batch-review-v0.1|N02 and N05]] | Verified, expired, interrupted and resend states, safe entry and invitation/verification ordering remain open; pending is not success. |
| S03 Persona home | [[academy-persona-home-study.png|Persona home]]; [[academy-s16-onboarding-batch-review-v0.1|N03]] | Modal navigation details, role-specific actions, direct routes, actual personas, responsive and accessible states remain open. |
| S04 Explore and programme details | [[academy-lumi-explore-programmes-further-study.png|Approved Explore]] | Verified-user content, complete programme detail, prerequisite and access states; illustration is not final copy or identity. |
| S05 My learning | [[academy-frontend-my-learning-screen-inventory-v0.1|M01–M07 and learning-path references]] | Actual access, expiry, progress, empty/blocked/unknown states and non-transfer between accounts. |
| S06 Lesson and prepared audio | [[academy-experience-design-start-v0.1|L01–L08 lesson references]] | Authored lesson remains authoritative; audio production, playback, save/recovery, FDE variants and accessibility remain open. Five approved images are locally absent in the current workspace (§6), not absent from remote main. |
| S07 Lumi learning interaction | [[academy-s07-lumi-tutor-batch-review-v0.1|U01–U05]] | Tutor behaviour, optional memory controls, unavailable/denied states and controlled charter reconciliation. Preview navigation is not teaching. |
| S08 Practice and FDE scenario work | [[academy-frontend-practice-and-fde-scenario-screen-inventory-v0.1|P01–P08 references]] | Founder marked representative S08 concept complete; actual save, feedback, technical handoff and change states remain open. Eight images are locally absent (§6). |
| S09 Assessment/evidence | [[academy-frontend-assessment-evidence-screen-inventory-v0.1|A01–A08 references]] | Programme-specific instructions, evidence intake, truthful durable receipt, corrections and protected states. Four images are locally absent (§6). |
| S10 Professional Review | [[academy-frontend-professional-review-screen-inventory-v0.1|R01–R07 references]] | Notices, recording, interruption/recovery, assignment and independently made human outcome remain unimplemented. |
| S11 Results, feedback, certificates | [[academy-frontend-results-feedback-certificate-screen-inventory-v0.1|S11 C01–C08 references]] | Human outcome, verified completion, issuance and sharing are distinct; retention and minimum disclosure need design. |
| S12 Orbi support | [[academy-frontend-orbi-support-screen-inventory-v0.1|O01–O07 references]] | Actual service capacity, direct human route, request creation, factual status, privacy and interruption handling. |
| S13 Account and optional memory | [[academy-frontend-account-access-trust-screen-inventory-v0.1|T01–T05 references]] | Real settings, optional memory inspection/correction/removal, save/error and context changes; mandatory records remain separate. |
| S14 Privacy, governance and notices | [[academy-frontend-account-access-trust-screen-inventory-v0.1|T06–T08 references]] | Actual notices, legal/privacy content, controls, request handling and scoped access are not provided by the images. |
| S15 Faculty qualification candidate | [[academy-s15-fqp-batch-review-v0.1|F01–F06]] | Eligibility, supervised work and independent human qualification; qualification and later assignment remain separate. |
| S16 Guided onboarding | [[academy-s16-onboarding-batch-review-v0.1|N01–N08]] | Order, required fields, consent, return/recovery and verification/invitation boundaries need decisions. Onboarding follows login as directed; this does not mean repeating it on every sign-in. |

## 3. Coverage map — commercial, organisation and platform

### Direct commercial (C IDs here are not S11 C IDs)

| ID | Approved representative reference | Important remaining work |
|---|---|---|
| C01 Plans and programme selection | [[academy-b2c-commercial-batch-review-v0.1|C01]] | Actual prices, taxes, terms and pre-commitment review; FDE beyond-preview eligibility. |
| C02 Checkout and payment | [[academy-b2c-commercial-batch-review-v0.1|C02]] | Image shows unconfirmed payment only; complete pre-commitment checkout, payment choice, receipt, failure, retry and uncertain states are missing. |
| C03 Purchase, access, renewal | [[academy-b2c-commercial-batch-review-v0.1|C03]] | Actual access dates, expiry, renewal and additional statuses are not illustrated or decided by the image. |

### Organisation (B01–B08)

All references are in the approved [[academy-b2b-organisation-batch-review-v0.1|organisation visual batch]]; their IDs match the organisation destination inventory. Each covers a possible state, not every flow.

| ID | Representative view | Important remaining work |
|---|---|---|
| B01 | Verification under review | Evidence, representative authority, factual outcomes and authorised Quintuple review. |
| B02 | Persona-led organisation home | Role-scoped actions and reporting; no default private learner access. |
| B03 | Programme/seat request | Actual commercial terms, payment/quote status and all approved programme combinations. |
| B04 | Seat and invitation overview | Issue, reservation, acceptance, expiry, cancellation, delivery and concurrency states. |
| B05 | Sponsored learner reporting | Scope, permitted drill-in, factual data and privacy safeguards. |
| B06 | Suspension/removal and pending credit | Programme-specific calculation and handling; affected time-limited redemption remains on hold. |
| B07 | Faculty nomination status | Nomination, human selection, qualification and later assignment remain separate. |
| B08 | Organisation account/support | Authorised representative changes, privacy content and actual support routes. |

### Platform (P01–P13)

The ten approved [[academy-platform-operations-batch-review-v0.1|platform studies]] use batch labels X01–X10. Grouping destinations in a study does **not** merge their responsibilities or complete their detail.

| ID | Representative | Important remaining work |
|---|---|---|
| P01 Platform home | X01 | Context-specific work and direct navigation for each authorised role. |
| P02 People and organisations | X02 | Search and details separately scoped; no blanket access to private material. |
| P03 Organisation review | X03 | Actual evidence, representative authority and human reviewer outcome. |
| P04 Roles/delegations | X04 | Appointments, grants, revocations and separation of Founder-only rights. |
| P05 Programme access/exceptions | X04 | Programme-specific evidence, authority and individual extension decisions. |
| P06 Commercial operations | X05 | Verified payment evidence, reconciliation, quote/refund authority and credit hold. |
| P07 Support/sensitive requests | X06 | Consent or independently governed exception, restricted access and truthful case status. |
| P08 Content operations | X07 | Separately authorised authorship, review and publication, real version lineage and rollback. |
| P09 Faculty/assessment operations | X08 | Selection, qualification, assignment and independent human assessment. |
| P10 Privacy/governance/audit | X09 | Role/purpose-scoped privacy and read-only audit work; high-risk policy decisions. |
| P11 Persona-denial oversight | X09 | Actual denial remains denied pending Founder review; later execution is separately rechecked. |
| P12 Safety/continuity | X10 | Permission/trace failure, scoped safe stop and Founder-approved restart; no automatic replay. |
| P13 Reporting/communications | X10 | Real report and notice scopes, delivery states and record provenance. |

Assigned faculty/assessor and auditor workspaces are not fully designed merely because P09/P10 have examples. Campus and MindFleet remain separately scoped product directions; Academy patterns may inform them without implying cross-product data sharing, identity, runtime or commercial offer.

## 4. End-to-end handoffs — where further design matters most

| Connected journey | What is visually anchored | Critical handoff still to resolve or validate |
|---|---|---|
| Login → onboarding → discovery | S01, N01–N04, S03–S04 | Email verification must precede Academy/programme information and free lessons. Determine safe verification and re-entry order, account recovery, actual disclosures and context handling without revealing account existence. |
| Direct choice → payment → access → renewal | C01–C03, S05 | Complete pre-commitment terms/price and payment UX; distinguish unconfirmed/failed/confirmed payment, enrolment, clock and access. Do not request payment again solely for delayed access. Define expiry, renewal and interruption states separately. |
| Organisation verification → seats → invitation → sponsored learning | B01/B03/B04, X03/X05, N05, S05–S07 | Organisation and representative verification are separate from email. Design seat reservation, issue, delivery, acceptance, expiry/cancellation and race handling with independent checks. Invitation is not acceptance. Keep sponsored and direct records separate. |
| Learning → practice → assessment → outcome → certificate | S06–S11 | Preserve authored sequence and entitlement; distinguish ordinary private Tutor chat, formative practice, disclosed formal review, assigned human assessment, verified completion and separate issuance. No automatic pass or certification by AI. Preserve independently retainable earned certificate routes subject to the separately designed mechanism. |
| Organisation reporting → learner change → credit | B05/B06, X05/X06 | Show only permitted status, not private Tutor chats, raw answers or faculty notes by default. Suspension is not removal or automatic credit. Apply approved programme-specific calculation. [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] sets the India-local anniversary of formal removal (29 February → 28 February) for the specific D-604 paid sponsored pre-start credit case, not all credit. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected time-limited redemption until expiry-at-commit is enforceable. |
| Nomination → qualification → assignment | B07, F01–F06, X08 | Nomination, selection, human qualification and assignment are distinct; AG FQP requires verified full AG completion for study, while the experienced FDE route has its own entry conditions. |
| Persona → support / denial / safety | S07, S12–S14, X06/X09/X10 | Each actor and handoff needs independent authority and minimum permitted context; actual denials go through Nex/Masterpod to Founder and remain denied. Distinguish missing checks from actual denial. Permission/trace failure blocks affected interaction; Founder approval is required for restart of paused capability. |

These links illustrate relationships, not proof of a working transition, shared backend, qualified review or a deployed operational control.

## 5. Handoff backlog and decision sequence

Priority describes **recommended review order**, not a newly approved release plan or claim that all other issues are lower legal/safety risks. Owners listed are **roles to involve or assign**, not named personnel or evidence of delegation.

| Order | Work / explicit decision needed | Dependencies and roles to involve | Evidence or output before a later build/release decision |
|---|---|---|---|
| 1 | Agree a narrow Academy slice and map real entry, verification, entitlement and account-context states; decide invitation/verification order and returning-user recovery without bypassing existing restrictions. | Founder, experience, identity/authorisation and privacy roles; resolve S06/S07 naming separately. | Reviewed journey/state matrix, copy/disclosures, permitted context actions and source links; test cases remain to be executed. |
| 2 | Complete direct checkout and renewal design, and sponsor verification/seat/invitation/credit handoffs. Decide terms and scope separately; preserve the D-647 redemption hold. | Commercial, authorised operations, privacy/legal and engineering roles as appropriate; Founder decisions where required. | Approved terms and factual state/ownership mappings; failure, concurrent and uncertain-outcome handling; qualified reviews where needed. No payment/provider or price is chosen here. |
| 3 | Reconcile the Founder's broad contextual persona direction and free-preview non-teaching access with existing locked Lumi, Nex and Pris charters and applicable authorisation; design independent support and denial routes. | Founder, governance/authorisation, privacy and experience roles. | Controlled amendment proposal and approval where required; per-action authority, minimised data/handoff and candidate tests. Do not silently amend locked sources or manually approve every ordinary AI response. |
| 4 | Connect learner, practice, evidence, assigned human review, results and issuance; complete faculty/assessor and auditor-specific experiences where in scope. | Programme owners, authorised faculty/assessors, governance and experience roles; appoint actual owners separately. | Programme-specific content, notices, assistance and evidence rights; human decision, completion, issuance and retention states; synthetic end-to-end tests when authorised. |
| 5 | Correct known generated copy and misleading status/authority cues, establish actual shared component states, direct navigation and accessible/responsive alternatives. | Design/experience and accessibility reviewers; relevant content and policy owners. | Corrected approved-content references, contrast/focus/non-colour cues, keyboard/screen-reader, mobile and reduced-motion tests on real rendered states. Images themselves are not such tests. |
| 6 | Review the **still-draft** visual foundation studies and separately define editable persona, QUINT and backdrop assets; carry the brand and compatibility requirements into the requested future infrastructure conversation. | Founder, brand/design and later infrastructure/engineering roles; licensing review as appropriate. | Chosen asset direction and rights, source/layering/performance and fallback requirements; reconcile older typography/colour authority. No 3D engine, package, deployment or logo is selected here. |

Examples of **high-impact correction candidates**, not an exhaustive defect list: S16 N07 suggests overbroad Operations Admin oversight and N08 has garbled copy; platform X03 implies AI can record a verification outcome, X08 suggests unapproved Nex nomination review and X10 mixes delivered/unknown notice states; B2B B08 invents a copyright and subscription label; S11 C01 uses a check-like certificate indicator despite pending status. Their respective reviews retain the complete known observations. Correcting these does not require discarding the Founder-approved static visual direction.

## 6. Evidence, local workspace and limitations

- **Approval evidence:** the individual image decisions and known defects are in [[academy-experience-design-start-v0.1|the experience design record]] and the linked batch reviews. S08 alone was explicitly marked concept-complete at representative visual scope; this review does not claim exhaustive screen completion elsewhere.
- **Observed working-tree condition:** at this review, 17 previously tracked approved PNGs are marked deleted locally: S06 L04–L08 (5), S08 P01–P08 (8), and S09 A01–A04 (4). All 17 were verified in `origin/main` at commit [`5404ed4d661ebf8e2837c910e1ab509704ef53ce`](https://github.com/quintt-mindfleet/quintt-vault/tree/5404ed4d661ebf8e2837c910e1ab509704ef53ce/03_Verticals/02_Academy/02_Product-and-Experience/02_Academy-Experience/Approved). These pre-existing local deletions were **not restored, staged or changed** during this review. Local Obsidian links to those files can therefore fail until the working-tree situation is separately resolved; this is not a claim that remote main lost them. Other unrelated dirty files also remain outside this review.
- **Verification performed:** compared the selected major-page inventory, experience record, connected-experience record, visual foundation and relevant batch review documents; checked the remote tree for the 17 locally absent PNGs. Link and navigation checks for this new review are run during publication. This is not a visual inspection of every image during this review, an exhaustive cross-vault trace, usability study, accessibility audit or executed acceptance test.
- **Open assurance:** current palette roles, source fonts, consent/security/authorization, human reviewer capacity, device/responsive behaviour, recovery and real data boundaries all need subsequent independent verification. The Founder’s concept for the Drive 3D logo remains reference only; its large OBJ geometry and animation were not inspected. No implementation, deployment, database operation or release is authorised by this document.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Mapped selected major destination groups to approved static references, recorded cross-context handoffs, prioritised open decisions, flagged image defects and documented pre-existing local image deletions. | Founder requested an end-to-end coverage and handoff review. This document is a draft for discussion, not approval of completeness, policy, build or release. |
| Credit-calendar scope correction | Corrected the shorthand to identify the specific D-604 case and D-646's formal-removal anniversary, rather than implying a general rule for all credit. | Source clarification only; D-647 remains in force. |
