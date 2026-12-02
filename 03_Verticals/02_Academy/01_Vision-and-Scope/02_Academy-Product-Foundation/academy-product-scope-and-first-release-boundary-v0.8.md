---
title: "Quintuple Academy — Product Scope, First-Release Boundary and Glossary"
type: vertical-kb
status: locked
version: v0.8
supersedes: "https://github.com/quintt-mindfleet/quintt-vault/blob/60b60c9f323a93808ff62d018aeaf03b4fc5a596/03_Verticals/02_Academy/01_Vision-and-Scope/academy-product-scope-and-first-release-boundary-v0.7.md"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, pmopod, ethicspod]
related:
  - "[[academy-product-definition-and-vision-v0.2]]"
  - "[[academy-pmo-master-index-v0.1]]"
  - "[[academy-authorization-architecture-v1.3]]"
  - "[[academy-learning-experience-architecture-v1.2]]"
  - "[[academy-tutor-architecture-v1.2]]"
  - "[[academy-programme-and-content-architecture-v1.3]]"
  - "[[academy-assessment-and-certification-architecture-v1.2]]"
  - "[[academy-tutor-scripts-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/01_Vision-and-Scope/academy-product-scope-and-first-release-boundary-v0.8.md"
tags: [academy, product-scope, first-release, glossary, approved]
---

# Quintuple Academy — Product Scope, First-Release Boundary and Glossary

> **D-549 controlled amendment:** Invitation acceptance is valid before the 168-hour expiry and expired at/after it; programme years use the approved anniversary rule; eligible unused programme credit expires at the removed learner’s original same-programme expiry; Founder or Platform Super Admin may approve a special programme-access extension individually. Details, limitations and unresolved cases: [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549]]. [[academy-founder-solo-stage-review-timing-decision-v1.0|D-550]] governs optional external-review timing without waiving mandatory obligations or substantive safeguards.

> **D-547 controlled clarification:** invitation expiry is exactly 168 elapsed hours after Academy issue/queue, not confirmed delivery. D-549 selects before-expiry validity; event evidence, race handling and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] governs; no test or build is authorised.

> **D-546 controlled clarification:** In direct or sponsored AG + FDE bundles, FDE validity begins when the eligible learner deliberately initiates FDE. First paid-activity access alone was not selected as the trigger. Interaction, evidence and exact clock details remain open; [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over older conflicting wording. No build or test is authorised.

> **D-541 controlled clock update.** Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The seven-day invitation period begins when Academy issues/queues the invitation, not at confirmed delivery. Earlier clock statements in predecessor documents are historical. Details and separate gates: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]].


> **Founder-approved and locked.** This v0.2 incorporates the [[academy-first-release-persona-scope-amendment-proposal-v0.1|Founder-approved first-release persona scope amendment]]; v0.1 is preserved in [[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23|the archive]]. This consolidates decisions made in product-scope discussions and distinguishes intended first-release capabilities from open details. It does not certify implementation, approve pricing, amend locked architecture or programme content, or authorise development, database operations, deployment or learner release. Detailed requirements, design, acceptance criteria and release gates remain to be authored and approved.

## 1. Purpose and authority

The approved [[academy-product-definition-and-vision-v0.2|Product Definition and Vision]] states why Academy exists: develop how people think and act, not just what they know. This document describes **what the product is intended to cover** and the boundary for its first production release.

Academy has an existing launched MVP, but the Founder has selected **fresh product development** rather than repair of its existing repositories. Prior audits remain historical lessons; no existing product feature is assumed suitable or production-ready. Complete Academy vault authoring and capture requirements before starting development. When later authorised, work across infra, API, tutor, platform and frontend is local-first; no product remote push or deployment before local tests and applicable prerequisites are cleared and the relevant action is authorised.

Approved architectures and programme documents remain in force. Authorization §5 records the approved multi-entitlement learner-seat and programme-specific credit direction. The approved AG FQP sources require verified full AG completion, including formal requirements, before AG FQP study; certificate issuance may follow verified completion. Commercial valuation, implementation, verification and operational arrangements remain open.

## 2. Product scope and first-release summary

| Area | Intended first-release scope | Outstanding detail / boundary |
|---|---|---|
| Learners and accounts | B2C individuals and B2B organisation-sponsored learners, with separate accounts and emails. | Account recovery, lifecycle and operational identity checks need design. |
| Programmes | AG and FDE together, with their learning, practice, assessment and qualification journeys. | Verified AG completion gates FDE study beyond the free preview; verification process, production sequencing and exact implementation need definition. |
| Faculty qualification | AG and FDE FQP access and qualification workflows, including applicable selection, supervised demonstration and human decision. | Candidate access, safe real-learner involvement, reviewer capacity and role-specific assignment are separate release gates. |
| Learning experience | English authoritative written lessons and prepared English audio, integrated practice, paid text tutor and all approved FDE industry scenario packs. | Provider checks, audio production and listening tests remain open; no audio is implied to exist. |
| B2B | Self-registration, organisation verification, programme entitlements, seat purchase/quote, invitations, authorised reporting and nominated-faculty pathway. | Bundled-seat credit implementation, verification and commercial workflows need detailed specification and approval. |
| Governance and operations | Authorised human decisions, scoped access, privacy, support, audit, accessibility, provider checks, incident and release processes. | Retention, legal review, security, actual recovery design and operational evidence remain open. |
| Device and availability | Online initially; AG learning and FDE written learning on supported mobile and desktop; FDE application-building, testing and related work require desktop or laptop. | Browser/device support and accessibility acceptance tests remain to be defined. |

**First-release persona scope:** Lumitor (Lumi), the paid programme Tutor; Orbitor (Orbi), a distinct AI Support persona for routine Academy questions; Prismor (Pris), an advisory Ethics persona for defined governance consultations and authorised audits; and Nexor (Nex), the Masterpod persona capability for preparing denied persona requests for Founder review. These are distinct AI identities with purpose- and task-limited authority, human oversight, independently enforced permissions and traceable interactions. Exact functions, implementation and release evidence require approved detailed requirements and testing. Names and short forms are recorded in [[academy-persona-naming-rationale-and-guidelines-v1.0|Persona Naming Guidelines]]; brand and availability checks remain open.

This is the Founder-approved release boundary and direction—not proof all scope is already implemented, an approved schedule or a promise of learner outcomes.

## 3. Learners, accounts and organisation setup

### 3.1 Identity boundaries

- **B2C:** a person registers directly and verifies their email. **B2B:** an organisation self-registers and a sponsored learner uses a separate account and different email from any personal B2C account.
- Personal B2C records are not transferred to the organisation account or exposed to the sponsor. Organisation access is limited to its authorised scope; no access to another organisation's or a personal account follows from sponsorship.
- Email verification is required before viewing Academy and programme/product information or beginning free lessons. Personal email verification is distinct from Quintuple's verification of an organisation.
- An organisation can explore the free experience before organisation verification; organisation paid actions and user invitations require verification. Quintuple verifies the organisation and the registrant's authority using appropriate evidence; registration details, PAN and GST may be relevant where applicable, but are not assumed mandatory for every organisation.
- The Founder selected a **24-working-hour verification timeline**, beginning when required information is submitted. Use a published Quintuple working calendar; its hours, holidays, handling of missing information and clock pauses are open. Notify the organisation if information is missing or review is pending; no automatic approval by timeout. The timeline is not yet operationally validated.
- Account correction or deletion begins with a request to Quintuple. Identity, applicable retention and sponsored-record boundaries are reviewed before action. Rights, retention and response rules require appropriate privacy/legal review.

## 4. Free access and learning entitlements

### 4.1 Free experience

Email-verified B2C users and organisation representatives can view Academy, programme and product information, including how Academy works and its features. The first **two AG lessons and two FDE lessons** are available in text and prepared English audio. **No AI tutor access is included in this free experience.** Free users can raise a support request to Quintuple without tutor access.

Email-verified free users may use Orbi for routine Academy support subject to an AI-support daily usage limit. The first two AG and two FDE lessons remain free in text and prepared English audio **without teaching Tutor access**. Orbi must not use Lumi or otherwise provide teaching as a workaround for the Tutor entitlement. Free users can request human support, including when the AI-support limit is reached; explain the limit and offer an appropriate support-request route. The exact limit, counting, reset, notice, fair operation, urgent handling and capacity remain open; no paid extra credits, premium subscription or new charge is approved. The email-verification requirements in §3.1 remain in force; public classification does not waive them.

A learner can purchase without completing the free lessons. Free-lesson progress carries forward to paid learning **within the same account and programme version**. This does not transfer records between B2C and B2B accounts.

### 4.2 Paid access and bundles

- AG may be purchased separately. The **learner bundle** contains AG + FDE; FDE learner access is not sold separately, for both B2C and B2B. The first two FDE lessons remain available in the free written and prepared-audio preview before AG completion, without teaching Tutor and subject to applicable free-access rules. Before FDE learner study beyond that preview, verified completion of all Quintuple AG programme requirements, including applicable formal assessment and completion requirements, is required. The AG certificate need not have been issued once full completion is verified. No external-credential or prior-learning substitute is approved for now. Verification evidence, process and handling of unclear records remain to be defined.
- Paid access lasts **one year per programme** under D-541: Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently.
- Access to paid content and tutor ends on expiry; an earned completion certificate remains independently accessible under the applicable rules. Renewal or re-enrolment is selected by the learner or authorised organisation user, not automatically charged. Renewal terms, prices, reminders and progress treatment remain open.
- Saved place and relevant progress can be resumed across supported devices within the same account. Learners remain on the enrolled programme version unless an approved transition is arranged. Necessary approved corrections may be made with a change record and appropriate notice; detailed fairness and transition rules remain open.

## 5. B2B seats, quotes and invitations

### 5.1 Purchase and programme entitlements

The price of a learner seat depends on its programme entitlements. One learner seat can carry AG alone or multiple entitlements such as AG + FDE. For a **new purchase request**, count learner seats, not the number of entitlements: 15 learners each taking AG and FDE count as 15 seats for the threshold.

| New request by a verified organisation | Purchase condition |
|---|---|
| Up to and including 25 learner seats | Standard rates through Razorpay. |
| More than 25 learner seats | Request a customised Quintuple quote; a quote does not guarantee a discount. |

Past purchases do not aggregate to make a smaller new request eligible for a quote: 20 existing seats plus 10 new seats is a 10-seat request; 20 existing plus 30 new is a 30-seat request. For a custom quote, an authorised organisation user reviews and accepts it; by default Quintuple manually verifies invoice-basis payment receipt before approving invitations. Credit terms, exceptional arrangements, payment workflow and actual prices are not decided here.

### 5.2 Invitation and removal

One invitation can reserve one learner seat with the selected programme entitlements. Its **168-hour** clock begins when Academy issues/queues it, not confirmed email delivery; cancellation or expiry before acceptance releases the reservation. Acceptance is valid before the expiry instant and expired at or after it; notification and resend mechanics remain open (D-549). The learner accepts under the separate B2B account/email boundary.

Temporary suspension is distinct from formal removal and does not itself trigger credit calculation. Define authorised roles, notice and restoration separately. On formal removal, the approved authorization architecture's programme-weighted credit direction remains relevant: up to 20% completed paid-content progress returns one full seat credit; more than 20% through 50% returns half; more than 50% returns none; two half credits for the same programme combine. Authorization §5 records the approved multi-entitlement learner-seat and programme-specific credit direction; accounting implementation remains open. The Founder selected assessment of an AG entitlement separately when AG alone is removed, while FDE remains active; valuation and implementation remain open. No partial completion by itself earns a certificate.

## 6. Faculty bundles and qualification

Quintuple owns current AG and FDE curricula and controls faculty and assessor qualification and assignment. An organisation cannot appoint a Quintuple assessor. An authorised organisation user may **nominate** experienced staff; after Quintuple accepts the nomination for the relevant selection/FQP pathway, complimentary access covers AG, FDE and both FQPs. Access, nomination, role qualification and assignment are separate decisions.

Complimentary faculty allowance is based on the organisation's **total eligible paid learner seats**, including unassigned seats. Complimentary faculty seats do not themselves count as paid learner seats.

| Eligible paid learner seats | Complimentary faculty seats |
|---:|---:|
| Below 10 | 0 |
| 10–24 | 1 |
| 25–49 | 2 |
| 50–74 | 3 |
| 75–99 | 4 |
| 100–124 | 5 |
| Subsequent 25-seat boundaries | One additional faculty seat at each boundary. |

If the eligible-seat count decreases, Quintuple reviews before changing faculty access; reduction notice, active assignments, expiry and eligibility lifecycle remain to be designed.

For self-funded faculty applicants, offer an AG + AG FQP bundle and consider a suitable AG FQP-only route for someone who has completed AG. Quintuple may provisionally accept a candidate to buy the bundle before AG completion; **AG FQP study unlocks only after full AG programme completion, including formal requirements**. Confirm pathway eligibility and any claimed experience category before self-funded payment. Regular applicants may receive a discounted bundle rate; a verified certified or practising teacher with **7+ years of teaching experience**, regardless of teaching discipline, may receive a higher discount. Suitable evidence is reviewed by Quintuple, not restricted to one prescribed certificate. The Founder's example prices and percentages are illustrations only—not approved amounts, guaranteed discounts or automatic entitlements.

For FDE FQP, experienced technical entrants can apply through the approved questionnaire and fictional practical pre-check without completing or purchasing FDE. Quintuple may recommend completing FDE but does not require it for that route. Teaching experience or a discount does not replace the relevant technical selection or FQP qualification rules. Candidate selection, fictional preparation, supervised real-learner demonstration where required, independent human decision, qualification and later assignment remain distinct.

The approved AG FQP sources require verified full AG completion, including formal requirements, before AG FQP study; certificate issuance may follow verified completion. Verification evidence, authority and operational arrangements remain to be specified.

## 7. Programme and tutor experience

- Programmes follow the approved learning sequence. Personalisation offers alternative explanations, analogies, examples and context without silently changing curriculum. Learners may revisit and return to the learning objective.
- Prepared English audio is reusable recorded teaching, not a live tutor. The interactive tutor is text-based, clearly identified as AI and available to paid users under the programme rules. Review provider identity, terms, rights and processing before audio production or use; no audio is generated by this scope document.
- Approved lesson activities are integrated after relevant teaching. Formative practice supports retries, appropriate teaching-response patterns and feedback; it is not automatically formal assessment. Information-only blocks do not require evidence merely because they were read or heard.
- All approved FDE scenario packs are intended for first release. The learner's industry can inform a default suggestion, while the learner may choose freely. A scenario change is controlled, its consequences are explained before confirmation and work/evidence is not silently deleted.
- Learners can inspect and request correction or removal of applicable saved tutor context under governed rules. Saved memory, private conversations and formal assessment records are distinct; this does not promise unrestricted deletion of required evidence.
- First-release accessibility aims include readable text, keyboard navigation, screen-reader-friendly structure and written lesson content alongside audio. Detailed tests and accommodations need authoring; this is not a compliance claim.

## 8. Assessment, faculty operations and records

- The first release supports the approved AG and FDE Applied Project and asynchronous, recorded AI-conducted Professional Review. After disclosed prerequisites are met, a learner can start the review within an available assessment window. An explicitly assigned Quintuple-approved human assessor is assigned before formal evidence collection and makes the independent decision. No automatic AI certification or mandatory live application demo is implied.
- Scheduled AI-led Tutor-led Learning Sessions at designated milestones and assigned faculty review are distinct from ordinary private support and from the Professional Review. The learner receives advance disclosure where relevant evidence is reviewed or formally assessed. The amount of direct human interaction is deliberately open pending traction; approved faculty review and escalation responsibilities remain.
- Academy records the fictional FDE project ZIP and audit packet. Learner and reviewer use locally installed VS Code/OpenCode as directed; assigned faculty/assessors perform the OpenCode-assisted audit locally. At least one actual application run or test must be evidenced for the FDE certificate. Scores are advisory, with human judgment and unable-to-assess where applicable. Do not build an Academy coding agent.
- Learners may revise ZIP submissions before formal review; later corrections use an approved traceable process. Define version and evidence cutoff without removing challenge or reassessment rights.
- Provide scoped Academy work areas for assigned faculty and assessors, and in-Academy outcomes, feedback and a challenge/reassessment route under disclosed rules. Relevant conflicts of interest are disclosed to and reviewed by Quintuple; reassignment may be needed. No one assesses their own submission.
- An organisation can view authorised invitation, enrolment, progress, completed/pending modules, assessment/final outcome and certificate status for sponsored learners. Raw answers, ordinary private AI chats and faculty notes are **not shared by default**. A departing B2B learner retains an independently available earned completion certificate, not organisation learning records; the mechanism remains open.

## 9. Governance, support and operations

1. **Authority and privacy:** preserve default-deny, role, relationship, scope and assignment rules in [[academy-authorization-architecture-v1.3]]. Sensitive support access defaults to learner approval, minimum necessary purpose/scope, recording and removal when no longer needed; exceptional grounds and notifications require policy and review.
2. **Audit:** record significant governed events—access and role changes, entitlements, payment decisions, assessment assignment/outcome and approved sensitive access—without treating every private tutor conversation as general audit data. Define authorised access, minimisation and retention.
3. **Data and providers:** India is the target for learner-data storage and AI processing. A previously discussed US/EU exception is limited to fictional educational project processing, not learner records or review conversations. Verify provider, rights, terms, actual processing location and data handling before use. Legal and privacy obligations need qualified review.
4. **Support:** paid users may use the tutor for simpler support; Quintuple handles complex issues such as payment, access and AI errors. Free and paid users can raise an in-Academy support request, with email follow-up where appropriate. Response commitments and channels remain open.
5. **Policies and incidents:** define and review privacy and retention before release, including verification documents, support and assessment records. Maintain incident ownership, severity, actions and communications; notification obligations and timelines require applicable legal review.
6. **Legacy and recovery:** the Founder chose a backup of the previous system without testing or performing a restore. **An untested backup has unverified recoverability.** This decision does not establish the recovery approach for the new production database; clarify it before cutover. No backup or production action is authorised or claimed here.

### 9.1 Persona support, Ethics and Founder review

Orbi answers routine Academy support questions using approved policies and request-relevant authorised information. It may explain policy and help submit a human-support request when asked, subject to independent permissions, privacy and applicable learner approval. It does not automatically gain authority to change accounts or issue refunds. Paid learners retain the Tutor access already defined by scope and entitlement; define the division of routine support between Lumi and Orbi in detailed requirements without removing existing support capabilities. Free and paid users may request human support directly without exhausting AI steps. Provide confirmation and an appropriate status; set response windows only when operationally supportable. Human support is a release requirement, not a promise of immediate response. Staffing, availability, urgent cases, secure handoff, capacity and realistic communications must be specified and evidenced.

Pris provides advisory governance review for defined, authorised tasks, including consultation on sensitive or uncertain programme-metadata disclosures and purpose- and lesson-scoped audits initiated by an authorised human or an approved process. Pris may flag concerns, relevant authorised evidence and uncertainty to an authorised human. It does not enforce permissions, make binding legal or human decisions, self-grant access, automatically monitor private Tutor conversations, silently amend lessons or impose penalties. Independent platform controls decide and enforce permission.

Every denied persona request is routed through Nex/Masterpod for Founder decision. Nex prepares a minimised item; the Founder may approve the specific request, reject it or ask for more information. The request stays denied pending an authorised decision. Repeated automatic attempts for the same request may be grouped, but individual events are retained and unrelated requests remain distinct. Founder approval does not bypass learner approval, privacy, organisation boundaries, entitlement or separate current-context and execution checks. If the underlying user request is withdrawn, stop action based on it and mark the item; the denied request still goes for Founder review. Urgent matters may use an appropriate authorised human-support route without granting denied access. Exact consultation and audit triggers, initiation processes, denial definitions, queue capacity, priority, evidence, review turnaround, urgent support availability and failure recovery remain open. No automatic approval or fixed deadline is approved. A queue outage or unrecordable interaction must not silently bypass controls; any safe alternative requires separate approval and must preserve traceability and Founder review of every denial.

All four personas identify themselves as AI. Reading, advising, requesting and acting require separately scoped authority; each receiving persona is checked independently. Persona interactions have minimised, traceable events, with access and retention governed separately. The Founder has a designed kill-switch capability to pause a persona, a capability or all Academy personas; separately named people may be authorised to pause, while restart requires Founder approval. No persona can approve its own permissions or release evidence.

Before release, use mock or synthetic data wherever possible to test permitted and denied requests, cross-organisation boundaries, protected-assessment cases, interaction traceability and each kill-switch scope, including in-flight actions and recovery. Required failed safety or permission tests keep the affected capability unavailable until fixed, retested and approved through the release process. An authorised human reviews evidence; the Founder is the current-scope persona reviewer. Testing is evidence, not proof of complete safety. Operational release requires separate authorisation. Free Support allowance, the end-to-end queue, human-support capacity, provider terms, privacy and legal obligations, location verification, cost and safety controls, test evidence and incident/retention policies remain open release dependencies; none is demonstrated by this document.

## 10. Exclusions, later work and release boundary

| Not part of the first-release commitment in this document | Status / reason |
|---|---|
| Full Campus product, other institutional personas and Campus integration | Separate product and later work; potential reuse of Academy does not authorise Campus development. |
| Externally curated programme marketplace or external assessor appointment | Long-term possibility under Quintuple governance; ownership, review and authority remain undefined. |
| Regional-language scripts/audio and offline downloads | Later work; English text and prepared English audio are the first-release direction. |
| AI issuing qualifications or independently deciding formal outcomes | Excluded; assigned approved human assessment is required. |
| Academy-hosted FDE coding agent or mandatory live application demo | Excluded by current direction; use learner/reviewer local tooling and evidence. |
| Automatic inclusion of raw learner answers, private tutor chats or faculty notes in sponsor views | Excluded by default; privacy and assignment controls apply. |
| Final prices, discount percentages, refund, credit-term and renewal prices | Commercial decisions remain open; illustrative amounts are not approved. |
| Automatic curriculum redesign, unlimited vault access or model claims of learner mindset | Not authorised; support is governed and grounded in approved content. |

**Release approach:** use mock/synthetic users and data for UAT. If UAT succeeds and all applicable release gates are met, broad availability may be considered without requiring a named real-user pilot. UAT with synthetic data does not establish actual learner outcomes or prove the production environment is ready. Deployment and release require separate authorisation; the full criteria, assessment capacity, provider checks, security/privacy, audio, continuity and support evidence must be defined and reviewed first.

## 11. Glossary

| Term | Meaning in this document |
|---|---|
| **B2C / B2B** | Direct personal learner relationship / organisation-sponsored relationship; separate accounts and emails. |
| **Learner seat** | An organisation's purchased learner allocation that may carry one or multiple programme entitlements; programme-specific credit direction is recorded in Authorization §5; detailed accounting remains open. |
| **Programme entitlement** | Permission for an account to access a specified programme under its terms, scope and validity; not a role or a certificate. |
| **Faculty seat** | A complimentary access allowance for an eligible organisation-nominated candidate after Quintuple accepts the relevant pathway; not automatic appointment or assessor authority. |
| **Tutor-led Learning Session** | A designated, scheduled AI-led learning milestone whose relevant evidence is disclosed and reviewed by assigned faculty; distinct from ordinary private tutor support. |
| **Professional Review** | A disclosed asynchronous, recorded AI-conducted formal interaction reviewed by an assigned approved human assessor. |
| **FQP** | Faculty Qualification Programme: learning, selection and role-specific supervised qualification leading to a Quintuple human decision, separate from later assignment. |
| **Formative practice** | Learning-oriented activity and feedback; not formal assessment unless separately designated under disclosed rules. |
| **Free access** | Email-verified information and two lessons per programme in text and prepared audio, without AI tutor access. |
| **Synthetic UAT** | Acceptance testing using mock users and data; useful for flows but not evidence of real-learner outcomes. |

## 12. Open decisions and next authoring

Before development, specify implementation of the approved bundled-seat and AG FQP directions; define verification evidence and working calendar, business/account lifecycle, eligibility and credit accounting, activation/renewal, assessment operation and accessibility tests. Finalise provider and audio approvals, legal/privacy/retention, release and incident gates, realistic capacity and recovery/rollback design. Clarify whether the Founder's no-restore-test direction for the previous-system backup also applies to the **new production database**. Record actual commercial terms separately; do not import illustrative numbers.

The next authoring layers are product and experience, governance, architecture and ADR reconciliation, specifications, data and contracts, build and operations—under the [[academy-pmo-master-index-v0.1|PMO master index]] and with Founder review at each appropriate boundary.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Consolidated Founder scope decisions, exclusions, first-release boundary, known conflicts and glossary as a draft for review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the scope; locked without resolving the explicitly open decisions or amending other locked authorities. |
| v0.2 | 2026-11-23 | Incorporated Founder-approved first-release persona scope amendment; preserved v0.1 and retained individual locked-source reconciliation and operational gates. |
| v0.3 | 2026-11-23 | Incorporated Founder-approved AG completion before FDE study beyond the free preview; prior version preserved, verification implementation remains open. |
| v0.4 | 2026-11-23 | Incorporated Founder-approved historical-status corrections for existing seat-credit and AG FQP decisions; substantive rules and open implementation preserved. |
| v0.5 | 2026-11-23 | D-541 controlled programme/invitation clock clarification at stated scope; predecessor preserved. Access, review, test and release gates remain separate. |
| v0.6 | 2026-11-23 | Apply D-546 deliberate FDE start clarification; preserve predecessor and independent design and review gates. |
| v0.7 | 2026-11-23 | Apply D-547 elapsed invitation duration at stated scope; preserve predecessor and independent review gates. |
| v0.8 | 2026-11-23 | Apply Founder D-549 rules and D-550 review-timing scope; preserve predecessor, unresolved details and applicable safeguards. |
| Consolidation | Founder direction | Kept this current file; removed redundant revision files and repaired Academy links. Approved wording and scope are unchanged. Historical exact text: [v0.5 historical snapshot](https://github.com/quintt-mindfleet/quintt-vault/blob/60b60c9f323a93808ff62d018aeaf03b4fc5a596/03_Verticals/02_Academy/01_Vision-and-Scope/academy-product-scope-and-first-release-boundary-v0.5.md), [v0.6 historical snapshot](https://github.com/quintt-mindfleet/quintt-vault/blob/60b60c9f323a93808ff62d018aeaf03b4fc5a596/03_Verticals/02_Academy/01_Vision-and-Scope/academy-product-scope-and-first-release-boundary-v0.6.md), [v0.7 historical snapshot](https://github.com/quintt-mindfleet/quintt-vault/blob/60b60c9f323a93808ff62d018aeaf03b4fc5a596/03_Verticals/02_Academy/01_Vision-and-Scope/academy-product-scope-and-first-release-boundary-v0.7.md). Prior source references retain their cited version in link labels; this file may include later amendments. |
