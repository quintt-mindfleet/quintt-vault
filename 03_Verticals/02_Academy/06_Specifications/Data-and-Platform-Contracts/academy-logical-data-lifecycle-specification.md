---
title: "Academy — Logical Data and Lifecycle Specification"
type: vertical-kb
status: locked
version: v1.5
supersedes: "Prior locked revision v1.4; removed from the Vault working tree after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related: ["[[academy-data-boundaries-and-interface-contracts-draft]]", "[[academy-authorization-architecture]]", "[[academy-identity-account-access-detailed-specification]]", "[[academy-organisation-programme-entitlement-detailed-specification]]", "[[academy-inherited-technical-decision-review-v1.0]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Data-and-Platform-Contracts/academy-logical-data-lifecycle-specification.md"
tags: [academy, specification, data, lifecycle, privacy, locked]
---

# Academy — Logical Data and Lifecycle Specification

> **D-547 clock reconciliation:** invitations expire 168 elapsed hours from Academy issue/queue, not confirmed delivery. Evidence, exact boundary inclusivity and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] and [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] prevail over older conflicting wording. No implementation or test is authorised.

> **D-546 controlled clarification:** The eligible learner deliberately initiates FDE to start its one-year bundle period. First paid-activity access alone was not selected; interaction and trustworthy event evidence remain open. [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over conflicting older wording; no implementation or testing is authorised.

> **D-541 controlled clock reconciliation:** this successor applies the approved timing rules at stated scope, preserving earlier history and independent access/review gates. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] governs; candidate checks are unexecuted.

> **Founder-approved initial logical design, not an approved physical schema, SQL, migration or implementation authorisation.** Develops the [[academy-data-boundaries-and-interface-contracts-draft|approved conceptual data boundaries]] into candidate record definitions and invariants. Locked sources, including [[academy-authorization-architecture|Authorization]], govern. Under [[academy-fresh-build-legacy-applicability-decision|D-435]], old Academy legacy RLS and P001–P003 are historical by default; current approved fresh Academy and applicable non-legacy canonical requirements remain. This is selected-source trace, not an audit of every decision; candidate checks are unexecuted.

## 1. Reading the definitions

A **logical record** is a fact needed to meet an obligation; it is not necessarily a table, one row, a public identifier or a database choice. Categories are provisional handling descriptions, **not** final legal classifications. The minimum facts listed are functional needs, not permission to collect personal information without necessity, lawful basis, retention and safeguards. Relationships and their representation remain subject to fresh design and approval; each protected data and action boundary must enforce current authority independently.

## 2. Record families and invariants

| ID / owning responsibility | Candidate minimum facts and relationships | Lifecycle and non-negotiable boundary | Primary source / checks |
|---|---|---|---|
| LD-01 Person/account context — SYS-01/03 | Distinct account identity, direct or organisation relationship, account state, relevant verified actor and current role/assignment references. A person can relate to more than one distinct account. | B2C and each B2B use different accounts/emails; no implicit data merge or transfer. A role is scoped and current, not general entitlement. Person correlation, matching and identity proof must not become an unauthorised data-sharing path. | Authorization §§2.1–2.3; D-056, D-088; LD-T01. |
| LD-02 Address association — SYS-01 | Account reference, associated address, active/inactive, verification status, qualifying-use/verification time, B2B approval where applicable; pending/removal/release lifecycle as later defined. | One email belongs to one account; up to two associated, one active. First addition requires proof through A then B and applicable B2B approval. Inactive expiry, 15-day renewal and recovery exceptions follow Authorization §§2.3–2.5. Never infer an expired secondary is recoverable. | D-091–104; [[academy-identity-account-access-detailed-specification|Identity specification]] IA-04–10; LD-T02. |
| LD-03 Organisation verification/delegation — SYS-03 | Organisation context, verified registrant/owner and current approval, evidence reference, scoped delegated authority, review/decision timestamps and status. | Only Quintuple verification authorises paid organisation actions/invitations; working-calendar direction is not automatic approval. Collect evidence minimally; do not assume PAN/GST mandatory. Owner delegation does not transfer ownership. | D-006–007, D-016, D-106–107; Authorization §§3–5; LD-T03. |
| LD-04 Invitation and seat reservation — SYS-03/04 | Issuer and organisation scope; eligible invited address; selected programme entitlements; invitation and reservation references, issued/acceptance/cancellation/expiry facts. | One invitation reserves one learner seat; the 168-hour elapsed period starts at Academy issue/queue, not delivery (D-547). Expiry or cancellation before acceptance releases reservation. Reject already-associated emails and duplicate pending invitations; new resend after expiry requires fresh checks/reservation. Exact time/race semantics remain open. | D-009, D-097, D-105, D-112; Authorization §5.2; LD-T04. |
| LD-05 Seat, programme and credit — SYS-04 | Seat allocation and learner/organisation; individual programme entitlements and lifecycle; programme-specific credit and its cause, applicable weighted paid-content band and calculation evidence. | A seat may have AG and FDE; remove AG independently while FDE stays active, end allocation on final entitlement removal. Formal removal returns full at 0–20%, half >20–50%, none >50%; only same-programme halves combine. Suspension is not removal. Credit value, lifetime, weights and accounting remain open. | D-010, D-025, D-079–084, D-110; Authorization §5.3–5.5; LD-T05. |
| LD-06 Enrolment/eligibility — SYS-04 | Separate purchase/accepted invitation, programme start, validity period, current entitlement and verified prerequisite/completion facts. Link to enrolled programme version. | Direct AG validity starts at purchase; sponsored AG starts at that learner’s valid invitation acceptance; FDE in a direct or sponsored AG + FDE bundle starts when the learner deliberately initiates FDE after eligibility is confirmed (D-546). Each period is one year; preview does not start validity. Payment proof, activation and access checks remain independent. Free FDE preview remains allowed under its rules; beyond preview requires verified full Quintuple AG completion including formal requirements, not necessarily issued certificate. | D-021–022, D-377–381; [[academy-organisation-programme-entitlement-detailed-specification|Organisation specification]] OE-08–11; LD-T06. |
| LD-07 Approved curriculum and audio — SYS-05 | Programme/version, lesson and dependency references, source/review/publication state; English lesson → approved script version → audio revision/object reference and review evidence. | Vault is authoring, not automatically runtime. Preserve approved source lineage and older audio; audio revision is not script version. Metadata access does not authorise full lesson or protected assessment. | Programme/content §§4–8; D-129–134, D-253; LD-T07. |
| LD-08 Progress, preference and sessions — SYS-05/06 | Account and programme/version-scoped progress, saved position, optional learning preference, and separately governed session/evidence references. | Progress, optional memory, chat, formal evidence and trace are distinct. Preserve same-account/version preview progress; no automatic cross-account memory/history transfer. Learner can inspect/correct/remove applicable optional memory and stop optional personalisation. Do not automatically retain sensitive circumstance as lasting memory. | D-021, D-124, D-291–300; Tutor §9; LD-T08. |
| LD-09 Formal evidence and decision — SYS-07 | Learner/account and programme/version, submission/version/time, applicable standard, human assignment, evidence reference, human decision/reason and challenge/correction records. | Assigned authorised human decides; protected keys/private notes are not sponsor-accessible by default. Incomplete evidence or interruption is not automatic pass/failure; eligible pre-expiry submission may be assessed later without extending general course access. | Assessment §§7–9; D-069, D-113, D-135–144; LD-T09. |
| LD-10 Qualification and certificate — SYS-07 | Candidate/pathway, selection and prerequisite verification, FQP study/qualification and individual assignment, separately issued certificate and verification facts. | AG FQP requires verified full AG completion before study; experienced FDE FQP application/pre-check is separate. Human qualification and assignment are distinct. Earned B2B certificate remains independently retainable after departure without organisation learning-record access. | D-018–019, D-024, D-082, D-090, D-093, D-113; Assessment §9; LD-T10. |
| LD-11 Persona/task/handoff — SYS-02 | Actual persona/agent, requesting human, technical service, task/purpose, current account/organisation and approved charter/tool references, linked sender/recipient and scoped outcome. | Distinct identity is not model or shared credential. Each recipient and read/advise/request/act independently checked; no inherited permissions or self-grants. No unrestricted credential to persona. | Persona Foundation §§2–6; D-183, D-199, D-218, D-321–323; LD-T11. |
| LD-12 Interaction trace / denial review — SYS-09/08 | Minimise linked actors, purpose, decision, outcome, relevant scope, event correlation and request-specific review decision; retain each actual denial event even if related retries are grouped. | Every actual denied persona request remains denied and routes via Nex to Founder. Content only where separately justified; persona cannot edit/delete own events. Traceable corrections and lawful disposal remain possible; no indefinite retention assumption. | Persona Foundation §§5–6; D-188–196, D-204, D-256, D-341–344; LD-T12. |
| LD-13 Payment and communication — SYS-10 | Payment/request reference, independently verified payment state and processing outcome; notice purpose, authorised account/recipient, delivery status and only necessary context. | Payment is not entitlement or completion; duplicate financial/access effects prevented. Normal email uses active address; only approved secondary verification, renewal and recovery exceptions. Do not promise delivery from queued status. | D-008, D-014, D-058, D-095–101; [[academy-payments-communications-detailed-specification|Payments specification]]; LD-T13. |
| LD-14 Operational and incident evidence — SYS-11/09 | Scoped operator, affected capability/resource, action/reason, event/outcome and approved evidence reference; provider/data-flow assessment and recovery-test records. | No unrestricted operations access; incidents reach accountable human and legal obligations are assessed. Required failed controls block affected capability; approved backup/retention and recovery policy remain to be specified. | D-041–044, D-067–071, D-185, D-210–211; LD-T14. |

| LD-15 FQP pathway and role stage — SYS-07 | Candidate and approved programme/version/pathway, requested role, verified eligibility/selection facts and separate role-stage outcomes. | Separate AG completion verification, experienced FDE selection/pre-check, study, readiness, demonstration, qualification, certificate and later assignment. A both-role candidate's evidence and outcomes remain role-specific; no self-declared completion or role inference. | AF-30; CB-01; LD-T15. |
| LD-16 Candidate disclosure and fictional evidence — SYS-07 | Applicable task/standard/disclosure versions, permitted assistance, authorised candidate submission references and human review/reasoning. | Separate fictional material, actual submitted evidence, AI interpretation, claimed observed work and plans; protect source/evidence scope. Acknowledgment is not a legal basis; assess retention and access before use. | AF-31–32; CB-02–03; LD-T16. |
| LD-17 Demonstration and role decision — SYS-07 | Role-scoped routed case, minimum independently authorised safeguard confirmations, supervisor/intervention and candidate reviewer/decision references; separate learner formal outcome. | Independently protect candidate and learner records, reviewer guidance and authorised challenge/correction; defer where required safeguards are absent. No actual learner data, retention period or schema selected. | AF-33–35; CB-04–05; LD-T17. |
| LD-18 Persona handoff, denial and safety evidence — SYS-02/09 | Correlated minimum participants, purpose, independent checks and outcomes, individual actual denial events, related review and relevant withdrawal/context, authorised human decision or incident/pause reference. | Keep denied actions blocked; group only related retries without losing events; withdrawal stops underlying work. Limit evidence access and lawful retention; no default full chat, blanket cross-organisation access or self-edit of trace. | PW-06–10/13–15/18–22; CB-06–08; LD-T18. |

## 3. State-transition and consistency rules

These are logical guardrails, not a transaction design or a chosen storage engine. Each operation requires current independent authorisation and appropriate trace; no state name is a grant.

| Transition | Guard and expected consequence | Unresolved timing / failure |
|---|---|---|
| Link, switch, expire, renew or remove email | Respect one-account association, two-address maximum, verified active address and approved A/B proofs, B2B approval and narrow messaging exceptions. Removed email is not reusable until controlled release. | Normalisation, pending reservation, exact 30/15-day boundaries, failed notices, concurrent switches and recovery when only address approval is withdrawn. |
| Verify organisation / issue invitation | Quintuple verifies organisation and registrant; authorised actor checks payment, seat and programme conditions before reserving. Duplicate/pending conflict cannot silently reserve another seat. | Required issue evidence, expiry edge inclusivity, atomicity, retry and support resolution. |
| Accept invitation / begin paid programme | A valid invitation and separate sponsored account are required; sponsored AG validity begins at learner acceptance, while FDE bundle validity begins when the learner starts FDE. Direct AG validity begins at purchase; preview does not start validity. Recheck independent access and eligibility. | Evidence and interaction for the deliberate FDE start, programme clocks, simultaneous acceptance/expiry and payment reconciliation. |
| Suspend, restore, remove programme | Suspension/restore is authorised and does not calculate removal credit or automatically pause validity. Formal programme removal calculates that programme's credit from approved paid-content weights; last entitlement removal ends allocation. | Recording immutable history vs correction, credit rounding/valuation and restoration exception authority. |
| Complete, issue, correct/revoke certificate | Assigned authorised human verifies formal requirements, then authorised issuance; a pending certificate need not prevent verified-completion eligibility. Corrections/revocation use controlled human review, reason and notice. | Evidence standards, certificate identity/recovery, challenge and retention. |
| Handoff, denial, decision and action | Each recipient and action rechecked; actual denied requests stay denied and go to Founder via Nex with individual events. Request-specific approval does not bypass privacy, consent or current authority. | Queue outage, reliable delivery, exact correlation, cancellation/expiry, safe execution and legal retention. |
| Trace correction/disposal | Personas cannot alter/delete own audit events; authorised corrections and lawful disposal must be traceable. Required trace/check outage stops affected work absent approved safe alternative. | Integrity mechanism, evidence of corrections, access, retention and disposal legally reviewed before use. |

## 4. Data handling work that cannot be guessed

Before collecting or processing any category, document necessity, permitted purposes, actor access, lawful basis/notice, retention, deletion, security, data location and provider/processor flows. Assessment keys, learner submissions, ordinary chats, private faculty notes, optional preferences, payment facts and audit metadata have different access and retention needs. No blanket full-chat capture, unrestricted sponsor view, perpetual retention or automatic B2C/B2B copy is approved. India remains the target for learner-data storage and AI processing; the limited US/EU fictional-project exception is not a learner-data exception. Qualified review is required before operational policy.

## 5. Candidate acceptance checks — not executed

| ID | Scenario and expected outcome |
|---|---|
| LD-T01 | One person has separate direct and two sponsored accounts: unrelated account data remains isolated and emails cannot be shared across accounts. |
| LD-T02 | Secondary expires or organisation withdraws approval: do not use an ineligible address for recovery; apply approved notice and route unresolved active/only-address case to controlled design. |
| LD-T03 | Organisation review is delayed: no timeout-based verification or paid invitations. |
| LD-T04 | Expiry and acceptance race or duplicate invitation occurs: do not create duplicated seat effects; exact concurrency resolution to be designed. |
| LD-T05 | Formal programme removal at 20%, just above 20%, 50%, and above 50% yields full, half, half and no programme credit respectively; suspension alone yields none of those events. |
| LD-T06 | Free FDE preview is requested before AG completion, then a later lesson: allow only authorised preview; require verified full AG completion and other access for later study. |
| LD-T07 | New audio revision and script revision differ: track both and preserve prior approved file; unpublished material is not served. |
| LD-T08 | Personal account memory is requested from sponsored context: no automatic sharing; optional memory controls do not erase required evidence. |
| LD-T09 | AI provides score or interrupted evidence is incomplete: no automatic formal pass or failure; assigned authorised human review follows rules. |
| LD-T10 | AG certificate pending but full completion verified: pending issuance alone does not bar eligible FDE/AG FQP study; no automatic faculty assignment. |
| LD-T11 | Handoff recipient lacks permission: no inherited access; actual denial follows Founder review. |
| LD-T12 | Multiple related denied retries and one unrelated denial: preserve individual events and Founder review, grouping only the related retries. |
| LD-T13 | Duplicate payment notification or ordinary email to inactive address: prevent duplicate effect and use only active address except approved narrow exceptions. |
| LD-T14 | Required trace fails or safety test fails: stop affected interaction/capability until approved recovery or fix/retest/release. |

| LD-T15 | Candidate has faculty qualification and an assessor role still incomplete. Keep role stages and evidence separate; no assessor qualification or assignment inferred. |
| LD-T16 | Fictional task evidence and an AI interpretation are recorded with missing notice. Preserve their distinction; do not count affected evidence before applicable disclosure and safeguards. |
| LD-T17 | Candidate demonstration and learner formal assessment both generate records. Keep role decision distinct from learner outcome and scope each authorised access; no implied right to raw chats. |
| LD-T18 | Two related denials, an unrelated denial and withdrawal occur. Preserve individual actual-denial events, group only related ones, stop withdrawn work and retain required review with minimised scoped evidence. |

## 6. Remaining work and review

Reconcile historic data/RLS and inherited technical authority individually; define actual data dictionary, approved classes, field-level permissions, constraints, exact clock semantics, transaction and failure mechanics, retention, deletion and migration. Assess existing learner records only after separate authorisation; no AWS/Supabase/database operation is authorised. Test fixtures, expected/actual and qualified privacy/security review are needed before build-readiness. This document is not a complete inventory of every programme or decision.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical record families, relationships, transitions and candidate tests using selected approved decisions and sources. |
| v1.0 | 2026-11-23 | Founder approved the initial logical design; prior draft preserved. Detailed schema, SQL, reconciliation, tests and separate build/release authority remain open. |
| v1.1 | 2026-11-23 | Founder approved selected FQP/persona cross-system additions under [[academy-fqp-persona-cross-system-contract-controlled-amendment-proposal|controlled proposal]] (D-429); v1.0 preserved. Candidate checks remain unexecuted; implementation and release are separate. |
| v1.2 | 2026-11-23 | Applied approved AC current-source consistency corrections under [[academy-a12-current-source-legacy-consistency-controlled-proposal|controlled proposal]] (D-442); other requirements and unexecuted checks retained. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply D-541 clock clarification at stated scope; preserve predecessor and separate access, review and verification gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.4 | 2026-11-23 | Apply D-546 FDE start clarification at stated scope; predecessor and separate review gates preserved. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.5 | 2026-11-23 | Apply D-547 elapsed invitation duration; preserve predecessor and independent review gates. |


## Filename consolidation record

This canonical file retains the latest locked revision (v1.5) and its approved in-file version metadata. All earlier working-tree copies in this version family were deleted after comparison; they are not retained elsewhere in the Vault. This filename cleanup does not change the approved requirements or scope.
