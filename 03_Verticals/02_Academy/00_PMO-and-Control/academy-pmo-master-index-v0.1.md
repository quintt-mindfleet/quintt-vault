---
title: "Academy PMO and Master Index"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, pmopod, ctopod]
related:
  - "[[academy-executive-pmo-dashboard-v0.1]]"
  - "[[academy-pmo-operating-guide-v0.1]]"
  - "[[academy-authorization-architecture-v1.0]]"
  - "[[academy-programme-and-content-architecture-v1.0]]"
  - "[[academy-tutor-scripts-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/academy-pmo-master-index-v0.1.md"
tags: [academy, pmo, master-index, development-readiness, living]
---

# Academy PMO and Master Index

> **Founder-approved hybrid PMO baseline · Living document · Snapshot 2026-11-23**
> A single navigation and authoring-control surface combining a document master register with a KPI-led executive dashboard. The Founder has declared the PMO setup completed. The Founder approved this enhanced index and executive dashboard. The Founder subsequently approved the folder structure below; this does not approve every proposed inventory item, the development plan or readiness gates. The Founder subsequently authorised the physical reorganisation recorded below.

## 1. Charter and scope boundary

**Purpose:** guide an already MVP-launched Academy, with substantial existing implementation, from completed programme authoring through a controlled, development-ready production design and a later authorised fresh local build. The Founder chose fresh product development; existing repositories and audits are lessons learned, not a default implementation to repair. The Academy vertical is intended to establish a reusable structural baseline for future verticals after it is agreed and proven.

**Current work:** discuss Academy product scope and production boundary using the approved product definition and vision. Workstream and document entries below are a **proposed inventory**, not permission to author every item, change product systems or move files.

**Product boundary:** Academy is distinct from Campus. Future Campus may reuse suitable Academy learning and faculty capabilities; the exact boundary and interface remain open. Campus redesign and its other personas are outside the current work.

**Protected foundation:** approved AG and FDE programme content, English master tutor scripts and existing locked Academy architecture are not legacy to be discarded. Other Academy material is historical or legacy to assess individually; do not silently adopt, delete or supersede it. Edu OS and Distributor OS are legacy references for structure/presentation only, not sources of Academy product requirements. The old Academy launch tracker is a historical layout reference, not the active scope or a source of current KPI values.

**Fresh-build and authoring-first direction:** the Founder chose fresh product development across infra, API, tutor, platform and frontend, using existing repository audits as lessons learned. Complete Academy vault authoring and capture all requirements before any development starts; further authorisation is required. Existing systems are not to be deleted or changed as an incidental effect of this decision. The locked product-definition document still describes a component-disposition assessment and needs a separately controlled reconciliation; this PMO record does not amend it.

**Local-only development direction:** future development across infra, API, tutor, platform and frontend is to be performed and tested locally. Do not push product code remotely or deploy before local tests and applicable prerequisites are cleared; specific development and release actions require appropriate authorisation. This does not prevent publishing authorised vault documentation.

**Fresh database direction:** design a new local PostgreSQL database later, rather than assume old curriculum data transfers. Reuse of the existing Cognito user pool and relevant entitlements is intended but the source of each record, user/enrolment mapping and future production replacement require assessment. No database creation, reset, inspection or cutover is authorised by this index.

## 2. How this PMO works

| Layer | Purpose | Authority / update rule |
|---|---|---|
| [[academy-executive-pmo-dashboard-v0.1|Executive dashboard]] | Manual KPI, stages, blockers, gates and decisions for Founder review | Snapshot; date it and manually reconcile it. It is not linked live to Excel. |
| This master index | Navigate authoritative sources, proposed document inventory and authoring dependencies | A proposed register item does not create or approve a document. Frontmatter on existing documents governs their actual status. |
| [[academy-pmo-control-workbook-v0.1.xlsx|PMO workbook]] | Detailed task, risk, issue, decision, governance, gate, sprint and cost records | Manual detailed tracking. Workbook and Markdown can drift; reconcile on each PMO update. |
| Approved vault documents | Substantive product decisions and approved content | Their approval and amendment rules govern. PMO summaries do not override them. |

**Status meanings:** `Proposed` = inventory idea, not authorised; `Not started` = agreed work has not begun; `In progress` = authorised and active; `In review` = awaiting decision; `Locked` = existing document's frontmatter says locked; `Completed` = stated, evidenced completion for the named scope; `Deferred` = deliberately later; `Blocked` = named dependency prevents action. Proposed register entries below are not frontmatter statuses. A document's frontmatter `draft`, `living` or `locked` is authoritative for that document.

**Signal rules:** green/accepted requires a defined criterion, evidence and authorised acceptance; amber means active work or evidence awaiting validation; red means a material blocker or failed mandatory gate; grey means deferred/not yet measurable. Unknown evidence is not green. Dates and ownership are assigned only when agreed. A document count or task percentage is not a substitute for release readiness.

## 3. Approved source baseline

The seven linked documents below have `status: locked`. Their existence does **not** mean every subsequent implementation issue or conflict is resolved. Review changes through ADRs and the applicable controlled amendment process.

| ID | Approved Academy foundation | Use in redesign |
|---|---|---|
| A01 | [[academy-authorization-architecture-v1.0|Authorization Architecture]] | Roles, permissions and account boundaries. |
| A02 | [[academy-learning-experience-architecture-v1.0|Learning Experience Architecture]] | Governed learning experience. |
| A03 | [[academy-tutor-architecture-v1.0|Tutor Architecture]] | Tutor boundaries and behaviour. |
| A04 | [[academy-programme-and-content-architecture-v1.0|Programme and Content Architecture]] | Programme/content structure and governance. |
| A05 | [[academy-assessment-and-certification-architecture-v1.0|Assessment and Certification Architecture]] | Assessment and certification boundaries; reconcile programme-level decisions before design. |
| A06 | [[academy-lesson-experience-and-content-blueprint-v1.0|Lesson Experience and Content Blueprint]] | Lesson experience and content model. |
| A07 | [[academy-lesson-and-tutor-delivery-decision-v1.0|Lesson and Tutor Delivery Decision]] | Delivery decisions and dependencies. |
| A08 | [[ag-programme-structure-and-learning-path-v1.0|AG programme structure]] and [[fde-programme-structure-and-learning-path-v0.1|FDE programme structure]] | Approved programme foundations; inspect underlying documents for detailed status. |
| A09 | [[academy-tutor-scripts-index-v0.1|Tutor scripts index]] and [[academy-audio-filename-dictionary-v0.1|audio filename dictionary]] | English master inventory and planned filenames; not produced audio. |

## 4. Founder-approved documentation structure

The Founder approved the following folder names and order and subsequently authorised this reorganisation. Approved architectures, programmes and tutor scripts are now under `04_Architecture`, `12_Programmes` and `13_Tutor-Scripts`. Earlier Academy material is preserved under [[academy-legacy-archive-index-v0.1|Archive / Legacy-Reference]], including repository audits. Empty destination folders indicate future authoring areas, not completed documents.

```text
00_PMO-and-Control/
01_Vision-and-Scope/
02_Product-and-Experience/
03_Governance-and-Compliance/
04_Architecture/
05_ADR/
06_Specifications/
07_Data-Model/
08_Contracts/
09_Engineering-and-Build/
10_Operations-and-Release/
11_Commercial/
12_Programmes/
13_Tutor-Scripts/
Archive/
```

| Area | Purpose / completion expectation | Dependency |
|---|---|---|
| PMO and control | Register, scope control, milestones, risks, decisions, gates and reporting. | Ongoing; maintained throughout. |
| Vision and scope | Product identity, users, boundaries, release scope and glossary. | Agreed structure and Founder direction. |
| Product and experience | Learner, organisation and Quintuple faculty/assessor journeys and behaviours. | Vision and applicable approvals. |
| Governance and compliance | Authority, ethical, privacy, security and assessment controls and evidence. | Starts with scope; legal/security review where applicable. |
| Architecture and ADRs | Coherent system design; traceable significant decisions and amendments. | Reconcile existing locked foundations and programme decisions. |
| Specifications | Domain requirements, exceptions, dependencies and acceptance criteria. | Product flows, governance and applicable architecture. |
| Data model and contracts | Entities, access boundaries, lifecycle and interfaces, including local fresh-database design. | Approved domain rules and unresolved decisions. |
| Engineering and build | Component guides, local setup, test and development sequencing. | Sufficient approved specs, data and contracts. |
| Operations and release | Operational readiness, continuity, evidence, rollback, support and release gates. | Design and later verified tests; deployment separately authorised. |
| Commercial | Cost evidence, pricing and commercial model when sufficiently informed. | Early assumptions may be recorded; commitments deferred pending development/cost evidence. |
| Programmes and tutor scripts | Approved English programme and script content. | Preserve current content and links. |

## 5. Master authoring and readiness register

This is an initial inventory for review, not a complete or approved task list. No planned document has been created merely because it appears here. Owners and dates are TBD unless explicitly agreed. Links are provided only for existing documents.

| ID | Deliverable / outcome | Area | Stage | Dependency / next step |
|---|---|---|---|---|
| P01 | PMO workbook, guide and dashboard | PMO | Completed setup and hybrid MD baseline approved by Founder | [[academy-pmo-operating-guide-v0.1|Operating guide]] and [[academy-executive-pmo-dashboard-v0.1|dashboard]]. |
| P02 | Academy folder structure and controlled relocation | PMO | Reorganised — Founder authorised | See [[academy-legacy-archive-index-v0.1|archive index]] and updated paths; scope authoring remains open. |
| V01 | Product definition, vision and Campus boundary | Vision | Locked — Founder approved | [[academy-product-definition-and-vision-v0.1|Product definition and vision]]; detailed scope remains separate. |
| V02 | Scope, exclusions, first-release boundary and glossary | Vision | Founder-approved and locked | [[academy-product-scope-and-first-release-boundary-v0.1|Scope and release boundary]]; open decisions and architecture reconciliation remain. |
| X01 | Learner, organisation, faculty and assessor journeys | Experience | Founder-approved and locked | [[academy-user-experience-and-journeys-v0.1|User experience and journeys]]; onboarding requirements remain ongoing. |
| G01 | Governance, ethics, privacy, security and compliance requirements | Governance | Founder-approved and locked | [[academy-governance-ethics-privacy-security-requirements-v0.1|Governance requirements]]; qualified review, specifications and evidence remain open. |
| A10 | Architecture reconciliation and conflict register | Architecture | Discovery — Founder discussion | Map locked sources to approved direction and propose controlled amendments; no silent changes. |
| A11 | System and component architecture | Architecture | Proposed | A10; preserve locked architecture until amended properly. |
| A12 | Decision and ADR registry | ADR | Proposed | Record material decisions and link any approved amendments. |
| S01 | Learning, tutor and content specifications | Specs | Proposed | X01, G01, A10; use approved programme sources. |
| S02 | Identity, B2C/B2B access, entitlements and enrolment specifications | Specs | Proposed | X01, G01, A10; retain separate account boundaries. |
| S03 | Assessment, evidence, faculty and certification specifications | Specs | Proposed | Approved programme assessment and faculty content; A10. |
| S04 | Remaining scope-specific capability specifications | Specs | Proposed | V02; inventory only after scope is agreed. |
| D01 | Fresh local data model and content mapping | Data | Proposed | S01–S03; local PostgreSQL direction, exact topology open. |
| D02 | User/enrolment retention and production cutover plan | Data / operations | Deferred | Authorised assessment of source systems, retention obligations and paid-user continuity. |
| C01 | Interface, API and service contract registry | Contracts | Proposed | Specifications, architecture and data model. |
| B01 | Local build guides for infra, API, tutor, platform and frontend | Engineering | Proposed | Approved scoped design and local prerequisites. |
| B02 | Test strategy, traceability and acceptance evidence | Engineering | Proposed | Requirements, governance and contracts. |
| O01 | Operational, backup/restore and rollback readiness | Operations | Proposed | Approved design and separately authorised execution. |
| O02 | Learner release and assessment readiness | Operations | Proposed | Accepted implementation, operational and governance gates. |
| M01 | Cost baseline and commercial model | Commercial | Deferred | Evidence from development and operational design; no pricing invented. |

## 6. Dependency sequence and development-ready gate

**Recommended order:** (1) agree structure → (2) vision and scope → (3) experiences and governance constraints → (4) reconcile approved architecture and decide ADRs → (5) specifications → (6) data and contracts → (7) local build and test guides → (8) local implementation after separate approval → (9) release evidence and commercial decisions when informed. This is dependency-led: revisit an earlier decision when later design reveals a conflict; do not treat the folder order as a rigid waterfall. PMO and governance run throughout.

**Proposed design-ready exit:** All Academy requirements have been captured in the vault and the Founder accepts the selected scope, reconciled architectures and necessary ADRs; required specifications describe behaviour and acceptance criteria; data and contracts cover that scope; governance, security and ethical obligations are traced to controls and evidence; local build/test instructions and owners are sufficiently defined; blocking decisions and risks are resolved or explicitly accepted. The final gate criteria remain for Founder approval. Passing a design gate does not itself authorise a product push, deployment or learner release.

## 7. Decisions, risks and drift

| ID | Type | Current position / impact | Next action |
|---|---|---|---|
| D-001 | Decision | Founder approved the structure in §4 and authorised relocation of worked material and archiving of other Academy legacy files. | Retain history and reconcile paths; future document work needs its own authorisation. |
| D-002 | Decision | Retention of existing users, entitlements and enrolments remains deferred; Founder identified three paid AG users. | Assess sources and obligations later under authorised scope. |
| D-003 | Decision | Fresh local database selected as direction; exact topology and safe production replacement remain undesigned. | Resolve during data/architecture work; no reset now. |
| D-004 | Decision | Founder selected fresh product development; existing code and audits are lessons learned, not the default codebase to repair. | Complete all Academy vault requirements before development; reconcile affected locked documents under controlled amendment. |
| D-005 | Decision | First production release is intended to support both direct B2C and organisation-sponsored B2B learners, AG and FDE together, and AG/FDE FQP access and qualification workflows. | Define scope, candidate and learner journeys in detail; preserve approved account and privacy boundaries and FQP selection. |
| D-006 | Decision | Organisations can self-register with safeguards; Quintuple will verify the organisation and the registrant’s authority using suitable information, potentially including registration details, PAN or GST where applicable. Before verification they can explore Academy free access; organisation paid actions and user invitations require verification. | Define verification workflow and statuses, evidence and alternative routes, privacy, retention, initial owner authority and abuse controls; preserve the locked Authorization Architecture. Do not assume PAN/GST are mandatory for every organisation. |
| D-007 | Decision | Email verification is required to view Academy/product and programme information or begin the first two lessons of each of AG and FDE; free lessons include text and prepared English audio, without AI tutor access. B2C self-registration uses email verification. Organisations require additional information, with a Founder-directed 24-working-hour verification timeline starting when required information is submitted. | Distinguish personal email verification from organisation verification; define working hours, exception handling, verification evidence and operations. The timeline is a direction, not a demonstrated service level. |
| D-008 | Decision | For verified organisations the 25-seat quote threshold applies to each new request, not accumulated purchases: up to 25 seats use standard Razorpay rates; requests above 25 require a quote. Count learner seats, not programme entitlements: 15 learners with both AG and FDE count as 15 seats, while entitlements determine cost. | Define quote acceptance, payment and operational controls; pricing remains open. A quote does not guarantee a discount. |
| D-009 | Decision | One B2B invitation for a learner may carry selected AG and FDE entitlements and reserves one learner seat; invitations expire after seven days, and cancellation or expiry before acceptance releases the reservation. | Reconcile bundled seats and programme-specific credits with locked authorization; define expiry time, notification, acceptance and resend behaviour. |
| D-010 | Decision | One organisation learner seat may carry multiple programme entitlements; on removal from AG alone, assess the AG entitlement and credit separately while FDE remains active. | Reconcile this direction with the locked programme-specific seat and credit rules before implementation; the exact bundled-seat accounting and valuation remain open. No silent amendment. |
| D-011 | Decision | First release includes English written lessons and prepared English audio; regional languages later. AG learning and FDE written learning can be accessed on mobile and desktop; FDE application-building, testing and related work require a desktop or laptop. | Define device support and tests; audio production, listening, provider rights and processing checks remain release dependencies. |
| D-012 | Decision | An authorised organisation member may nominate experienced staff; after Quintuple accepts a nomination for the relevant selection/FQP pathway, complimentary access covers AG, FDE and both FQPs. Allowance is based on total eligible paid learner seats, including unassigned seats: below 10 = 0; 10–24 = 1; 25–49 = 2; 50–74 = 3; 75–99 = 4; 100–124 = 5 and one more at each subsequent 25-seat boundary. If the allowance reduces, Quintuple reviews before changing faculty access. | Define eligible-seat lifecycle, reduction notice and active assignments. Access does not automatically appoint or qualify Quintuple faculty or assessors; retain applicable selection, FQP, supervision and assignment requirements. |
| D-013 | Decision | AG may be purchased separately. For both B2C and B2B, FDE learner purchase requires the AG + FDE learner bundle. Buying both does not itself make AG a prerequisite to starting FDE; FDE learner prerequisites remain open. | Define entitlement and pricing details and preserve separate approved FDE FQP entry routes; reconcile bundled seats with locked authorization. |
| D-014 | Decision | For a custom B2B quote, an authorised organisation user reviews and accepts it; by default Quintuple manually verifies invoice-basis payment receipt before approving invitations. | Define the approval and activation workflow, exception handling and any separately approved credit terms. No automatic discount. |
| D-015 | Decision | Hybrid support: the AI tutor helps paid users with simpler support; Quintuple handles complex issues such as payment, access and AI errors. Free users can raise support requests without AI tutor access; in-Academy support requests and appropriate email notifications or follow-up are included. | Define channels, routing, escalation, accessibility, personal-data limits and response commitments. |
| D-016 | Decision | Use a published Quintuple working calendar for the 24-working-hour organisation verification timeline. If review exceeds the timeline or information is missing, notify the organisation; paid actions and invitations remain unavailable until verification. | Define actual working hours, holidays, clock pauses, operational capacity and escalation. Do not automatically approve by timeout. |
| D-017 | Direction | Offer a learner bundle (AG + FDE) and faculty bundle options. Regular faculty applicants receive some discounted bundle rate; applicants verified as certified or practising teachers with 7+ years of teaching experience may receive a higher discount, regardless of teaching discipline. | Founder examples of prices and up-to discount percentages are illustrative, not approved rates, guarantees or automated entitlements. Define verification, eligibility, fairness and terms during commercial authoring. Existing nominated-staff complimentary access remains separate. |
| D-018 | Decision | The Founder selected completion of the full AG programme, including formal requirements, before starting AG FQP study. Experienced technical entrants can access FDE FQP through the applicable application and practical pre-check without completing FDE; Quintuple may recommend FDE but not require it for that route. | Controlled reconciliation is needed: the locked AG FQP qualification proposal permits FQP study after required AG learning before certificate issuance and requires formal components before role qualification. Define access after formal completion but before certificate issuance; do not silently amend. |
| D-019 | Decision | Offer an AG faculty bundle combining AG programme and AG FQP; a suitable FQP-only route may be available to candidates who have already completed AG. Eligible experienced technical candidates can obtain FDE FQP without buying the AG + FDE learner bundle after the applicable pre-check. | Define access sequencing, FQP-only eligibility and commercial terms; purchase or nomination does not confer qualification or assignment. |
| D-020 | Decision | Self-funded faculty applicants should pay after Quintuple confirms eligibility for the selected pathway and any claimed experience-based discount. Teacher verification may use suitable evidence of certification or practice and duration; a single prescribed certificate is not mandatory. | Define verification, minimal evidence and retention, accessible alternatives and how AG + FQP bundle purchase works before AG completion; teaching experience does not replace pathway selection or FDE technical entry checks. |
| D-021 | Decision | Free-lesson progress carries forward after purchase within the same account and programme version; learners can purchase without completing the free lessons. | Define preview and paid entitlement transitions, programme-version handling and safeguarding the separate B2C/B2B account boundary. |
| D-022 | Decision | Paid access is valid for one year per programme, starting when the learner starts enrolment in that specific paid programme; free lesson views do not activate paid access. A sponsored learner must accept an invitation first, and AG FQP remains subject to its prerequisite. Earned certificates remain independently accessible after content and tutor access expire; renewal or re-enrolment is available by learner or authorised organisation choice, not automatic renewal. | Define activation mechanics, expiry reminders, renewal cost and progress treatment; preserve B2B earned-certificate retention and separate account boundaries. |
| D-023 | Decision | Learners remain on their enrolled programme version unless an approved transition is arranged; an approved necessary correction may be applied to the existing version with a change record and appropriate notice. Relevant saved place and progress resume across supported devices within the same account. | Define permissible correction, fairness, version change, support and accessible recovery; FDE application-building and testing still require a desktop or laptop. |
| D-024 | Decision | Quintuple may provisionally accept an eligible candidate to purchase an AG + AG FQP faculty bundle before AG is completed; FQP study unlocks only after the AG prerequisite is met. | Define conditional eligibility, programme-specific validity start and access conditions. Provisional acceptance, purchase and FQP study do not confer role qualification or assignment. |
| D-025 | Decision | An organisation may temporarily suspend a learner as a distinct action from formal removal; suspension alone does not trigger credit calculation. | Define authorised roles, valid reasons, notice, access, restoration and expiry, without silently changing formal removal or credit rules. |
| D-026 | Decision | FDE learners may change industry scenario through a controlled process explaining consequences before confirmation and preserving evidence; existing progress must not be silently deleted. | Define timing, project impact, assessment evidence and fairness under approved programme content. |
| D-027 | Decision | FDE learners may revise project ZIP submissions before formal review; later corrections use an approved traceable process. | Define version history, assessment evidence cutoff and corrections without undermining feedback or challenge rights; fictional project and human-assessor controls remain. |
| D-028 | Decision | Provide a request route to Quintuple for account correction or deletion; verify identity and review applicable retention and sponsored-record boundaries before acting. | Privacy/legal review must determine applicable rights, retention, response process and accessibility. No blanket immediate deletion or blanket retention claim. |
| D-029 | Decision | Integrate approved lesson activities into the learning experience after relevant teaching, with suitable instructions and progress recording; formative practice permits learning and retry. | Retain programme-specific authored teaching-response patterns and disclose any reasonable safeguards; formal assessment and reassessment rules remain separate. |
| D-030 | Decision | Include all approved FDE industry scenario packs in the first release. Use the learner's industry to suggest a scenario and permit free choice. | Validate each pack for release and preserve the controlled scenario-change and project-evidence rules. |
| D-031 | Decision | Programme learning content is online-only initially. | Consider offline access later; connectivity and accessibility requirements remain to be specified. |
| D-032 | Decision | After disclosed prerequisites are met, learners can start the AI-conducted Professional Review within an available assessment window; the review is recorded and an assigned approved human assessor decides. | Define readiness, window availability, interruptions and routing; preserve programme-specific approved assessment and faculty authority. This is distinct from scheduled Tutor-led Learning Sessions. |
| D-033 | Decision | Learners should be able to inspect and request correction or removal of applicable saved tutor learning context. | Saved memory is distinct from conversations and formal assessment records; implement governed privacy, retention and correction rules without assuming unrestricted deletion. |
| D-034 | Decision | First-release accessibility aims include readable text, keyboard navigation, screen-reader-friendly structure and written content alongside audio. | Define detailed acceptance criteria, accommodations and testing; this is not a claim of compliance or completed testing. |
| D-035 | Decision | Academy provides a scoped work area for assigned Quintuple faculty and assessors; Quintuple assigns an approved assessor before formal review evidence is collected. | Define role-specific workflows, access, assignment, availability, supervision and fallbacks; organisation authority cannot appoint Quintuple assessors. |
| D-036 | Decision | Academy records the FDE submitted ZIP and audit packet; assigned faculty or assessors conduct the OpenCode-assisted audit locally. Learners submit evidence of at least one actual application run or test for independent human review. | Define authorised handoff, acceptable evidence, versioning and review; no Academy coding agent, mandatory live demo or automatic certification is implied. |
| D-037 | Decision | Provide formal outcome and feedback in Academy, with a route for challenge or reassessment under disclosed rules. Organisations may see authorised sponsored status, final outcome and certificate status, but not underlying raw answers, private tutor chats or faculty notes by default. | Define workflow, notices, accessibility, assessment evidence and timelines without changing the approved privacy and assessor boundaries. |
| D-038 | Decision | Organisation relationships and other potential conflicts of interest are disclosed and reviewed by Quintuple before assignment; reassign where necessary. No one assesses their own submission. | Define fair review, recording, recusals and alternatives; organisation nomination does not confer Quintuple faculty or assessor authority. |
| D-039 | Decision | Record significant governed events such as access and role changes, entitlements, payment decisions, assessment assignments and outcomes, and approved sensitive access; do not put all private tutor chats into general audit logs by default. | Define event scope, minimisation, access, retention and assessment evidence separately. |
| D-040 | Decision | Verify AI and audio providers' identity, terms, rights, processing location, data handling and suitability before use. India is the target for learner-data storage and AI processing; the in-principle US/EU exception is limited to fictional educational project processing, not learner records or review conversations. | Verify the actual provider, data flows and terms before use; no provider or deployment is approved by this entry. |
| D-041 | Decision | Define and review privacy and retention rules before production release, covering account, learning, assessment, support and verification records; maintain an incident process with ownership, severity, actions and communications. | Set retention and notification rules with qualified legal/privacy review; do not invent statutory deadlines. |
| D-042 | Decision | Founder chose to back up the previous system without testing or performing a restore, given the fresh rebuild. No backup, restore or production action is authorised or claimed here. | The recoverability of an untested backup is unknown. Founder clarified this no-restore-test decision applies only to the previous system; decide the new production database recovery and testing approach before release. |
| D-043 | Decision | Sensitive privileged support access uses minimum necessary scope for a defined purpose, is recorded and removed when no longer needed; learner approval is the default with controlled exceptional grounds. | Define approval, emergency exceptions, notifications and access expiry consistently with the locked authorization architecture. |
| D-044 | Decision | Use mock/synthetic users and data for UAT; if UAT succeeds and all release gates are met, Academy may open broadly rather than require a named real-user pilot. | Specify acceptance, separate deployment authorisation and release gates; synthetic UAT does not establish real-learner outcomes or production-environment readiness. |
| D-045 | Decision | An onboarding wizard is the first experience after sign-up for every user; the relevant personalised home follows on sign-in. Include a short guided introduction within onboarding and use onboarding to guide and funnel users towards relevant recommendations and meaningful personalisation. | Keep wizard requirements ongoing throughout Academy authoring: only after the full requirements are captured decide, for each user, what information is needed, why and how it is used. Define role-specific paths, verification ordering, accessibility, privacy, choices and continuity; do not assume fields, mandatory data or completion rules. Preserve email verification and organisation verification boundaries. |
| D-046 | Decision | Present written teaching, prepared audio, relevant activities and paid tutor access as one coherent lesson experience; show lesson/module status, activity completion, upcoming requirements and separately the formal assessment and certificate status. | Specify device behaviour, free versus paid access, clear progress definitions and accessibility; progress alone does not imply qualification. |
| D-047 | Decision | When the tutor cannot resolve an issue, it should say so honestly and offer an appropriate next step such as another explanation, approved practice, Quintuple support or faculty escalation. | Define routing and privacy under the approved tutor and support architecture; no promise of an immediate human response. |
| D-048 | Decision | Use balanced in-Academy reminders and governed email notifications with appropriate preferences; distinguish essential account and assessment notices from optional engagement. | Define categories, frequency, preference handling, delivery and privacy controls. |
| D-049 | Decision | Provide an organisation home with verification status and next actions, seats, invitations and sponsored-learner progress appropriate to the representative's authorised role. Verification states should clearly communicate information needed, review, requests for more information and verified status. | Define permissions, state transitions and notifications; organisation paid actions and invitations remain unavailable until Quintuple verification, with no timeout auto-approval. |
| D-050 | Decision | Guide authorised verified organisation representatives through selecting programme entitlements and entering learner details for invitations; show reservation, status and seven-day expiry. A sponsored learner uses the invitation to create or access a separate B2B account and complete relevant onboarding. | Define payment/approval prerequisites, specific details, bulk needs, identity exceptions and ordering of verification, acceptance and onboarding. Preserve separate B2C and B2B accounts and email boundaries. |
| D-051 | Decision | Faculty and assessor home shows only authorised assignments and actions; faculty candidates can see application, eligibility review, prerequisites, FQP progress and qualification as distinct stages. | Define role-specific tasks, privacy, role qualification and assignment; nomination or qualification alone does not grant broad learner access. |
| D-052 | Decision | Organisation representatives can see their faculty allowance, nominations and high-level pathway status, with information shared according to authorised scope and privacy rules. Quintuple controls selection, qualification and assignment. | Define statuses, what can be shared and access by role; organisation nomination is not appointment of faculty or assessors. |
| D-053 | Decision | Provide an assessment-readiness checklist showing completed and outstanding programme requirements and the next available action. Before Professional Review, explain purpose, AI involvement, recording, evidence use and human assessment, and request acknowledgement of disclosed rules. | Define reliable programme-specific criteria, accessible disclosure and acknowledgement; legal basis and wording require review. Readiness is not a pass or certificate. |
| D-054 | Decision | If a Professional Review is interrupted, preserve recorded evidence where possible, inform the learner and route the case under a fair interruption policy rather than automatically failing a technical interruption. | Define resumability, integrity, privacy, reassessment and human oversight; do not promise evidence recovery in every failure. |
| D-055 | Decision | Users can view their in-Academy support requests and status, with appropriate email follow-up. | Specify status visibility, routing, privacy and accessibility; no unapproved response-time promise. |
| D-056 | Decision | Provide clearly separated role-specific areas to users with multiple authorised roles, with information and actions restricted to the active authorised context. | Define context selection and enforcement; no automatic role grant or B2C/B2B account merging. |
| D-057 | Decision | Communicate relevant important changes through in-Academy notices and email where appropriate, with action or impact explained. On paid access expiry show status and the available elective renewal route while retaining access to earned certificates under applicable rules. | Distinguish essential notices from optional reminders; define delivery, expiry, renewal pricing and prior-progress treatment. No automatic charge. |
| D-058 | Decision | An expired invitation gives a clear message directing the learner to their organisation representative; a payment-success/access-delay issue shows the status known to Academy and routes to Quintuple for investigation rather than asking for immediate repeat payment. | Define resends, new reservations, payment reconciliation and exceptional cases; retain seven-day expiry and payment controls. |
| D-059 | Decision | Offer appropriate faculty escalation with an explanation of what will be shared and what happens next; if evidence cannot be assessed, explain and direct the learner to the next permitted action. | Define sharing, routing and capacity; ordinary tutor chats are not automatically sent to faculty, and unable-to-assess is not an automatic pass or fail. |
| D-060 | Decision | Provide an appropriate route to correct onboarding information, with straightforward edits where permitted and Quintuple review where identity, verification or records require it. Explain recommendations concisely and let users explore other eligible options. | Exact onboarding information and correction rules remain open until requirements authoring is complete; recommendations cannot bypass eligibility or alter programme order. |
| D-061 | Decision | When tutor or audio is unavailable, explain the affected capability and preserve other available authorised content where possible, with support where useful. | Define and test degraded-service behaviour; do not promise availability irrespective of service or entitlement. |
| D-062 | Decision | Founder acts as accountable governance owner initially, with documented responsibilities and specialist advice when needed; necessary independent assessment and qualified review remain separate. | The Founder answered “1” to question 1, interpreted as the first option; confirm if that interpretation is incorrect. Define delegation, conflicts and cover as Academy grows. |
| D-063 | Decision | Before collecting a category of personal information, document its purpose, necessity, access, retention and protection. Do not design tutor personalisation to seek health or other highly personal information; respond respectfully and provide appropriate support guidance if unexpectedly disclosed. | Define category-by-category lawful handling, minimisation, sensitive-disclosure response, retention and escalation through privacy/legal and tutor-design review; onboarding fields remain undecided. |
| D-064 | Decision | Present AI-generated observations to faculty with learner evidence, AI interpretation and uncertainty clearly distinguished; humans can inspect supporting evidence and disagree. | Preserve approved learning architecture, assigned access and independent human judgment. |
| D-065 | Decision | Assess AI provider or model changes against approved use, data handling, quality and safety before adoption and keep a change record. | Specify monitoring, testing and approval, including provider-initiated changes; no provider or model is approved by this decision. |
| D-066 | Decision | Record governance exceptions with reason, risk, approver, duration and review or expiry; do not waive obligations that cannot lawfully or safely be waived. | Define authority and escalation consistent with locked architectures; an exception does not silently amend them. |
| D-067 | Decision | Before release, identify applicable compliance obligations, map them to controls and obtain appropriate qualified review rather than make unsupported claims. | Scope applicable jurisdictions, ownership, evidence and review; specific legal requirements and deadlines remain unverified. |
| D-068 | Decision | Grant Quintuple personnel access based on an approved role and current need, review it periodically and promptly remove or adjust access when the role or assignment ends. | Define access register, owners, review frequency and offboarding process consistently with locked authorization. |
| D-069 | Decision | Limit assessment evidence to the learner and authorised assigned personnel as appropriate, record sensitive access and retain evidence under an approved policy. | Define learner visibility, reviewer access and applicable retention with privacy/legal review; sponsors do not receive raw answers by default. |
| D-070 | Decision | Collect only suitable verification evidence needed for the relevant decision; restrict access and define retention and deletion rules before use. | Establish acceptable alternative evidence, lawful handling, retention and deletion processes; do not assume fixed documents or indefinite retention. |
| D-071 | Decision | Record and assess potential security or privacy incidents, contain immediate risk where safe and escalate to the accountable owner without waiting for a complete root-cause finding. | Define severity, response, evidence, qualified support and notification obligations after legal review; no deadlines assumed. |
| D-072 | Decision | Clearly identify AI interactions and explain purpose, relevant human review and important limitations at appropriate points, including before recorded Professional Reviews and faculty-reviewed sessions. | Define readable accessible disclosures and review legal basis; do not imply the learner is interacting live with faculty. |
| D-073 | Decision | Maintain a practical governance-readiness checklist linking required controls to owners, evidence and decisions before release. | Define criteria, evidence, independent/qualified review where needed and acceptance authority; a checklist alone is not proof of compliance. |
| D-074 | Decision | Provide a route for learners to raise unfair-treatment concerns for human review and receive an outcome. Faculty and assessors can disclose conflicts, insufficient evidence or other assignment concerns to Quintuple before proceeding. | Define appropriate routing, review authority, fairness, reassignment, communication and timelines; formal challenges remain subject to programme rules. |
| D-075 | Decision | Test tutor quality before release using representative uncertainty, inappropriate request, inaccuracy and escalation scenarios; review failures and fixes. Assess and contain serious post-release AI quality or safety issues, including disabling affected capabilities if necessary and communicating appropriately. | Define test cases, acceptance, incident authority, safe restoration and evidence; synthetic testing does not establish real-learner outcomes. |
| D-076 | Decision | Define and disclose permitted product-improvement uses of learner information, minimise data, restrict access and review proposed new uses before adoption. Model training with learner information is not approved by this decision and requires a separate decision and provider, privacy and legal review. | Map data uses and actual provider terms; do not infer consent or training permission. |
| D-077 | Decision | Provide a clear notice and route for users to request access, correction or deletion, subject to applicable identity checks, rights and retention obligations. | Qualified review determines applicable rights and deadlines; no unconditional deletion promise. |
| D-078 | Decision | Review relevant governance controls when a programme, provider, data use or material workflow changes and periodically thereafter. | Define ownership, frequency, change triggers and evidence; do not treat a locked document as evidence of permanent compliance. |
| D-079 | Decision | Organisation experience distinguishes learner-seat counts from the AG and FDE programme entitlements carried by those seats. If AG alone is removed, the learner retains the same seat while FDE remains active; assess AG credit separately. | Reconcile with locked programme-specific seat architecture; count learners for the per-request quote threshold, not programme entitlements. |
| D-080 | Decision | When the final programme entitlement is removed, end that learner's active seat allocation and assess the removed programme's credit under its rules. | Define allocation reuse separately from credit value, lifecycle and accounting; no automatic new bundled entitlement is implied. |
| D-081 | Decision | Returned credits remain programme-specific; two half credits for the same programme can combine into one full programme credit. An FDE credit may contribute to an eligible AG + FDE learner bundle, but does not by itself grant standalone FDE learner purchase or access. | Reconcile programme-specific credit and multi-entitlement seats under controlled amendment; pricing, valuation and exact credit application remain open. Do not automatically include an AG entitlement. |
| D-082 | Decision | For AG FQP study, verify completion of all AG programme requirements, including formal components; certificate issuance may follow separately if administrative processing is pending. | Propose a controlled amendment to the locked AG FQP proposal, which allows earlier FQP study; define evidence, authorised verification and access gating without implying qualification or assignment. |
| R-001 | Risk | Reusing legacy design or silently changing locked architecture may create conflicting authority. | Reconcile case by case; ADR plus approved amendment where needed. |
| R-002 | Risk | Workbook and manual Markdown snapshots can diverge. | Update both deliberately and record snapshot date. |
| R-003 | Risk | A fresh model or mistaken identity mapping could compromise paid-user continuity or required historical records. | Inventory and verify records; the Founder declined restoring or testing the previous-system backup. Untested recoverability is a risk; decide new-production recovery and rollback requirements before cutover. |

These are initial executive items, not a complete risk assessment; detailed records belong in the workbook. Reconcile IDs and fields when adding or editing workbook records. A risk without a rating is **unassessed**, not low.

**Drift protocol:** identify the conflicting statements and their sources; record impact, owner and proposed resolution; consult the Founder for material scope or approval changes; amend the appropriate authority under its governance; then update workbook, index and dashboard together. Never change approved architecture merely by changing a PMO status.

## 8. Maintenance and next action

At each PMO review: update detailed records in Excel, confirm source evidence, update the master inventory when documents are created or approved, refresh the Markdown dashboard manually and date the snapshot. Protect sensitive personal, payment and credential data. No cross-system connection or automatic refresh is implied.

**Immediate next authoring:** map conflicts and propose controlled architecture and programme reconciliation, using the [[academy-governance-ethics-privacy-security-requirements-v0.1|approved governance requirements]], [[academy-user-experience-and-journeys-v0.1|approved journeys]], [[academy-product-scope-and-first-release-boundary-v0.1|approved scope]] and existing locked authorities. The authorised folder reorganisation does not approve substantive architecture changes, infrastructure or development.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created proposed hybrid Academy master index, baseline inventory, sequence, source authority, risks and readiness controls. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the hybrid PMO baseline and clarified that Academy builds on an existing launched MVP. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the target folder structure; controlled migration remains separately scoped. |
| v0.1 | 2026-11-23 | Registered the drafted product definition and vision for Founder review; scope remains separate. |
| v0.1 | 2026-11-23 | Recorded Founder approval of product definition and vision; scope remains a separate next work unit. |
| v0.1 | 2026-11-23 | Recorded fresh-development direction, authoring-first constraint and intended B2C/B2B first-release support. |
| v0.1 | 2026-11-23 | Recorded Founder-authorised Academy folder reorganisation and archive; product development remains paused. |
| v0.1 | 2026-11-23 | Recorded Founder decision for B2B organisation self-registration; detailed verification and onboarding design remain open. |
| v0.1 | 2026-11-23 | Recorded Founder direction for self-service safeguards and Quintuple verification; timing, evidence and controls remain open. |
| v0.1 | 2026-11-23 | Recorded Founder decision that unverified organisations may explore free access but paid actions and user invitations require verification. |
| v0.1 | 2026-11-23 | Recorded Founder-selected B2C and B2B free access, no tutor access, and organisation verification timeline; operational detail remains open. |
| v0.1 | 2026-11-23 | Recorded 24 working hours for verification and Founder-selected standard versus quoted B2B seat-purchase conditions; prices and threshold details remain open. |
| v0.1 | 2026-11-23 | Clarified Founder decision that the 25-seat purchase threshold applies to each new request, not cumulative existing seats. |
| v0.1 | 2026-11-23 | Recorded Founder approval of a seven-day B2B invitation expiry; detailed mechanics remain open. |
| v0.1 | 2026-11-23 | Recorded first-release programme, account, verification, multi-entitlement seat, complimentary faculty, language, audio and device directions; noted decision-boundary ambiguities and architecture reconciliation. |
| v0.1 | 2026-11-23 | Recorded Founder clarification of email verification, bundled-seat counts and credits, faculty allowance and nomination, and FDE device boundary. |
| v0.1 | 2026-11-23 | Recorded seat allowance lifecycle direction, FDE bundle purchase condition, invoice verification, hybrid support and pending verification handling. |
| v0.1 | 2026-11-23 | Recorded learner and faculty bundle direction, illustrative-only discounts, qualification prerequisites and verification/support decisions. |
| v0.1 | 2026-11-23 | Recorded confirmed faculty bundle, AG and FDE FQP entry and teacher-verification decisions; flagged AG FQP locked-content reconciliation. |
| v0.1 | 2026-11-23 | Recorded free text/audio and progress, one-year paid access, version and cross-device continuity, and conditional AG faculty bundle entry. |
| v0.1 | 2026-11-23 | Recorded programme-specific one-year activation, certificate access and renewal, governed corrections and in-Academy support. |
| v0.1 | 2026-11-23 | Recorded programme activation, elective renewal, bundled invitations, temporary suspension, FDE scenario/ZIP changes and account request route. |
| v0.1 | 2026-11-23 | Recorded first-release practice, FDE scenario, online access, Professional Review, tutor memory and accessibility directions. |
| v0.1 | 2026-11-23 | Recorded faculty work area, assigned human assessment, FDE audit evidence, feedback and conflict-of-interest scope. |
| v0.1 | 2026-11-23 | Recorded audit, provider, privacy, incident, support-access, synthetic UAT and previous-system backup directions; future recovery requirements remain to clarify. |
| v0.1 | 2026-11-23 | Registered consolidated product scope and first-release boundary draft for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval and lock of product scope; experience journeys are next. |
| v0.1 | 2026-11-23 | Recorded onboarding, learner experience, notification and previous-system-only backup-test clarification. |
| v0.1 | 2026-11-23 | Recorded organisation, sponsored learner, faculty and assessor experience directions. |
| v0.1 | 2026-11-23 | Recorded assessment readiness, disclosures and interruption, support tracking, role context, notices and expiry experience. |
| v0.1 | 2026-11-23 | Recorded journey exceptions and registered the user experience and journeys draft for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval and lock of experience journeys; governance requirements are next. |
| v0.1 | 2026-11-23 | Recorded initial governance, privacy, AI, exception and compliance directions; Founder response 1 interpreted as first option. |
| v0.1 | 2026-11-23 | Recorded governance access, evidence handling, incident response, AI disclosure and release evidence directions. |
| v0.1 | 2026-11-23 | Recorded fairness, tutor quality, improvement-use, information request and ongoing review directions; registered governance requirements draft. |
| v0.1 | 2026-11-23 | Recorded Founder approval and lock of governance requirements; controlled architecture reconciliation is next. |
| v0.1 | 2026-11-23 | Recorded multi-entitlement seat, programme-credit and AG FQP study-gate clarifications for controlled reconciliation. |
