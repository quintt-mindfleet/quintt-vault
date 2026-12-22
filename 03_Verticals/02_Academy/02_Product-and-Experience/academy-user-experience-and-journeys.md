---
title: "Quintuple Academy — User Experience and Journeys"
type: vertical-kb
status: locked
version: v0.6
supersedes: "https://github.com/quintt-mindfleet/quintt-vault/blob/60b60c9f323a93808ff62d018aeaf03b4fc5a596/03_Verticals/02_Academy/02_Product-and-Experience/academy-user-experience-and-journeys-v0.4.md"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, chropod, ctopod, ethicspod, pmopod]
related:
  - "[[academy-product-definition-and-vision]]"
  - "[[academy-product-scope-and-first-release-boundary|academy-product-scope-and-first-release-boundary-v0.5 (current file; historical reference v0.5)]]"
  - "[[academy-learning-experience-architecture]]"
  - "[[academy-authorization-architecture]]"
  - "[[academy-assessment-and-certification-architecture]]"
  - "[[academy-tutor-architecture]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/academy-user-experience-and-journeys.md"
tags: [academy, user-experience, journeys, onboarding, approved]
---

# Quintuple Academy — User Experience and Journeys

> **D-556 pre-product experience:** [[academy-pre-product-experience-and-quint-oversight-decision|Founder-approved AI-native experience and QUINT oversight direction]] supplements this experience source. Personas remain independently governed, QUINT is not a human approver, existing access and Founder denial-review rules remain, and detailed UI, agent design, implementation and release remain open.

> **D-541 controlled clock update.** Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The seven-day invitation period begins when Academy issues/queues the invitation, not at confirmed delivery. Earlier clock statements in predecessor documents are historical. Details and separate gates: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]].


> **Founder-approved and locked.** This document consolidates experience directions; it is not a screen design, completed specification, implementation, legal opinion or release approval. The [[academy-product-scope-and-first-release-boundary|approved scope (current file; historical reference v0.5)]] and locked architecture and programme authorities remain in force. Open matters are not decided by examples in this document.

## 1. Experience principles and boundaries

Academy helps learners develop understanding and the capability to act, using approved programmes, governed AI support, practice and accountable human faculty. Experiences should be clear, personalised, accessible and honest about what users can do and what happens next. Personalisation changes support within the approved curriculum; it does not silently reorder learning, override eligibility or claim to diagnose a person. AI is identified as AI and does not independently certify.

Experiences are role- and relationship-scoped. B2C and B2B accounts and emails remain separate, with no personal-record transfer. A user with several authorised roles sees clearly separated role-specific areas, with actions and information limited to the active authorised context. Neither a navigation choice nor nomination grants a role or permission.

## 2. Onboarding: an ongoing requirement

**Direction:** after sign-up, every user is taken to an appropriate onboarding wizard. It includes a short guided introduction and is intended as a sophisticated, purposeful funnel: understand relevant user needs, guide them toward suitable eligible options and support meaningful personalisation. After sign-in, the appropriate personalised home helps the user continue. The precise relationship between repeat sign-in, incomplete onboarding and returning users remains to be specified.

**Do not finalise the wizard prematurely.** Requirements continue throughout Academy authoring. After the wider requirements are captured, determine for each user and role:

- What information is genuinely needed, its purpose and how it informs recommendations or the experience.
- Whether each item is required, optional or not collected, and when it is requested; no fields or completion rules are approved by this document.
- Which information the user can see, correct or revise, and when Quintuple must review a change—for example, where identity, verification or records are affected.
- Applicable privacy, retention, accessibility and explanation of use, and what happens if onboarding is interrupted or resumed.
- How each path interacts with invitation acceptance, account/email verification and organisation verification. Email verification remains necessary for Academy and programme information and free lessons; organisation verification remains required for organisation paid actions and invitations. The detailed order is open.

A recommendation should give a concise understandable reason based on relevant supplied information or progress and let the user explore other eligible options. It is guidance, not a guaranteed outcome, eligibility override or automatic change to programme order. The onboarding design must respect the locked [[academy-learning-experience-architecture|learning experience architecture]] and applicable privacy rules.

## 3. Direct learner journey

1. **Register and verify:** a B2C user signs up and verifies email under the applicable process. Onboarding and verification ordering remain open; do not grant information or lesson access before required email verification.
2. **Onboard and discover:** the wizard offers a guided introduction and appropriate recommendations. The learner can explore eligible programmes and free access without implied guarantees.
3. **Personalised home:** after sign-in, show current programmes, the place to continue, important actions, programme discovery and support appropriate to the account's actual permissions and status. Define incomplete-onboarding behaviour later.
4. **Free experience:** view Academy and programme information and the first two lessons each of AG and FDE in text and prepared English audio; no AI tutor. Support requests remain available. The two free FDE lessons may be viewed before AG completion. Purchase does not require completion of the preview.
5. **Purchase and enrol:** AG may be bought separately; FDE learner access requires the AG + FDE bundle. Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. Free progress carries forward only within the same account and programme version. Prices and exact payment steps remain open.
6. **Learn and practise:** The first two FDE lessons remain available in the free written and prepared-audio preview before AG completion, without teaching Tutor and subject to applicable free-access rules. Before FDE learner study beyond that preview, verified completion of all Quintuple AG programme requirements, including applicable formal assessment and completion requirements, is required. The AG certificate need not have been issued once full completion is verified. No external-credential or prior-learning substitute is approved for now. Verification evidence, process and handling of unclear records remain to be defined. See §5. Resume relevant place and progress across supported devices in the same account. Online access is the first-release direction; AG learning and FDE written learning support mobile and desktop, while FDE application-building, testing and related work require desktop/laptop.
7. **Assessment and outcome:** see §6. Earned certificates remain independently accessible after paid content and tutor access expire, under applicable rules. The expiry view shows status and an available elective renewal route; renewal is not automatic and its price, duration and prior-progress terms are open.

If payment succeeds but access does not activate as expected, show the payment status known to Academy, offer support and have Quintuple investigate before correcting access. Do not ask a user to pay again merely because access is delayed. Reconciliation, evidence and exceptions need design.

## 4. Organisation and sponsored learner journeys

### 4.1 Organisation representative

1. **Register and onboard:** the organisation self-registers, and the representative completes the relevant path. Email-verified free exploration is available before organisation verification; verification of the organisation and representative's authority by Quintuple is needed before organisation paid actions or invitations.
2. **Understand verification:** show clear status and next action, such as information needed, under review, further information requested or verified. The 24-working-hour Founder-directed timeline begins when required information is submitted, using a published working calendar still to be defined. Notify if delayed or more information is needed; a timeout does not approve verification.
3. **Organisation home:** show verification status, appropriate next actions, seats, invitations and authorised sponsored-learner progress within the representative's role. The home can also show the faculty allowance, nominations and high-level pathway status subject to permissions and privacy.
4. **Request seats:** each new request up to 25 learner seats uses standard Razorpay rates; above 25 requests a custom quote. Count learners, not programme entitlements, and do not aggregate prior purchases for the threshold. Actual prices are undecided. For a quote, an authorised organisation user accepts; by default Quintuple manually verifies invoice payment receipt before approving invitations.
5. **Invite learners:** after verification and applicable payment/approval conditions, guide an authorised representative through entitlement selection and learner details. Show reservation, status and seven-day expiry from Academy issue/queue, not confirmed delivery. One invitation may reserve one learner seat with AG and FDE entitlements; cancellation or expiry before acceptance releases the reservation. Exact fields, bulk handling, resend mechanics and bundled-seat credit accounting remain open.
6. **Manage and review:** authorised users see sponsored invitation, enrolment, progress, module completion, assessment/final outcome and certificate status—not raw answers, private AI chats or faculty notes by default. Temporary suspension is separate from removal and does not alone trigger credits. Removal and programme-specific credit direction follow Authorization §5; role permissions and credit-accounting implementation require specification.

### 4.2 Sponsored learner

The learner opens the invitation, creates or accesses the appropriate **separate B2B account**, and completes relevant onboarding. Detailed ordering of email verification, acceptance and onboarding remains open. An expired invitation produces a clear message directing the learner to the organisation representative; it cannot be accepted after its approved seven-day expiry. The process for a new invitation and reservation remains to be specified.

The learner's programme access, learning and assessment follow the applicable paid programme rules, with the sponsored AG validity clock beginning on invitation acceptance and FDE validity beginning when the learner starts FDE. A departing learner retains independently accessible earned completion certificates under applicable rules; the mechanism remains open. Personal B2C learning records are not transferred.

## 5. Learning and support experience

A coherent lesson experience brings together the approved written teaching, prepared audio, relevant activities and, for paid access, the text AI tutor. It need not mean every element occupies one screen; accessibility, device behaviour and programme-specific rules need design. Free lessons have text and audio but no AI tutor. Written content is authoritative, and audio production/provider approvals remain separate.

A common experience pattern is **purpose → teaching → relevant practice and understanding check → continue or revisit**. Formative activities permit learning and retry under approved programme rules; practice is not automatically formal assessment. Show lesson and module status, completed activities and upcoming requirements. Formal assessment and certificate status are visibly distinct: a progress percentage or content exposure alone does not establish capability or qualification.

The tutor can provide approved alternative explanations, analogies, examples and relevant practice. When it cannot resolve an issue it says so honestly and offers an appropriate next step: another explanation, approved practice, Quintuple support or faculty escalation. A faculty-help route explains what will be shared and what happens next. Ordinary private tutor conversations are not automatically sent to faculty or sponsors.

Scheduled AI-led **Tutor-led Learning Sessions** at defined milestones are distinct from ordinary private support and formal Professional Review. Learners are told in advance that relevant session evidence is reviewed by assigned faculty and, where designated, if it is formal assessment evidence. A later human review is not a live human conversation. Session milestones, scheduling and response times remain open.

All approved FDE industry scenario packs are intended for first release. An industry may suggest a default but the learner can choose freely. Explain consequences before a controlled scenario change and preserve existing progress and evidence. The exact process is open. Learners may inspect and request correction or removal of applicable saved tutor context under governed rules; memory, conversations and formal evidence are distinct.

Users can submit support requests in Academy and see their request status, with email follow-up where appropriate. Quintuple handles complex access, payment and AI errors; paid users may use the tutor for simpler support. No response time is promised until approved.

## 6. Assessment, faculty and assessor journeys

### 6.1 Learner assessment journey

1. **Understand readiness:** an assessment-readiness checklist shows completed and outstanding programme requirements and the next available action. Define reliable criteria per programme; readiness is not a pass or certificate.
2. **Prepare and submit:** follow the approved AG/FDE Applied Project rules. FDE learners can revise ZIP submissions before formal review; later corrections use a traceable approved process. Academy records the submitted ZIP and audit packet; the authorised reviewer performs the OpenCode-assisted audit locally. At least one actual FDE application run/test must be evidenced and reviewed by a human. No mandatory live demo or Academy-hosted coding agent is implied.
3. **Understand and acknowledge:** before Professional Review, explain its purpose, AI involvement, recording, evidence use and human assessment, and ask the learner to acknowledge the disclosed rules. Wording and legal basis require review; acknowledgement does not by itself settle consent or privacy obligations.
4. **Review:** after prerequisites, the learner can start the asynchronous recorded AI-conducted review in an available window. Quintuple assigns an approved human assessor before formal evidence is collected; the human independently decides according to programme standards.
5. **If interrupted:** preserve recorded evidence where possible, explain what happened and route the case under a fair interruption policy; do not automatically fail a technical interruption. Resume, integrity, reassessment and evidence-recovery rules remain open.
6. **Outcome and feedback:** provide the outcome and meaningful feedback in Academy, with a challenge or reassessment route under disclosed rules. If evidence is unable to be assessed, explain and direct the learner to the next permitted action; that state is not automatically a pass or fail. A certificate is issued only when the programme's requirements are met under human authority.

### 6.2 Faculty candidate and nominated staff

A faculty candidate sees distinct stages: application, eligibility review, applicable prerequisites, FQP progress and qualification. Quintuple reviews candidates and any claimed discount before self-funded payment. AG FQP study requires completion of the full AG programme including formal requirements; provisional acceptance may permit bundle purchase beforehand. Approved AG FQP sources require verified full completion before study; certificate issuance may follow verification. Verification arrangements remain open. Experienced technical FDE FQP applicants may enter through the application and fictional practical pre-check without completing FDE.

An authorised organisation representative can nominate experienced staff and see allowance and high-level nomination/pathway status within approved privacy boundaries. Complimentary access follows Quintuple acceptance for the relevant pathway. Nomination, access, qualification and subsequent assignment are separate; an organisation cannot appoint a Quintuple assessor. The approved allowance and thresholds are in [[academy-product-scope-and-first-release-boundary|the scope (current file; historical reference v0.5)]].

### 6.3 Assigned faculty and assessors

A role-scoped home shows authorised assignments and actions: relevant review work, feedback and escalations as appropriate. Assigned personnel access only the information required for their responsibilities. Quintuple assigns approved assessors before formal evidence collection, reviews disclosed conflicts of interest and reassigns where necessary; no one assesses their own submission. AI summaries or audit scores assist but do not replace the review of relevant evidence or the human decision. Workforce capacity, reassignment, turnaround and detailed workflow remain open.

## 7. Notices, accessibility and service continuity

- Use balanced in-Academy reminders and governed email, with appropriate preferences. Distinguish essential account and assessment notices from optional engagement. For important changes, show a relevant notice and email where appropriate, explaining the impact or action. Timing and frequency remain open.
- Initial accessibility aims include readable text, keyboard navigation, screen-reader-friendly structure and written content alongside audio. Accessible disclosures, support and correction routes require acceptance criteria and testing; this is not a compliance claim.
- If tutor or audio is unavailable, explain the affected capability, preserve other available authorised content where technically possible and offer support where useful. Written lessons may remain available subject to actual service and access conditions. Specify and test degraded operation; do not promise availability before validation.
- Learners remain on the enrolled programme version unless an approved transition is arranged. Necessary corrections to an existing version require a change record and appropriate notice.

## 8. Outstanding design and governance dependencies

This document deliberately does **not** decide onboarding questions, fields, mandatory data, verification ordering, recommendation algorithms, screen layouts, operational staffing, response times, policy text, statutory basis, detailed renewal terms or assessment thresholds. It describes direction, not completed functionality.

Before development, author the wizard requirements after wider requirements are captured; specify implementation of the approved bundled-seat/credit and AG FQP study-gate directions; develop role permissions and exception flows; define privacy, retention, legal basis and accessibility; establish actual provider/audio suitability and assessment/operational capacity. Decide new-production database recovery and testing during operations authoring. The Founder's previous-system no-restore-test decision applies only to that previous system; no backup or restore is authorised here.

See [[academy-pmo-master-index-v0.1|PMO master index]] for decisions and status. Synthetic UAT and all applicable release gates must be accepted before broad release can be considered; deployment and learner release require separate authorisation.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Consolidated user journeys and Founder experience directions for review; onboarding data requirements remain ongoing. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the experience journeys; locked without resolving open requirements or amending other locked authorities. |
| v0.2 | 2026-11-23 | Incorporated Founder-approved AG completion before FDE study beyond the free preview; prior version preserved, verification implementation remains open. |
| v0.3 | 2026-11-23 | Incorporated Founder-approved historical-status corrections for existing seat-credit and AG FQP decisions; substantive rules and open implementation preserved. |
| v0.4 | 2026-11-23 | D-541 controlled programme/invitation clock clarification at stated scope; predecessor preserved. Access, review, test and release gates remain separate. |
| v0.5 | 2026-11-23 | Add controlled D-556 pre-product experience direction; preserve existing journeys, safeguards and unresolved detailed design. |
| Consolidation | Founder direction | Kept this current file; removed redundant revision files and repaired Academy links. Approved wording and scope are unchanged. Historical exact text: [v0.4 historical snapshot](https://github.com/quintt-mindfleet/quintt-vault/blob/60b60c9f323a93808ff62d018aeaf03b4fc5a596/03_Verticals/02_Academy/02_Product-and-Experience/academy-user-experience-and-journeys-v0.4.md). Prior source references retain their cited version in link labels; this file may include later amendments. |
| v0.6 | 2026-12-20 | Consolidated the active v0.5 source and removed the redundant v0.3 file; retained the later scope and prior changelog. No experience decisions were changed by filename reconciliation. |
