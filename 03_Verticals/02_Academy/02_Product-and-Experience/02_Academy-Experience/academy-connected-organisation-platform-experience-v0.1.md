---
title: "Academy — Connected Learner, Organisation and Platform Experience"
type: vertical-kb
status: draft
version: v0.1
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-frontend-major-pages-and-persona-navigation-v0.1]]", "[[quintuple-experience-first-iteration-method-v0.1]]", "[[quintuple-visual-foundation-batch-review-v0.1]]", "[[academy-experience-organisation-verification-v1.0]]", "[[academy-experience-organisation-seats-invitations-v1.0]]", "[[academy-experience-sponsored-learner-reporting-v1.0]]"]
tags: [academy, organisation, b2b, platform, experience, reuse, draft]
---

# Connected learner, organisation and platform experience

> **Founder-approved discussion direction:** design the Academy organisation experience first, then the connected Quintuple platform experience, considering potential Campus and MindFleet reuse throughout; onboarding design remains last. The Founder also agreed to the proposed starting palette treatment and the view families in §5 for a batch review, and approved the [[academy-b2b-organisation-batch-review-v0.1|eight resulting studies]] as static visual references. This is a paraphrase of the discussed intent, not verbatim speech, an amendment to locked authorities, a technical architecture, permission to build or a release decision. Documented image defects and operational boundaries remain separate.

## 1. One connected experience, different responsibilities

The Founder describes B2C as the learning experience, B2B as the organisation managing its learners with Quintuple, and the platform as how Quintuple manages both. The objective is a coherent, reusable, scalable foundation rather than repeatedly recreating separate experiences. 'Self-sufficient' is the operational aspiration to support well-governed, scalable work; it is not a claim that a live system or autonomous operation exists or that every decision can be automated.

| Context | Illustrative purpose | Relationship to other contexts |
|---|---|---|
| Direct or sponsored learner | Discover and learn, practise, seek permitted help and see own factual results. | Reuse the Academy learner experience where applicable; sponsored learners remain in their own authorised organisation account. |
| Organisation representative | Set up the organisation, obtain eligible entitlements, invite and support learners and see permitted reporting. | Additional role-scoped workspace alongside, not instead of, the sponsored learner experience. |
| Quintuple platform role | Review and operate relevant organisations, access, support, programme and governance work. | Shares connected facts and handoffs where authorised; Founder, Super Admin, Operations Admin, assigned faculty and auditor are not interchangeable. |

Existing approved static learner references provide a substantial visual starting point, **not exhaustive B2C completion**. Email verification/recovery detail, full checkout and renewal, additional states, responsive and accessible behaviour, functionality and onboarding remain open. Onboarding follows login as previously directed but is designed last.

## 2. Operational journey — illustrative handoffs

| Journey moment | Organisation / learner perspective | Quintuple perspective and boundary |
|---|---|---|
| Establish | Representative registers, verifies email and submits organisation/authority information. | Appropriately authorised reviewer assesses submitted evidence and reports the actual status; registration or a timeout does not verify the organisation. |
| Obtain access | Verified representative selects permissible programme entitlements and seats or seeks a quote. | Review applicable terms, verification and verified payment evidence. For a new request up to 25 learners use the standard-rate route; above 25 use a quote. No prices or guaranteed discounts are implied. |
| Invite | Authorised representative reserves an available seat and issues an invitation; invited person follows the approved sponsored-account entry path. | Track factual issue, acceptance, expiry or cancellation and recheck authorisation and capacity. Invitation is not acceptance; current inventory specifies 168 elapsed hours from issue/queue. Exact presentation and acceptance/expiry races require further design. |
| Learn | Sponsored learner uses the relevant shared learning design with programme and entitlement checks. | Quintuple operates the service under separate role and persona authority; sponsored and direct accounts and histories do not merge. FDE beyond preview requires verified full AG completion and other applicable checks. |
| Support and report | Organisation sees permitted scoped invitation, enrolment, progress and relevant outcome statuses, not default private Tutor chats, raw answers or faculty notes. | Support and sensitive-access requests need their own authority and applicable learner approval/exception; a ticket does not grant access. |
| Change or leave | Organisation distinguishes suspension from formal programme removal and follows the actual authorised next step. | Suspension alone is not credit. Applicable programme-specific credit requires approved calculation; affected time-limited redemption remains on hold until expiry-at-commit is enforceable. An earned certificate's independent retention needs an appropriate mechanism, not automatic release of all records. |
| Nominate | An authorised organisation may nominate an eligible candidate and see permitted high-level pathway status. | Quintuple makes applicable selection; nomination, qualification and assignment are distinct, and authorised humans retain their decision roles. |

This is a discussion map, not an exhaustive order, permission matrix, implemented workflow, service-level promise or new policy. See [[academy-experience-organisation-verification-v1.0|verification]], [[academy-experience-organisation-seats-invitations-v1.0|seats and invitations]], [[academy-experience-sponsored-learner-reporting-v1.0|sponsored reporting]], [[academy-experience-faculty-qualification-work-v1.0|faculty qualification]], [[academy-credit-redemption-capability-hold-decision-v1.0|credit redemption hold]] and the approved [[academy-frontend-major-pages-and-persona-navigation-v0.1|major-page inventory]] for source boundaries.

## 3. Reuse with independent controls

- **Shared visual foundation:** persona-led home and direct task navigation, typography, semantic theme roles, backdrops, accessible controls, cards, tables and truthful status/empty/error patterns. Generated PNGs are static references, not recolourable production assets.
- **Reusable experience patterns:** account context, invitations, learning, support, reporting and work queues may be adapted to different users, not assumed to have identical data or capabilities.
- **Context-specific rules:** each request is checked for active identity, account, role, relationship, purpose, scope, policy, entitlement and conditions, and each persona read/advice/handoff/action has its own applicable checks. Account, user and persona access are distinct. A choice of persona or theme is not an access grant.
- Keep direct and each organisation's accounts, emails, records and permissions separate under current sources; do not infer cross-account history transfer. Default reporting excludes private Tutor chats, raw answers and faculty notes. Appropriate human decisions and independently enforced safeguards remain, without requiring manual approval of every routine response.
- One accessible direct route must remain available without dependence on chat, animation or 3D. The Founder’s broader persona audience direction needs controlled reconciliation with the locked charters; it does not silently grant rights.

## 4. Theme and product-family direction

The Founder approved the discussed **starting direction**, not a final rendered theme or the six draft foundation studies:

- Direct learner: primary green `#243518`, cream `#F6E4CD`, vermilion `#EB4418`.
- Organisation and sponsored context: secondary plum `#3D1219`, rice `#F7E9D7`, matcha `#95CA41`; preserve a calm, readable learning surface and the same learner patterns where applicable.
- Quintuple platform: distinguishable restrained use of the existing palettes; no third palette is selected. The exact combination and role-specific visual design remain open.

A future theme selector could change the visual treatment of shared layouts, backdrops and accents. Which users can choose themes, available overrides, persistence, permitted custom accents and exact behaviour remain open. The current [[foundation-theme-explorer-source-v0.1|theme specimen]] demonstrates a local design idea, not a production selector. Active account and organisation should be named in text; colour alone cannot communicate context or authorisation. Verify actual text, control, focus and non-text contrast and responsive states. Matcha on rice and vermilion on cream are not suitable for normal text without further treatment; see [[quintuple-visual-foundation-batch-review-v0.1|foundation review]] for the measured approximations and limitations. Final editable assets and infrastructure/package decisions are a separate future discussion.

Academy B2B may inform reusable organisation patterns for **Campus**, while Campus remains a distinct educational product direction whose structures and requirements require separate discovery. Quintuple operational patterns may inform **MindFleet** without defining that platform in full. [[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|The brand hierarchy decision]] distinguishes QUINT, MindFleet and Nex and does not establish deployed cross-product architecture, shared data access or a new commercial offering. The current QUINT vault/method mental model is described in the [[quintuple-experience-first-iteration-method-v0.1|experience-first method]].

## 5. Proposed B2B visual batch for discussion

The approved destination inventory B01–B08 is a **coverage checklist**, not a required eight-page flow. The Founder agreed these representative desktop view families for a combined review and approved the resulting [[academy-b2b-organisation-batch-review-v0.1|eight studies]] as static visual references; each illustrates a specific state, not all states or a live service. The review preserves known defects and operational boundaries. The Founder then requested all ten [[academy-platform-operations-batch-review-v0.1|connected platform studies]] together and approved them as static visual references; they are not a complete operational interface, and their known defects and authority boundaries remain separate.

| ID | Proposed view | Representative state and connected handoff |
|---|---|---|
| B01 | Organisation verification | Submitted / under review; clear factual next step and separation of verified email from organisation and representative authority. Quintuple reviewer sees the corresponding work in the later platform experience. |
| B02 | Organisation persona home | Verified example organisation with role-scoped next actions, navigation and visible relevant personas. Actual statuses and metrics are illustrative; no assumption all personas can act. |
| B03 | Programme entitlements and seat request | Authorised representative considers programme and seat needs; explain standard or quote route without inventing prices or implying payment. |
| B04 | Seats and invitations | Available, reserved and allocated seats and a sample pending invitation; issuance, delivery and acceptance remain separate facts. |
| B05 | Sponsored learners and reporting | Scoped progress overview and a permitted learner detail path; no private chats, raw answers or faculty notes. |
| B06 | Learner access change | Compare suspension and formal removal with a truthful pending credit review; affected time-limited redemption remains on hold. |
| B07 | Faculty nomination | Candidate nomination and review status; nomination does not select, qualify or appoint. |
| B08 | Organisation account and support | Organisation and representative information, permitted settings and an independently accessible help route; no assumed authority from a role selector. |

No single view establishes access, a real organisation, actual data, a final persona identity, commercial terms, support availability, legal compliance or functionality. Unknown, empty, denied, interrupted and accessible/responsive states need further design and tests. The Founder’s selection or approval of any later image is limited to the stated scope, not acceptance of generated copy defects or implementation.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Recorded the connected learner/organisation/platform mental model, shared patterns, illustrative handoffs and initial theme direction; proposed B01–B08 representative views for discussion. | Founder approved the discussed organisation-first, platform-next sequence and starting theme direction. At that time the screen families remained proposed; no visuals, implementation or release approved by this record. |
| Organisation batch for review | Linked eight generated B01–B08 representative studies and documented their defects and operational limits in a batch review. | Founder agreed the view families and requested generation; at that time visual studies awaited review, while implementation and release remained separate. |
| Organisation batch visual approval | Recorded approval of the eight unchanged visuals at static scope and linked their corrected `Approved/` locations in the review. | Founder approved the visual references; known defects, permission and implementation boundaries remain separate. |
| Platform operations visual batch | Linked ten connected platform studies and their documented role-specific handoffs and image defects. | Founder requested all ten for combined review; at that time visuals awaited review. Actual authority, functionality and release remained separate. |
| Platform operations batch visual approval | Recorded static approval of the unchanged X01–X10 images and linked their `Approved/` locations in the review. | Founder approved all ten as static visual references; documented defects, authority, functionality and release remain separate. |
