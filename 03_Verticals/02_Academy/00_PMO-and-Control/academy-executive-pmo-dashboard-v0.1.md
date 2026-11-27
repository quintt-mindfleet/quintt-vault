---
title: "Academy Executive PMO Dashboard"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-pmo-master-index-v0.1]]"
  - "[[academy-pmo-operating-guide-v0.1]]"
  - "[[academy-authorization-architecture-v1.1]]"
  - "[[academy-tutor-scripts-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/academy-executive-pmo-dashboard-v0.1.md"
tags: [academy, pmo, executive-dashboard, living]
---

# Academy — Executive PMO Dashboard

> **Manual executive snapshot · As at 2026-11-23 · Owner: Founder & MD**
> The Founder considers the PMO setup completed and has approved this dashboard and the master index as a **living hybrid baseline**. The snapshot is manually maintained, not live-linked to Excel. Check the date and evidence before relying on it. The Excel workbook has not yet been reconciled with the folder-structure approval; its D-001 and related work items, including product-definition status, fresh-build direction, B2C/B2B scope and organisation self-registration, remain stale. See [[academy-pmo-master-index-v0.1|Master Index]] for the authoring register and [[academy-pmo-control-workbook-v0.1.xlsx|PMO workbook]] for detailed tracking.

## 1. Executive position

| Area | Current position | Executive interpretation |
|---|---|---|
| Programme authoring | **Completed — Founder declaration.** AG and FDE programme authoring and English master tutor scripts, including common cues, have been approved. | Authoring approval is not audio production, deployed functionality or learner-release approval. |
| Programme and audio direction | No prior programming is a general FDE learner-entry requirement; no prior AI/governance experience is a general AG entry requirement. The Founder’s team will generate, QC and approve audio; the Founder will upload approved files to S3, using the [[academy-audio-filename-dictionary-v0.3|approved filename and object-path dictionary]]. Uploaded audio is considered approved. | [[academy-programme-content-amendment-proposal-v0.1|Approved content amendment]] incorporated into locked [[academy-programme-and-content-architecture-v1.1|Programme and Content Architecture v1.1]]. The `Audio/` key structure is approved; the bucket/base URL and operational correction, permissions and traceability remain to be defined; audio approval does not establish provider rights, operational readiness or learner release. No audio or S3 work has been done here. |
| PMO | **Setup completed — Founder declaration.** Workbook exists; the enhanced Markdown baseline is approved. | A PMO system exists; it is not a completed delivery plan or a passed readiness gate. |
| B2B setup | **Self-registration with safeguards:** free exploration before verification; organisation paid actions and user invitations require Quintuple verification. Founder selected a 24-working-hour timeline starting when required information is submitted. | Verification evidence, clock, exceptions, privacy and operations remain to be designed; this is not a validated service level. |
| Free access | Email-verified users can see product and programme information and start the first two lessons each in AG and FDE with text and prepared English audio, without AI tutor access. | Clarify account verification versus B2B organisation verification. |
| B2B seat purchases | For verified organisations: each new request for up to 25 seats uses standard rates through Razorpay; above 25 new seats requires a customised Quintuple quote. Existing purchases are not added to qualify a smaller request. | Count learner seats, not bundled programme entitlements; pricing, quoted-payment flow and commercial terms remain open. |
| B2B entitlements and faculty | Complimentary faculty allowance uses total eligible paid learner seats, including unassigned seats; it increases at each 25-seat boundary beyond the approved first 10-seat threshold. Quintuple reviews before changes if eligibility decreases. | Reconcile programme-specific credits with locked authorization; access does not itself qualify or assign faculty. |
| Architecture reconciliation | Founder clarified distinct learner seats and programme entitlements, programme-specific credits and verified AG completion before FQP study. | Authorization v1.1 incorporates approved seat and credit directions; AG FQP and other affected sources still require controlled review. Credit valuation and application remain open. |
| Account identity and recovery | Founder refined the email direction: up to two associated addresses, one active; an already verified secondary can support recovery, switching and replacement of the former active address. Each email belongs to one Academy account; B2C and each organisation account stay separate. | Normal mail goes only to the active email; after confirming A, a new B receives its own verification code. An expired secondary can receive a direct renewal code during a 15-day post-expiry period; afterward A must first be verified. An unexpired verified inactive B may receive a recovery code if A is inaccessible; users may freely toggle between verified emails. No new code is required for ordinary switching in a secure session; specify the 30-day timer, controlled email reuse, organisation approval withdrawal and certificate continuity. Controlled architecture amendment pending. |
| Programme visibility and legacy | All users should see programme weight, lesson names and short descriptions; old MVP repositories remain untouched until a later decision after local build and gates. | Define displayed weights without weakening free-preview rules; Founder clarified old MVP implementation documents are historical, not the build blueprint; approved architecture and content remain authoritative until controlled change. |
| B2B invitations | Invitations expire after seven days; one learner invitation can reserve a seat with selected AG and FDE entitlements. Cancellation or expiry before acceptance releases the reservation. | Reject invitations to a registered primary or verified secondary, including an inactive verified or expired-but-still-associated secondary; handling never-verified addresses, expiry mechanics and resend remain to be specified. |
| Programme purchase | AG can be purchased separately; FDE learner access is sold in an AG + FDE bundle for B2C and B2B. Faculty bundle options are intended. | Prices, discounts and terms remain open; FQP eligibility and role qualification are separate. |
| Learner access | Each programme has one year from starting enrolment in that paid programme; renewal is chosen by the learner or authorised organisation user, and earned certificates remain accessible after content expires. Free progress and cross-device continuity stay within the same account. | Exact activation, bundle sequencing, renewal terms and certificate delivery require design; no B2C/B2B record transfer. |
| Onboarding and learner experience | Role-appropriate onboarding follows sign-up and informs recommendations; personalised home follows sign-in. Lessons bring together text, audio, activity and applicable paid tutor support. | Wizard requirements remain ongoing until all authoring is complete; data needs and purposes, paths, verification order and privacy controls remain open. |
| Organisation and faculty experience | Role-scoped organisation home and guided invitations; faculty/assessor homes show authorised work, while candidate pathway stages and organisation nomination status are distinct. | Define verification states, identity and invitation sequencing, status visibility and privacy; Quintuple controls qualification and assignment. |
| Organisation authority | Verified owner governs secondary-email policy and administrator appointments, with controlled delegation; Quintuple verifies a truly unavailable-owner situation. | Define delegated authority, owner recovery, platform administrator suspension, scoped exports and audit; no automatic transfer. |
| Authorization review | Delegated coordinators may invite within scope; suspension does not automatically pause validity or create credit; expired invites require a fresh reservation; certificate issuance follows human assessment and all programme requirements. | Founder approved and incorporated the [[academy-authorization-amendment-proposal-v0.1|authorization proposal]] into locked [[academy-authorization-architecture-v1.1|Authorization Architecture v1.1]]; exact delegated powers, exceptions, certificates and audit require specifications. |
| Learning and assessment | Integrate approved formative activities, allow retries and offer all approved FDE scenarios; Professional Review can start within an available window after prerequisites, with human assessment. | Online-only initial content, accessible experience and learner controls over saved tutor context require specification and testing. |
| Learning architecture review | Programme-defined AI-led milestone sessions offer available learner-selected windows and later assigned human review; learners may revisit content and revise personalisation context. | [[academy-learning-experience-amendment-proposal-v0.1|Amendment proposal]] incorporated into Founder-approved locked [[academy-learning-experience-architecture-v1.1|Learning Experience v1.1]]; milestones, capacity and turnaround remain to be specified. No implied live human session or automatic entry barrier. |
| Academy–MindFleet persona foundation | Founder describes Academy as the first vertical establishing governed MindFleet personas and a platform foundation; Tutor, Support and Ethics functions are to be discussed for the current production gate. The vault is an authoring source, not a planned hosted Markdown runtime; approved lessons and scripts become structured production content. | [[academy-mindfleet-persona-foundation-brief-v1.0|Founder-approved foundation direction]] records identity and authority principles. Founder directs routine AI Support and advisory Ethics, AI identification and minimised audit. Free users may use Support subject to a daily limit, while free lessons still have no teaching Tutor. Extra credits or premium platform pricing are possibilities for later commercial review, not approved charges. Support is restricted to authorised request-relevant information and users retain a support-request route after reaching the limit. Ethics flags concerns for human review without blanket access to private tutor chats; unauthorised persona access is denied and recorded with minimised security events. Founder directs governed persona collaboration with individually checked permissions and Masterpod/Founder review of denied requests, and plans unlimited Tutor use for entitled learners with programme pricing covering AI cost. Every persona has a human reviewer; the Founder is the reviewer for all current-scope personas, with Masterpod routing to the Founder when a dedicated reviewer is unavailable. Every denied persona request goes to Masterpod for Founder decision and is rejected without Founder approval; automatic retries can be grouped while individual events remain. Access stays denied pending review and urgent issues may route to authorised human support. Masterpod review items are minimised, approvals are request-scoped, user status is appropriate, privacy controls still apply, and context is rechecked before execution. Measure aggregate Tutor use/cost without full conversation logging solely for cost. Review scope, escalation capacity, safety, model routing, production database, content conversion and locked first-release reconciliation; no implementation or platform subscription is authorised. |
| Persona reviewer and collaboration decisions | Each persona has an accountable human reviewer; the Founder reviews current-scope personas, and an authorised person may review more than one. Reviewer access is independently checked for the task and privacy rules. | Persona handoffs require minimised records and independent permission checks. Persona purpose and permissions should remain separate from model choice; model changes require testing and approval. Detailed review workflow, retention and architecture remain open; no implementation or amendment of other locked sources is implied. |
| Persona human oversight and kill switch | Routine authorised responses need not be individually pre-approved; uncertain or sensitive matters are acknowledged and referred as appropriate. Reading, recommending and acting require separate permissions, and sensitive actions need appropriate human approval. | Routine authorised service may continue if a reviewer is unavailable; human-review matters wait or use an authorised urgent route, and denied requests remain denied. The Founder should be able to pause a capability, one persona or all Academy personas; stop safe-to-stop in-flight actions and flag completed or unstoppable actions for review. Affected users receive a clear message and appropriate human-support route. Restart requires Founder approval after review; the Founder may separately authorise named people to pause, but none is appointed by this decision. Define operational details and reconcile locked sources; this is not a working kill switch. |
| Persona permission decisions | Personas access only task-needed authorised information. Permissions are checked when information is accessed or actions performed; receiving personas are independently authorised and do not inherit a sender's access. | Stop further access dependent on expired entitlement or organisation access while retaining independently authorised access. Platform controls—not the persona itself—enforce permissions; denied requests follow the existing Masterpod and Founder process, with privacy and execution checks intact. Define technical controls and reconcile locked sources. |
| Persona charters and handoffs | Each charter should define purpose, responsibilities and explicit prohibitions. Out-of-role requests receive an explanation and appropriate authorised handoff or human route; users are told who takes over without disclosing private security details. | Consequential persona disagreements go to an authorised human; charter changes need human proposal and approval, impact assessment and version history. Existing denied-request and locked-source controls continue to apply. Individual charters and workflows remain to be drafted. |
| Persona role, naming and interaction design | Founder confirmed programme-grounded Tutor, scoped routine Support, advisory human-facing Ethics and Masterpod coordination for Founder decisions; wants suggested persona names to choose now and a map of each persona's permitted functions and information. | Ethics advises on designated disclosures while independent controls decide and enforce; public metadata follows an approved rule, sensitive or uncertain requests consult Ethics. Lesson audits are purpose- and lesson-scoped. Record every persona interaction as a traceable, minimised event; content requires separate justification and authorisation. The Founder finds Orbitor suitable as a working Support name and wants science/space-tool-inspired persona names. [[academy-persona-naming-rationale-and-guidelines-v0.1|Draft naming rationale]] preserves the perspective, source concepts and future revision guidance; the Founder also proposes conversational short forms Lumi, Orbi, Pris and Nex for the corresponding personas. Individual remaining name and short-form choices and brand checks remain open; AI identity and role remain clear. Denied requests still route to Masterpod and Founder. Detailed design and implementation remain open. |
| Corpus boundary review | Academy teaching is the Tutor's primary source, while the AI model may use its general knowledge to explain and create examples. Production lessons/scripts become governed structured content, not a hosted Markdown vault. | [[academy-corpus-persona-knowledge-boundary-amendment-proposal-v0.1|Approved corpus amendment]] incorporated into [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary v1.1]]; the previous contract is preserved as superseded. Persona-specific access, technical design and other legacy ADRs remain open. |
| Product vision reconciliation | The Founder selected fresh requirements authoring and development, preserving old MVP repositories as historical context rather than the default blueprint. | [[academy-product-vision-fresh-build-amendment-proposal-v0.1|Approved wording amendment]] incorporated into locked [[academy-product-definition-and-vision-v0.2|Product Vision v0.2]]; the previous vision is preserved and old repositories remain untouched. |
| AG FQP entry reconciliation | Authorised Quintuple personnel verify full AG completion before FQP study; a pending certificate does not delay verified completion. Missing or unclear evidence keeps FQP study locked pending resolution. | Provisional bundle purchase before completion remains possible after Quintuple acceptance, not early study or role authority. The [[academy-ag-fqp-study-gate-amendment-proposal-v0.1|approved amendment]] is incorporated into the revised qualification sources, lesson and script, with [[academy-audio-filename-dictionary-v0.3|dictionary v0.3]] preserving the audio keys. Verification operations and learner release remain open. |
| Lesson and tutor delivery review | During a tutor outage, authorised reading should continue where possible with notice; offer resume from the last saved point and warn when progress cannot be saved. Label required and optional activities, and route reported lesson or tutor errors for authorised review. | Prepared audio should have playback controls, supported speed choices and saved-position resume where practical; written teaching and audio remain accessible together, with an explicit Continue action under programme rules. Save/recovery mechanics, outage handling, error-report process and release validation remain to be designed. The [[academy-lesson-delivery-experience-amendment-proposal-v0.1|approved amendment]] is incorporated into [[academy-lesson-and-tutor-delivery-decision-v1.1|Delivery Decision v1.1]] and [[academy-lesson-experience-and-content-blueprint-v1.1|Experience Blueprint v1.1]]. |
| Assessment architecture review | Founder directs meaningful assessment feedback and an opportunity to improve, a different approved assessor for challenges where available, individual accommodation requests and advance disclosure of programme reassessment rules. | Interrupted formal reviews should permit fair continuation; expected review windows and delays should be communicated. Suspected misconduct and post-certification errors require authorised human review; missing evidence is pending or unable to assess, not automatically a failure. Conflict-managed fallback, timing, permitted reassessment evidence, fees/limits, accommodation process and disclosure controls remain to be designed. Relevant decision evidence is retained, learners may request their submitted work, verification should disclose only necessary details, and a valid pre-expiry submission may be reviewed after expiry without extending course access. Verified learners and buyers should see a progress-weight breakdown before purchase. The [[academy-assessment-certification-amendment-proposal-v0.1|approved amendment]] is incorporated into locked [[academy-assessment-and-certification-architecture-v1.1|Assessment Architecture v1.1]]; operational and release gates remain open. |
| Tutor architecture review | Target all 16 teaching styles where relevant, learner-controlled optional prompts and honest uncertainty; Founder prefers minimal tutor testing and investigating automation if full scenario-based testing is pursued. | [[academy-tutor-architecture-amendment-proposal-v0.1|Amendment proposal]] incorporated into Founder-approved locked [[academy-tutor-architecture-v1.1|Tutor Architecture v1.1]]; curriculum-grounded tutoring, revisable memory and limited reminders are directed. Minimal tests include core teaching, uncertainty, privacy and assessment boundaries; fresh local PostgreSQL is the database direction. Exact tests, tooling and production database remain open. |
| Milestone review | Programme-specific rules determine progression; interrupted sessions receive fair handling. Faculty reviews evidence, AI observations and uncertainty and provides appropriate feedback. | Do not automatically count formative sessions as formal evidence; define programme rules, evidence, availability and human capacity. |
| Faculty and assessment | Academy work areas will support assigned Quintuple faculty and human assessors; FDE ZIP audit is locally assisted and assessment feedback and challenges are available in Academy. | Role-based permissions, conflicts, evidence and operational workflows remain to be specified and tested; no automatic certification. |
| Assessment and continuity experience | Learners receive readiness guidance and review disclosures; technical interruptions are handled fairly. Support status, relevant notices and expiry/renewal routes are visible; multi-role areas remain scoped. | Define assessment criteria, disclosure, interruption recovery, support and notice workflows, and role enforcement; no automatic certification or renewal. |
| Experience journeys | [[academy-user-experience-and-journeys-v0.1|Learner, organisation, faculty and assessor journeys]] Founder-approved and locked. | Detailed onboarding data requirements remain ongoing; exception, escalation and continuity processes need specification. |
| Governance requirements | Founder is initial accountable owner; privacy by purpose and necessity, transparent AI observations, controlled changes and exceptions, and qualified compliance review are directed. | [[academy-governance-ethics-privacy-security-requirements-v0.1|Governance requirements]] Founder-approved and locked; specialist review, applicable obligations, controls and evidence remain to be defined. |
| Governance safeguards | Role- and need-based access, protected assessment and verification evidence, prompt incident escalation and contextual AI disclosure are directed; release readiness uses an evidence-linked checklist. | Access reviews, retention, incident and disclosure rules need detailed authoring and qualified review where applicable; no compliance or readiness is claimed. |
| FQP entry | Full AG programme, including formal requirements, precedes AG FQP study. Eligible experienced technical candidates may enter FDE FQP after selection without buying or completing FDE. | Reconcile AG timing against the locked FQP proposal; faculty qualification and assignment remain separate. |
| Support | AI tutor for simpler paid-user support; Quintuple handles complex support. Free and paid users can raise in-Academy support requests with appropriate email follow-up. | Define escalation, accessibility, privacy and response commitments. |
| Academy development-ready redesign | **Existing MVP launched, with substantial implementation, per Founder;** target folder structure is approved; production redesign scope is Founder-approved; detailed experience and requirements remain to be authored. | Founder chose a fresh build; existing repositories and audits are lessons learned. Reconcile approved architectures without silently changing them. |
| Product development | **Not started or authorised.** Complete all Academy vault requirements before fresh local development across infra, API, tutor, platform and frontend. | No product remote push or deployment before local testing and prerequisites are cleared; further authorisation is required. Vault documentation publication is separate. |
| Database | **Founder-selected fresh local database direction for later.** | Identity/entitlement reuse, enrolment handling, actual topology and a safe RDS cutover require design and separate authority. Nothing has been reset. |
| Campus | Separate product; Academy learning and faculty capabilities may be reused later. | Campus scope and integration are not part of this Academy work without separate approval. |

## 2. Stage and gate overview

| Stage | Outcome | Current state | Executive signal | Exit authority / evidence |
|---|---|---|---|---|
| Programme authoring | Approved programme and English-master authoring | Completed per Founder | Complete — content only | Founder approvals; see [[academy-tutor-scripts-index-v0.1]] and programme registers. |
| PMO foundation | Workbook and executive control surface | Setup and hybrid Markdown baseline approved by Founder | Complete — setup only | Approved PMO baseline; detailed schedule is not yet established. |
| Structure and scope | Academy structure and bounded release scope | Structure reorganised; first-release scope approved for B2C and B2B; detailed decisions remain open | Scope approved | Legacy references are preserved in the [[academy-legacy-archive-index-v0.1|archive]]; detailed workflows and architecture reconciliation remain to be authored. |
| Development-ready design | Coherent approved specs, architecture, data, contracts, governance and build guidance | Not assessed / incomplete | Not ready | Evidence against the agreed design-ready gate in the [[academy-pmo-master-index-v0.1|Master Index]]. |
| Local build and testing | Approved functionality built and tested locally across applicable repositories | Not authorised or assessed | Deferred | Separate work authorisation and accepted local test evidence. |
| Remote push / deployment | Product code or runtime leaves local boundary | No authorisation | Blocked by prerequisites | Local tests and applicable prerequisites cleared; separately authorised action. |
| Learner release | Safe operational service and learner access | Synthetic-user UAT followed by broad availability is the selected direction once all gates pass; no release decision | Not ready | Founder decision after approved UAT, release evidence and operational gates. |

## 3. KPI scorecard

**KPI rules:** Targets below are proposed control measures, not new approved product requirements. Evidence and accountable decision are necessary for acceptance. Unknown is not green; do not use a percentage of tasks as a substitute for passing a gate. Only the explicitly defined baselines are counted; no overall completion percentage is asserted.

| ID / KPI | Target or measure | Current state / evidence | Status | Accountable owner | Next acceptance milestone |
|---|---|---|---|---|---|
| K01 Programme authoring | Founder approval of programme authoring and master English scripts | Founder declared completed; [[academy-tutor-scripts-index-v0.1|script index]] | Accepted — authoring only | Founder | Maintain approved content; handle release separately. |
| K02 PMO operating foundation | Workbook and manual executive reporting established | Founder considers PMO completed and approved the hybrid Markdown baseline; [[academy-pmo-control-workbook-v0.1.xlsx|workbook]] and this dashboard exist | Setup and baseline approved | Founder | Maintain and reconcile the PMO as scope decisions are made. |
| K03 Folder structure | Approved Academy structure and controlled relocation | Worked folders relocated and remaining legacy material archived | Relocation completed; scope authoring open | Founder | Maintain links and avoid treating archived content as current authority. |
| K04 Product vision and scope | Approved product boundary, release scope, exclusions and dependencies | [[academy-product-definition-and-vision-v0.2|Product definition and vision]] approved and locked; [[academy-product-scope-and-first-release-boundary-v0.1|scope and release boundary]] approved and locked; open decisions and reconciliation remain | Vision and scope approved | Founder | Author governance requirements and resolve dependencies before build commitments. |
| K05 Architecture reconciliation | Map approved architecture to redesigned programmes; resolve conflicts through approved amendments | Seven current Academy architecture/decision documents locked; [[academy-architecture-reconciliation-register-v0.1|starting register]] approved; source review and amendments incomplete | Incomplete | Founder; technical owner TBD | Review each locked architecture, resolve open decisions and approve scoped amendments; then identify additional fresh-build architectures. |
| K06 Development-ready specifications | Traceable specifications, governance, data, contracts and build/test criteria approved for the selected scope | Scope agreed; complete specification inventory not yet agreed | Not assessed | Founder; technical owner TBD | Approve the inventory and design-ready criteria. |
| K07 Local build and test | Approved scope tested locally with evidence across applicable components | Future work; no current local test acceptance asserted | Deferred | Technical owner TBD; Founder approves | Authorise implementation only after readiness review. |
| K08 Identity and continuity | Approved handling of retained accounts, entitlements, paid users and enrolments | Founder identified three paid AG users; mapping and retention decisions deferred | Decision deferred | Founder | Inspect relevant systems only when authorised; decide retention and transfer. |
| K09 Database transition | Fresh local model and an approved production cutover and recovery plan | Fresh local direction selected; Founder chose previous-system backup without a restore test. No backup or cutover has been performed here. | Not started; recovery risk open | Founder; technical owner TBD | Decide new-production recovery and testing requirements and enrolment continuity; the previous-system no-restore-test decision does not decide the new system. An untested backup has unverified recoverability. |
| K10 Release and learner readiness | Required operational, privacy, security, support, assessment and audio gates accepted | No learner release decision; audio not generated by this work | Not ready | Founder | Define and accept evidence for each applicable gate. |

## 4. Priority attention and dependencies

| Priority | Decision / dependency | Why it matters | Next action |
|---|---|---|---|
| 1 | Product definition, vision and scope | Provides a coherent basis for the target architecture and production scope. | Discuss complete product scope and the production boundary. |
| 2 | Archive and source boundaries | Earlier Academy material is preserved as historical reference, including repository audits. | Use the [[academy-legacy-archive-index-v0.1|archive index]]; do not treat legacy content as current authority. |
| 3 | Existing locked architecture reconciliation | New programmes may expose gaps; old approvals cannot be silently rewritten. | Register specific conflicts and seek approval for amendments. |
| 4 | Identity, enrolments and records | Fresh schema is not proof existing paid-user and account obligations can be discarded. | Defer system inspection and migration decision until authorised. |
| 5 | Excel dashboard recalculation | Formula cells require Excel-compatible recalculation; Markdown is separate. | Check the workbook in the Founder's Excel environment. |

## 5. Guardrails and go/no-go

| Gate | Minimum condition | Current decision |
|---|---|---|
| Begin product implementation | All Academy requirements captured in the vault, design-readiness reviewed and explicit authorisation for the work. | No-go; vault authoring comes first. |
| Push product changes remotely | Local tests and applicable prerequisites cleared; action separately authorised. | No-go until prerequisites and authority are satisfied. |
| Deploy or replace production database | Approved target, cutover, backup, continuity and recovery/rollback plan; separate authorisation. Founder declined a restore test of the previous system; future recovery requirements remain open. | No-go; no action authorised. |
| Release to learners | Applicable product, content, operational, assessment and governance evidence accepted; Founder approves release. | No-go; no release decision. |

## 6. Manual maintenance and evidence

The workbook holds detailed operational records; the [[academy-pmo-master-index-v0.1|master index]] holds the document inventory; approved documents govern their own status. This dashboard is an executive summary, manually reconciled with both. On each update, record the snapshot date, check evidence and change only what is substantiated. Do not copy learner identities, credentials or payment data. Signal definitions and drift handling are in the master index. Historic tracker figures are not current Academy KPIs.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created a manually maintained executive snapshot and explicit development and cutover gates. |
| v0.1 | 2026-11-23 | Expanded into a hybrid executive stage, KPI, dependency and go/no-go dashboard; reflected Founder completion of PMO setup. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the hybrid PMO baseline and clarified existing MVP implementation. |
| v0.1 | 2026-11-23 | Recorded approved target folder structure and shifted immediate attention to product definition and scope. |
| v0.1 | 2026-11-23 | Registered draft product definition and vision for review; detailed scope remains open. |
| v0.1 | 2026-11-23 | Recorded Founder approval of product definition and vision; detailed scope remains open. |
| v0.1 | 2026-11-23 | Recorded authoring-first fresh-build direction and first-release support for both B2C and B2B. |
| v0.1 | 2026-11-23 | Recorded authorised Academy folder reorganisation and historical archive. |
| v0.1 | 2026-11-23 | Recorded B2B organisation self-registration decision; onboarding details remain open. |
| v0.1 | 2026-11-23 | Recorded Founder direction for B2B verification alongside self-registration; detailed design remains open. |
| v0.1 | 2026-11-23 | Recorded the B2B free-access and verification boundary for paid actions and invitations. |
| v0.1 | 2026-11-23 | Recorded free access for B2C/B2B and Founder-directed organisation verification timeline. |
| v0.1 | 2026-11-23 | Recorded 24-working-hour verification and the standard-versus-quote seat-purchase boundary. |
| v0.1 | 2026-11-23 | Clarified the B2B threshold applies per new request, not cumulative prior seats. |
| v0.1 | 2026-11-23 | Recorded seven-day B2B invitation expiry. |
| v0.1 | 2026-11-23 | Recorded first-release and access directions; flagged multi-entitlement, faculty threshold and device details for resolution. |
| v0.1 | 2026-11-23 | Recorded Founder clarification of account verification, bundled seats, faculty access and FDE device boundary. |
| v0.1 | 2026-11-23 | Recorded FDE bundle purchase, invoice approval, hybrid support and faculty allowance lifecycle directions. |
| v0.1 | 2026-11-23 | Recorded learner/faculty bundle direction and clarified support, verification calendar and quoted invoice decisions. |
| v0.1 | 2026-11-23 | Recorded FQP prerequisites and faculty-bundle decisions with locked-content reconciliation pending. |
| v0.1 | 2026-11-23 | Recorded one-year access, free text/audio, learner continuity and conditional faculty bundle direction. |
| v0.1 | 2026-11-23 | Recorded programme-specific activation, renewal and certificate access, governed corrections and in-Academy support. |
| v0.1 | 2026-11-23 | Recorded activation and elective renewal, bundled invitations and subsequent learner-control directions. |
| v0.1 | 2026-11-23 | Recorded first-release learning, Professional Review, tutor-memory and accessibility directions. |
| v0.1 | 2026-11-23 | Recorded faculty and assessment operational scope. |
| v0.1 | 2026-11-23 | Recorded governance and synthetic-UAT release direction and noted the previous-backup restore-test decision and recovery risk. |
| v0.1 | 2026-11-23 | Registered consolidated product scope draft for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the scope and release boundary; next authoring is experience journeys. |
| v0.1 | 2026-11-23 | Recorded onboarding and learner experience direction and clarified the previous-system-only restore-test decision. |
| v0.1 | 2026-11-23 | Recorded organisation and faculty journey directions. |
| v0.1 | 2026-11-23 | Recorded assessment, support and continuity journey directions. |
| v0.1 | 2026-11-23 | Registered draft experience journeys and exception directions for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval and lock of experience journeys; governance requirements are next. |
| v0.1 | 2026-11-23 | Recorded initial Founder governance and compliance directions. |
| v0.1 | 2026-11-23 | Recorded access, evidence, incident, disclosure and governance-readiness directions. |
| v0.1 | 2026-11-23 | Recorded fairness and AI-quality directions and registered governance requirements draft for review. |
| v0.1 | 2026-11-23 | Recorded Founder approval and lock of governance requirements; architecture reconciliation is next. |
| v0.1 | 2026-11-23 | Recorded architecture reconciliation clarifications; locked source amendments remain pending. |
| v0.1 | 2026-11-23 | Recorded credit and programme visibility direction and flagged requested legacy supersession for clarification. |
| v0.1 | 2026-11-23 | Clarified the old MVP documentation boundary and registered the starting reconciliation draft. |
| v0.1 | 2026-11-23 | Recorded Founder approval of reconciliation register and architecture-review sequence. |
| v0.1 | 2026-11-23 | Recorded Founder account identity/recovery and other authorization-review directions. |
| v0.1 | 2026-11-23 | Recorded refined secondary-email and B2B approval directions; security, recovery and lifecycle details remain open. |
| v0.1 | 2026-11-23 | Recorded active-only email delivery and duplicate-invitation direction; flagged verification delivery conflict. |
| v0.1 | 2026-11-23 | Confirmed invitation rejection for primary and verified secondary email. |
| v0.1 | 2026-11-23 | Recorded expired-secondary invitation rejection and renewal-only verification delivery exception. |
| v0.1 | 2026-11-23 | Recorded Founder first-time secondary email verification sequence. |
| v0.1 | 2026-11-23 | Recorded the secondary-email post-expiry renewal period. |
| v0.1 | 2026-11-23 | Recorded verified inactive-email recovery and free-toggle direction. |
| v0.1 | 2026-11-23 | Recorded account-switching, email-reuse and organisation approval directions. |
| v0.1 | 2026-11-23 | Recorded organisation and privileged-role decisions. |
| v0.1 | 2026-11-23 | Recorded further authorization review decisions. |
| v0.1 | 2026-11-23 | Registered authorization amendment proposal for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of Authorization Architecture v1.1 and preservation of v1.0 and its approved proposal; review of other architectures remains incomplete. |
| v0.1 | 2026-11-23 | Recorded initial learning-experience architecture review decisions. |
| v0.1 | 2026-11-23 | Recorded milestone session and faculty-review directions. |
| v0.1 | 2026-11-23 | Registered the learning experience amendment proposal for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of Learning Experience Architecture v1.1 and preservation of its prior version and proposal. |
| v0.1 | 2026-11-23 | Recorded tutor-style, prompt and minimal-testing direction. |
| v0.1 | 2026-11-23 | Recorded tutor grounding, memory, reminders, testing and fresh-local database directions. |
| v0.1 | 2026-11-23 | Registered Tutor Architecture amendment proposal for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of Tutor Architecture v1.1 and preservation of the prior version and approved proposal. |
| v0.1 | 2026-11-23 | Recorded entry, content correction and team-managed approved-audio handoff directions. |
| v0.1 | 2026-11-23 | Recorded Founder audio upload, existing naming/path mapping and controlled content and audio correction. |
| v0.1 | 2026-11-23 | Registered programme and content architecture amendment proposal for review. |
| v0.1 | 2026-11-23 | Recorded approved audio object-key dictionary v0.2; actual bucket and URL remain undecided. |
| v0.1 | 2026-11-23 | Recorded Founder approval of Programme and Content Architecture v1.1; assessment architecture is next for review. |
| v0.1 | 2026-11-23 | Recorded Founder assessment fairness decisions; detailed process and controlled architecture amendment remain open. |
| v0.1 | 2026-11-23 | Recorded assessment interruption, review-window notice, integrity, incomplete-evidence and post-certification error directions. |
| v0.1 | 2026-11-23 | Recorded evidence, certificate, expiry and weighting decisions and registered assessment architecture amendment proposal for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of Assessment and Certification Architecture v1.1 and preservation of v1.0 and approved proposal. |
| v0.1 | 2026-11-23 | Recorded initial lesson-delivery review decisions; controlled review of locked lesson documents continues. |
| v0.1 | 2026-11-23 | Recorded prepared-audio and lesson-continuation directions; registered lesson delivery and experience amendment proposal for review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of both lesson delivery and experience v1.1 revisions. |
| v0.1 | 2026-11-23 | Recorded AG FQP study-gate verification direction and registered source reconciliation proposal. |
| v0.1 | 2026-11-23 | Recorded controlled AG FQP entry-gate revisions and script/audio lineage after Founder approval. |
| v0.1 | 2026-11-23 | Registered AR-04 product-vision fresh-build amendment proposal for review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of Product Vision v0.2 and historical preservation. |
| v0.1 | 2026-11-23 | Recorded Academy–MindFleet concept and five confirmed persona-control principles; scope and corpus reconciliation remain open. |
| v0.1 | 2026-11-23 | Recorded initial Support and Ethics persona directions, free-support daily limit, deferred platform-pricing options and minimised persona audit. |
| v0.1 | 2026-11-23 | Recorded Support data minimisation and post-limit route, advisory Ethics/privacy boundaries and denied-access direction. |
| v0.1 | 2026-11-23 | Recorded persona collaboration, Masterpod denied-request direction and planned unlimited entitled Tutor access; operational and cost rules remain open. |
| v0.1 | 2026-11-23 | Recorded Masterpod handling of all persona denials and aggregate Tutor usage/cost measurement direction. |
| v0.1 | 2026-11-23 | Recorded Masterpod decision safeguards and registered controlled corpus boundary amendment proposal. |
| v0.1 | 2026-11-23 | Clarified open AWS production-service choice, mandatory human persona reviewer and Founder approval of denied requests. |
| v0.1 | 2026-11-23 | Recorded Founder approval of corpus boundary and persona foundation; repository naming and building deferred until core authoring. |
| v0.1 | 2026-11-23 | Recorded accountable reviewer, scoped reviewer access, collaboration trace and model-independence decisions. |
| v0.1 | 2026-11-23 | Recorded persona oversight, separate action authority and Founder kill-switch direction; implementation and operational details remain open. |
| v0.1 | 2026-11-23 | Recorded Founder decisions on kill-switch scope, action handling, user messaging, restart and future separately authorised pause operators. |
| v0.1 | 2026-11-23 | Recorded task-limited persona access, point-of-use checks, independently authorised handoffs, session access changes and prohibition on self-grants. |
| v0.1 | 2026-11-23 | Recorded persona charter contents, user-visible handoffs, human resolution of consequential disagreements and governed charter changes. |
| v0.1 | 2026-11-23 | Recorded persona role and naming choices, function mapping and traceability direction; Ethics approval authority requires clarification. |
| v0.1 | 2026-11-23 | Recorded advisory Ethics role, metadata classification, scoped audits, interaction trace decisions and Tamil-oriented naming preference. |
| v0.1 | 2026-11-23 | Recorded Orbitor as the preferred working Support persona name and science/tool-inspired naming direction. |
| v0.1 | 2026-11-23 | Registered draft persona naming rationale and guidance for future revisions. |
| v0.1 | 2026-11-23 | Recorded proposed full persona names and more personal conversational short forms. |
