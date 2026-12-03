---
title: "Academy — Experience Epic Map and Founder Validation Plan"
type: vertical-kb
status: draft
version: v0.1
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-local-and-epic-planning-baseline-v0.1]]", "[[academy-experience-coverage-and-handoff-review-v0.1]]", "[[academy-frontend-major-pages-and-persona-navigation-v0.1]]", "[[academy-product-scope-and-first-release-boundary-v0.8]]", "[[academy-build-design-repository-and-local-baseline-proposal-v0.1]]", "[[academy-test-and-readiness-gate-plan-v1.1]]"]
tags: [academy, product-experience, epics, handoff, founder-validation, draft]
---

# Experience epic map and Founder validation plan

> **Draft mapping for Founder review, not an approved delivery contract.** At the Founder's request this maps the existing experiences and shared modules to the B2C, B2B, complete-platform and continuity epics and proposes evidence for his internal validation. The four-epic mental model and [[academy-infrastructure-local-and-epic-planning-baseline-v0.1|local/AWS planning baseline]] are recorded at their approved discussion scope; the detailed placement and proposed checks below are **recommendations**, not new Founder decisions. No dates, resources, product tests, development, deployment, migration, DNS change or public release are authorised or claimed by this document. Publication does not approve it.

## 1. Mental model and recommendation

Build the planned Academy in substantial parts, deploy each completed part to a **restricted AWS validation environment**, and let the Founder experience and validate it before continuing. This is not a plan to release B2C publicly and wait for market feedback before deciding B2B. Epic 3 completes the intended platform and prepares the separately approved public release; Epic 4 is continuity and improvement after production. The validation plans below are **proposed checklists**, not proof of completed acceptance.

**Recommended shape:** one integrated, modular Platform, one initial PostgreSQL database with logical ownership and restricted cross-module access, and a separate Infra repository; vault and approved programme sources remain separate. API remains within Platform under [[academy-api-platform-repository-decision-v1.0|D-606]]. Modules are responsibilities and boundaries, not automatically new servers, databases, repositories, personas or permissions. Configure separately governed environments and release only scoped functions; reuse visual patterns while independently checking identity, role, resource and action.

The full destination inventory and referenced approved static visuals are in [[academy-frontend-major-pages-and-persona-navigation-v0.1|the major-page inventory]] and [[academy-experience-coverage-and-handoff-review-v0.1|coverage/handoff review]]. An image is not an implemented state or a complete journey; the latter review also records open defects and local missing-image caveats. The inventory labels lessons **S06** and Lumi **S07**, although the Founder previously called lesson concepts S07; no renumbering is intended.

## 2. Proposed epic allocation — shared and direct learner

**Key:** E1 = B2C and its required foundations, E2 = B2B additions, E3 = complete platform/final-release preparation, E4 = post-production continuity. An E1/E2 item means the relevant context in that epic, not every role, state or feature. Work can be prepared earlier; destination groups need not become separate pages. A label is a proposed allocation, not evidence of implementation or a promise of a public feature.

| Group | Proposed timing / role | Dependency or outstanding decision |
|---|---|---|
| S01 Login, registration and recovery | **E1:** direct account; extend organisation contexts in E2 and platform roles in E3. | Authentication and recovery method, address handling and safe failure; no account-existence disclosure. |
| S02 Email verification and invitation entry | **E1:** direct verification; **E2:** sponsored invitation entry. | Email verification before Academy/programme information and free lessons; pending, expired and verified distinct. Invitation order and recovery remain open. |
| S03 Persona home and navigation | **E1:** direct learner; adapt for E2 and E3. | All four personas are intended to be contextually available, subject to per-action controls and controlled charter reconciliation. Direct accessible navigation remains necessary. |
| S04 Programme discovery/details | **E1:** direct discovery and permitted preview. | Verification gate, approved programme content, AG/FDE prerequisites and accurate availability. |
| S05 My learning | **E1:** direct enrolment, preview, progress and access; **E2:** scoped sponsored account. | Same-account continuity only; entitlement, paid validity, expiry, unknown and blocked states. |
| S06 Lesson and prepared audio | **E1:** direct AG/FDE learner experience; **E2:** reuse where sponsored and entitled. | Authoritative written content, separately approved prepared English audio, verified entitlements, progress and accessible alternatives; actual audio/QC remains required for learner release. |
| S07 Lumi interaction | **E1:** relevant direct learning and navigation; **E2:** scoped sponsored equivalent. | Paid teaching requires entitlement; free-preview navigation/introduction is non-teaching and needs charter reconciliation. User, persona, source, tools and trace checked independently. |
| S08 Practice and FDE scenario work | **E1:** direct formative practice and applicable FDE paths; **E2:** reuse where permitted. | Formative work distinct from formal assessment; scenario selection/change and external work safeguards. |
| S09 Assessment and evidence | **E1:** direct assessment and protected intake; **E2:** sponsored reuse. | Assigned human assessment and evidence workflows need usable minimal authorised support before an end-to-end validation, even if the wider platform UI is E3. |
| S10 Professional Review | **E1:** direct applicable review; **E2:** sponsored reuse. | Recorded AI-conducted text interaction, notice and interruption states; independently assigned human makes formal assessment. |
| S11 Results, feedback and certificates | **E1:** direct learner outcome and certificate states; **E2:** sponsored equivalent. | Actual human outcome, verified completion and issuance are distinct; accessible earned-certificate continuity requires its separately designed mechanism. |
| S12 Orbi support | **E1:** learner support and independently accessible route; expand contextual support in E2/E3. | Actual case creation, consent/exception and human capacity need evidence. A visual is not a service. |
| S13 Account and optional memory | **E1:** direct context, preferences and optional memory; extend E2/E3 contexts. | Memory inspection, correction/removal and stop controls separate from mandatory records; no account merge. |
| S14 Privacy, governance and notices | **E1:** applicable direct-user information and request routes; extend E2/E3 by scope. | Actual notices, consent, retention, authorised handling and governance review remain open. |
| S15 FQP candidate pathway | **Placement open:** candidate direct/FQP experiences could start in E1; organisation nomination is E2; platform qualification/assignment work is E3. | Founder to decide whether full self-funded candidate validation belongs in E1 or before final release. FQP remains in intended complete release; AG FQP study requires verified full AG completion, while the experienced FDE pathway has distinct entry rules. Nomination, selection, qualification and assignment are separate. |
| S16 Guided onboarding | **E1:** direct account; **E2/E3:** sponsored, representative and platform contexts. | Onboarding follows login for each user type; verification, invitation and returning-user order, fields and re-entry are open. |

### Direct commercial — C IDs here are not S11 result-image C IDs

| Group | Proposed timing | Dependency or outstanding decision |
|---|---|---|
| C01 Plans, pricing and direct selection | **E1** | Approved prices, taxes and pre-commitment terms remain open; present accurate AG/eligible bundle rules without inventing an offer. |
| C02 Checkout and payment | **E1** | Payment sandbox for internal validation; success, pending, uncertain and failure need independently verified evidence before entitlement. Real provider, terms and live payments are separate. |
| C03 Purchase, access and renewal | **E1** | Verified purchase, applicable programme validity/expiry and separately specified renewal; do not invent an automatic charge. |

## 3. Proposed epic allocation — organisation and platform

### Organisation representative — B01–B08

All are proposed **E2**, backed by the earlier shared foundations and relevant Quintuple-side operations. The [[academy-b2b-organisation-batch-review-v0.1|approved organisation batch]] is representative static direction, not the complete flow.

| Group | E2 proposed scope and dependency |
|---|---|
| B01 Organisation registration/verification | Organisation and representative authority are reviewed independently of email verification. A real reviewer-side path is needed for this journey; do not wait for a complete E3 dashboard or auto-approve a timeout. |
| B02 Organisation home | Scope persona guidance, information and actions to the authorised organisation context; no learner-private data by default. |
| B03 Seat/programme request and quote | New requests of up to 25 learners use the standard route; above 25 use a quote. Actual rates, terms, payments and authorised review remain separately decided. |
| B04 Seats, entitlements and invitations | A valid issue/queue reserves capacity for 168 elapsed hours; acceptance before expiry is distinct from issue, delivery, expiry or cancellation. Design and test concurrency, recovery and capacity. |
| B05 Sponsored learners/reporting | Show permitted facts and statuses only; do not expose private Tutor chats, raw answers or faculty notes by default. |
| B06 Suspension, removal and credit | Suspension is not removal or automatic credit. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] continues to hold affected time-limited redemption until expiry-at-commit is enforceable; E2 placement is not authority to enable the held capability. |
| B07 Faculty nomination | Nomination and eligibility do not select, qualify or appoint; candidate and reviewer path placement must be decided alongside S15/P09. |
| B08 Organisation account/support | Representative changes, notices and support need per-action authority and independently accessible help. |

### Platform operations — P01–P13

**E3** is the proposed completion of the full platform destination families and role-specific experience, represented by the [[academy-platform-operations-batch-review-v0.1|approved X01–X10 static studies]]. **Do not defer controls or actual human operations that earlier epic journeys require.** The table names minimum earlier dependencies, not an assumption that every E3 view or complete feature is built early.

| Group / final platform family | Earlier capability needed when relevant |
|---|---|
| P01 Platform home | Role-appropriate Founder validation and navigation needed in E1/E2; complete role-specific platform home in E3. |
| P02 People, organisations and accounts | E1 direct account support and E2 authorised organisation context require narrowly scoped account operations. |
| P03 Organisation verification review | E2 needs an independently authorised reviewer path and evidence/outcome handling to exercise B01. |
| P04 Roles/delegations | E1 needs controlled identities, required role checks and revocation; E2 needs representative/reviewer scope. E3 expands the role management experience without self-grant. |
| P05 Programme access/exceptions | E1 needs current entitlement and blocked/unknown states; any extension or exception remains individually authorised. E2 adds sponsored scope. |
| P06 Commercial/reconciliation | E1 needs independently verified synthetic payment/reconciliation cases; E2 adds organisation/quote/credit boundaries. Actual terms, financial roles and held redemption remain separate. |
| P07 Support/sensitive access | E1 needs a truthful support and human route; E2 adds organisation cases. Sensitive access requires learner approval by default or a controlled exception. |
| P08 Programme/content operations | E1 requires authorised published content/version lineage and appropriate correction process; author/reviewer/publisher privileges are independently assigned. |
| P09 Faculty/assessment/qualification operations | E1 assessment validation needs an appropriately assigned human decision path; E2 nomination needs selection/qualification handling. Full faculty/assessor workspaces require separate scoped design. |
| P10 Governance/privacy/policy/audit | E1 needs privacy, trace and governance safeguards; E2 extends scopes. Auditor access is separate, read-only and purpose-limited; its workspace requires separate design. |
| P11 Persona oversight and denials | E1 must retain actual denied persona requests, route through Nex/Masterpod to Founder, and keep the request denied. Later execution needs fresh checks; no approval of every routine response. |
| P12 Persona safety/continuity | E1 must safely block affected work when required permission/trace checks fail; authorised pause and Founder-approved restart remain required. E2/E3 extend capability. |
| P13 Operational reporting/communications | E1 needs minimum factual notice/dispatch status and scoped evidence; E2 adds organisation notices; sent, delivered and completed remain distinct. |

P01–P13 and S15 are not a substitute for the **separately scoped faculty/assessor and auditor workspaces**. Their detailed screens, assignment and evidence rights must be designed before their roles are needed; platform-admin status is not assessor or auditor authority. Campus and MindFleet may reuse suitable patterns under their own product and authority decisions.

## 4. Shared module and infrastructure handoffs

The grouping below follows the [[academy-build-design-repository-and-local-baseline-proposal-v0.1|approved logical Platform groupings]] and the [[academy-infrastructure-local-and-epic-planning-baseline-v0.1|local/AWS baseline]]. It does not approve a schema, runtime, version or provider. A module may support several destinations; check every operation independently.

| Shared responsibility | Minimum E1 foundation / later extension | Important evidence and boundary |
|---|---|---|
| Auth, account/context and authorisation | E1 direct users and controlled human/service roles; E2 organisation and sponsored context; E3 broader platform roles. | Trusted context, verified email, role/relationship/entitlement, reset/revocation and independent per-action checks; separate B2C and each B2B email/record. |
| Persona, governance and support | E1 Lumi/Orbi and permitted contextual persona interactions plus policy, minimised trace, denial and safe stop; extend role/context in E2/E3. | Existing charter reconciliation is controlled; AI is identified, personae cannot self-grant, stop on unavailable required checks; assigned human remains decision-maker where required. |
| Curriculum, learning and assets | E1 authorised versioned content, lessons, written/audio, progress, practice; E2 sponsored reuse. | Authored sequence, accessibility, approved English audio QC, file-boundary access and actual delivery state; draft foundation studies and placeholder personas are not final assets. |
| Assessment, qualification and certification | E1 direct learner evidence and human reviewer handoff; E2 nominated/sponsored paths; full operational views E3; FQP candidate timing open. | Disclosed assessment evidence, assignment, independent human outcome, completion and issuance remain distinct; protect private chat/answers/notes. |
| Entitlements, payments and communications | E1 direct purchase/access and factual notifications; E2 organisation seats, invitations, quote and applicable credit; expanded ops E3. | Check payment evidence, expiry and idempotency at commit; no fictitious terms or duplicate charges. Invitation issue is not acceptance. D-647 remains a hold. |
| Runtime, database, storage and deployment | E1 fresh local/synthetic setup and restricted AWS validation when authorised; E2/E3 extend same governed foundation. | OrbStack/Compose local, PostgreSQL, S3 direction and AWS service candidates from approved planning baseline; exact choices, package versions, networking, residency and cost remain to verify. No real data or paid external effects by default. |
| Operations, recovery and continuity | Minimum E1 incident/support and test-data protection; expand E2/E3; E4 operate and improve. | Defined responsible humans, logs without unnecessary secrets, backup and a tested restore, safe change, cost visibility and actual recovery objectives before public release. |

## 5. Proposed Founder-validation evidence — not yet executed

Each epic should be reviewed on the **actual restricted AWS deployment** after locally verified build and applicable separate deployment authority, not merely on mockups. Use fictional people, synthetic records and sandboxed external effects unless separately authorised. Founder may review the experience directly; qualified human review and operational evidence are separate where required. Failed required controls or unknown state should block affected interaction rather than produce a false success.

| Stage | Candidate walkthroughs for the Founder | Supporting evidence / open prerequisites |
|---|---|---|
| **E1** | Direct account: sign in/onboard and verify email; view allowed discovery; follow preview and entitled learning, practice, evidence, human-review/result and support examples; inspect purchase/access and pending/failure paths. View approved persona-led layout with direct navigation and accessible alternatives. | Real per-operation isolation/denial tests, representative audio/file checks, paid-versus-preview Tutor boundary, synthetic payment reconciliation, truthful results and a minimal authorised reviewer path. Approved commercial terms, audio, charter alignment and detailed S15 allocation remain open. A simulation or a still image cannot prove provider or production readiness. |
| **E2** | Organisation: verified email → submit organisation details → authorised review → request seats/quote → issue and accept invitation → sponsored learner enters appropriate learning → authorised report/support and change/credit-pending state. | Separate accounts and representative authority, seat capacity/concurrency and expiry, privacy-negative tests, audit and human review. Affected redemption remains on hold; no real delivery/payment established from a queued event. |
| **E3** | Founder and appropriately scoped platform roles navigate operational, privacy, denial, safety, content, faculty/assessment and communication examples; review handoffs across B2C and B2B. | Independently scoped roles, assigned assessor and auditor workspaces, safe failure/restart, logged actions, accessible journeys, restore/rollback evidence, provider/geography review, operational ownership and public-release checklist. Complete scope and exact evidence still need agreement. |
| **Public release after E3** | Founder reviews complete Academy and release evidence; decide cutover separately. | Preserve existing users/obligations, inspect local legacy data before authorised migration, rehearse integrity and restoration, ensure prepared audio and applicable human/technical/legal/security safeguards, review domain, callbacks and rollback. No public launch follows automatically from an internal walkthrough. |
| **E4** | Review service continuity, real operating evidence and planned improvements. | Monitor, support and respond to incidents; track cost, renewal/patching and recovery exercises; evolve infrastructure and features under appropriate change authority. |

## 6. Open decisions and proposed sequence

1. **Epic scope:** agree whether S15 self-funded FQP candidate validation is in E1 or later before final release, and what minimum assigned human-review/operations path is necessary in E1 and E2. Do not defer required human decisions or imply FQP is removed from complete Academy.
2. **Acceptance definition:** agree which programme paths and failure states the Founder wants to experience in each epic, and what separate technical/security/accessibility/operational evidence is required. Do not assume every static image is an exhaustive requirement.
3. **Dependencies before execution:** resolve identity/onboarding order, actual commercial terms, persona-charter reconciliation, FQP and assigned-role design, approved audio and the affected credit hold. Precise sequencing should follow their relevant sources, not invented dates.
4. **Local and AWS selection:** assess the existing machine and service candidates, compare Fargate and EC2 including supporting costs, and define version/region/provider evidence. The Founder's six-to-eight-month AWS credit expectation is a planning assumption, not a verified forecast.
5. **Domain and legacy:** `www.academy.quintt.co.in` is proposed as the new host; directing `learn.quintt.co.in` there is the Founder’s direction. Recommendation: keep the existing service working during internal epics, then decide and rehearse cutover, path/callback mapping and rollback for final release. The local legacy copy has not been inspected or restored.
6. **Authority:** the locked [[academy-product-scope-and-first-release-boundary-v0.8|first-production-release boundary]] is not silently amended by internal epics. Complete the applicable Tech PMO and obtain the separately required Founder development green flag; infrastructure changes, real-data handling, deployment, cutover and public release retain their own authority and evidence requirements.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Mapped major shared learner, B2C commercial, organisation and platform destinations to proposed epics, identified earlier control/role dependencies and drafted Founder walkthroughs and open decisions. | Founder directed proceeding with the map. Detailed placement, validation criteria, implementation and release remain for separate review and decision. |
