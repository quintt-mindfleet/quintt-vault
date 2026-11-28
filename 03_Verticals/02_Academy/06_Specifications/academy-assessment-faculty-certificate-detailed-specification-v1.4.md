---
title: "Academy — Assessment, Faculty and Certificate Detailed Specification"
type: vertical-kb
status: locked
version: v1.4
supersedes: "[[academy-assessment-faculty-certificate-detailed-specification-v1.3-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, chropod, ctopod, ethicspod, legalpod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-sys-07-assessment-faculty-architecture-v1.0]]", "[[ag-formal-assessment-combined-review-v0.2]]", "[[fde-assessment-and-certification-combined-review-v0.1]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-assessment-faculty-certificate-detailed-specification-v1.4.md"
tags: [academy, specification, assessment, faculty, certificate, locked]
---

# Academy — Assessment, Faculty and Certificate Detailed Specification

> **Founder-approved initial detailed specification; not build-ready.** Covers SYS-07/CMP-15–17 and dependent learning, eligibility and identity boundaries. [[academy-assessment-and-certification-architecture-v1.2|Assessment Architecture]] and current programme-specific AG/FDE and FQP sources prevail. The selected trace and candidate checks are not a complete source audit or executed tests. No assessments, assessors, certificates, tools or release are created here.

## Requirements and selected source trace

| ID | Requirement / source | Primary components; checks | Still to specify |
|---|---|---|---|
| AF-01 | Distinguish content progress, formative practice, designated learning-session review, formal assessment, verified completion, certificate and role assignment. Viewing content or AI opinion alone is not a pass. Assessment §§3–6; **D-113–119**. | CMP-10/15–17; AF-T01 | Programme-specific evidence/standards and transitions. |
| AF-02 | Before formal assessment disclose programme rules and permitted assistance, relevant AI use and evidence handling. An AI-led Professional Review is asynchronous; no mandatory live demo. **D-053**, Assessment §§5, 8; [[fde-assessment-and-certification-combined-review-v0.1|FDE assessment]]. | CMP-15/26; AF-T02 | Exact notices, acknowledgement, attempt/reassessment rules, accessibility and legal basis. |
| AF-03 | Quintuple controls faculty and assessors. A qualified authorised human is individually assigned and makes the independent formal assessment decision; faculty designation alone is not assessor authority, no one assesses their own submission and conflicts are reviewed. **D-069**, **D-074**, Assessment §7. | CMP-03/15/16; AF-T03 | Approval, assignment, conflict-managed fallback and human capacity. |
| AF-04 | Protect assessment keys, private assessor guidance and evidence. Learner and assigned personnel obtain only authorised scope; sponsor sees approved status/outcomes, not raw answers, chats or faculty notes by default. **D-069**, Authorization §§4, 8; Assessment §§7–8. | CMP-03/15; AF-T04 | Data fields, retention, privacy, access and audit review. |
| AF-05 | AI may help with practice or provide advisory observations; distinguish learner evidence, AI interpretation and uncertainty. AI does not independently pass, fail, certify or replace the assigned human. FDE 0–4 scores are advisory. **D-064**, **D-113**, Assessment §§4, 7–8. | CMP-13/15/17; AF-T05 | Programme-specific permitted AI use, scoring and evidence formats. |
| AF-06 | FDE certificate requires at least one actual application run or test; learner uses local VS Code/OpenCode and ZIP evidence under approved programme rules. A platform/model location is not made local merely by using a local editor. FDE approved assessment source and SYS-07 architecture. | CMP-15; AF-T06 | Submission integrity, reviewer verification, safe execution and provider/data rules. |
| AF-07 | A technical interruption does not automatically fail. Preserve usable evidence where possible and offer fair continuation/rescheduling; incomplete or unreviewable evidence remains pending/unable to assess with explanation and next step, not unsupported pass or automatic fail. **D-054**, Assessment §8. | CMP-15/18; AF-T07 | Resumption, evidence integrity, operational capacity and communication. |
| AF-08 | Give outcome, meaningful reasons, appropriate improvement guidance and challenge/reassessment route under disclosed rules. A different approved assessor should review a challenge where available; otherwise use escalated conflict-managed review. Assessment §8. | CMP-15/17; AF-T08 | Solo-Founder fallback, authority, times, attempt counts and fees not selected; no unlimited-attempt promise. |
| AF-09 | Allow requests for accommodations while preserving essential standards; review suspected misconduct by authorised human, give learner opportunity to respond and do not automatically penalise from a flag. Assessment §8; **D-074**. | CMP-15/18; AF-T09 | Accessibility, privacy, review authority and qualified legal assessment. |
| AF-10 | Retain relevant submitted evidence, applicable standard/version, human decision/reason and challenge/correction records under an approved policy. Offer authorised copy of learner's own submitted work subject to privacy, security and third-party rights; protected keys and private notes are not automatically disclosed. Assessment §8; **D-041**, **D-069**. | CMP-15/20; AF-T10 | Evidence minimums, retention/lawful disposal and access/identity verification. No indefinite retention assumed. |
| AF-11 | AG FQP study requires verified full AG completion including formal requirements; certificate may be pending. Provisional AG + AG FQP bundle purchase does not unlock study before completion or confer qualification. **D-018**, **D-024**, **D-082**, [[ag-fqp-complete-qualification-proposal-v0.2|AG FQP source]]. | CMP-08/16; AF-T11 | Completion evidence and human verification; pathway-specific validity. |
| AF-12 | Experienced technical candidates can enter FDE FQP after relevant application and practical pre-check without completing FDE; selection, access, qualification and assignment remain distinct. **D-018–019**, approved FDE FQP sources. | CMP-16; AF-T12 | Actual checks, acceptance evidence, thresholds and assignment process need source-by-source design; no invented benchmark. |
| AF-13 | Quintuple issues programme completion certificate only after assigned approved human decision and confirmation of all programme requirements; verified completion can precede issuance. **D-113**, Assessment §9. | CMP-15/17; AF-T13 | Issuer authority, verification fields, delivery, retention and fraud protections. |
| AF-14 | A valid pre-expiry submission may be assessed after the programme expires without automatically extending general course access or deadlines. **D-022**, Assessment §9. | CMP-06/15/17; AF-T14 | Valid submission/cutoff definition, secure reviewer/learner access and communications. |
| AF-15 | Earned B2B certificate remains independently retainable after sponsorship ends without continued organisation-record access. Human review, recorded reason, appropriate notice and challenge govern correction or revocation; no automatic revocation from a flag. **D-090**, **D-093**, Assessment §9. | CMP-04/17/20; AF-T15 | Independent identity/delivery after email loss, verification, grounds and appeal/legal review. |
| AF-16 | Designated milestone sessions receive assigned faculty review, with learner evidence, AI observation and uncertainty separated. Review status and delay notice are visible where appropriate; programme determines if progression waits. **D-114–118**. | CMP-13/15/16; AF-T16 | Milestone mapping, scheduling, review windows, capacity and interruption handling. |
| AF-17 | Permit FDE learners to revise project ZIP submissions before formal review; later corrections use an approved traceable process. **D-027**, GAP-05. | CMP-15/20; AF-T17 | Define review-start/cutoff, version history, integrity, authorised evidence access and correction/reassessment handling. Preserve challenge and feedback rights, valid pre-expiry submission handling and independent human decision; no automatic entitlement extension. |
| AF-18 | After disclosed prerequisites are met, an eligible learner may start the AI-conducted Professional Review within an available assessment window. The review is recorded and an assigned approved human assessor decides. It is distinct from scheduled Tutor-led Learning Sessions. **D-032**, GAP-08. | CMP-15/16/26; AF-T18 | Define programme-specific prerequisites, available windows, disclosure and acknowledgement, recording permissions/lawful basis, accessibility, interruption and human capacity. Review is asynchronous; no mandatory live demo, automatic pass or promised response time. |
| AF-19 | Provide a scoped work area for assigned Quintuple faculty and assessors. Quintuple assigns an approved assessor before formal review evidence is collected. **D-035**, GAP-09. | CMP-03/15/16/26; AF-T19 | Define authority, assignment, conflicts, staffing, current scope, fallback and independently enforced access. Organisations cannot appoint Quintuple assessors; qualification alone is not an assignment. |
| AF-20 | Academy records the FDE submitted ZIP and audit packet; assigned faculty or assessors conduct the OpenCode-assisted audit locally. Preserve evidence of at least one actual application run or test for independent human review before an FDE certificate. **D-036**, GAP-10. | CMP-15/20/24; AF-T20 | Define packet contents, source/version, secure handoff, access, integrity, safe local handling, evidence retention and actual model/provider data flows and location. AI observations/0–4 scores are advisory; an assigned authorised human independently decides. No Academy coding agent or mandatory live demo is implied. |
| AF-21 | The faculty/assessor home shows only authorised assignments and actions. Faculty candidates can see application, eligibility review, prerequisites, FQP progress and qualification as distinct stages. **D-051**, OG-03. | CMP-03/15/16/26; AF-T21 | Independently check active role, current assignment and scope. Define accessible states and task paths; nomination, selection, qualification and assignment do not automatically confer each other or grant unrelated evidence access. |
| AF-22 | Show an assessment-readiness checklist of completed and outstanding programme requirements and the next available action. Before Professional Review explain purpose, AI involvement, recording, evidence use and human assessment; request acknowledgement of disclosed rules. **D-053**, OG-04. | CMP-15/16/26; AF-T22 | Establish reliable programme-specific criteria, source/evidence, accessible wording and qualified legal/privacy review. Readiness is not a formal pass or certificate; acknowledgement is not automatically consent. |
| AF-23 | Faculty and assessors can disclose conflicts, insufficient evidence or other assignment concerns to Quintuple before proceeding. **D-074**, OG-15. | CMP-15/16/18; AF-T23 | Define confidential route, appropriate human review, scope, communication and reassignment. Preserve independently assigned human decision, existing challenge rules, conflict management and unable-to-assess handling; no automatic pass or failure. |

## Conceptual lifecycle and boundaries

1. **Readiness:** identify account, enrolled version, programme rules, current entitlement and prerequisites; show completed/outstanding requirements and next action. Readiness is not formal pass. Disclose assessment rules and collect required acknowledgement before the applicable review.
2. **Evidence:** accept permitted work under programme rules; protect the standard, keys and submissions. Separate practice and ordinary Tutor interactions from formal evidence unless programme rules designate it in advance. FDE actual run/test evidence is required for certificate; preserve relevant ZIP/evidence version and integrity.
3. **Assignment and review:** Quintuple assigns independently authorised qualified human; check current assignment, conflicts and scope. Provide relevant evidence and clearly labelled AI advice. Human independently decides or records pending/unable to assess with an appropriate next step.
4. **Outcome and challenge:** deliver permitted feedback and improvement guidance; support fair challenge/accommodation and conflict-managed review. Any suspected misconduct or certificate correction/revocation requires human process and evidence, not automated penalty.
5. **Completion and certificate:** verify full programme requirements separately from issuance; allow eligible pre-expiry submission to be assessed later without granting general course extension. Issue via authorised process and enable independently retainable certificates after sponsorship ends. Retention, verification and identity recovery remain unresolved.

## Candidate acceptance checks — not executed

| ID | Scenario and expected result |
|---|---|
| AF-T01 | Learner reads all lessons but has not met formal requirements: no automatic formal completion or certificate. |
| AF-T02 | AI Professional Review is offered: disclose rules and evidence use, allow asynchronous pathway without mandatory live demo. |
| AF-T03 | Organisation nominates a candidate or faculty tries to assess own work: neither nomination nor faculty role alone permits assessment; enforce assigned authorised human and conflicts. |
| AF-T04 | Sponsor or Tutor requests protected answers or private assessor notes: deny unless a separately authorised applicable process permits. |
| AF-T05 | AI returns a 0–4 advisory score: separate it from human evidence/decision; no automatic pass/certificate. |
| AF-T06 | FDE evidence lacks any actual run/test: do not issue certificate. Local tooling does not prove model processing is local. |
| AF-T07 | Review interrupted or evidence cannot be assessed: preserve usable evidence where possible, explain and offer fair next step; no automatic pass/failure. |
| AF-T08 | Learner challenges outcome: route to different approved assessor where available or escalated conflict-managed review; give appropriate reasons/feedback without disclosing keys by default. |
| AF-T09 | Misconduct is flagged or accommodation requested: authorised human reviews fairly; no automatic penalty or predetermined accommodation outcome. |
| AF-T10 | Learner requests own submitted work: verify and review privacy/third-party restrictions; do not automatically disclose private notes, answer keys or another person's data. |
| AF-T11 | Candidate buys provisionally accepted AG + FQP bundle without verified full AG completion: FQP study remains locked; pending certificate alone does not block after completion verified. |
| AF-T12 | Experienced candidate applies for FDE FQP without FDE completion: use separate application/practical pre-check; no automatic qualification/assignment. |
| AF-T13 | AI recommends issuance before human assessment or all requirements are complete: no certificate issued. |
| AF-T14 | Valid pre-expiry work is assessed after expiry: allow authorised review/result without automatically restoring general course entitlement. |
| AF-T15 | Sponsored learner leaves with earned certificate, or error is flagged: independent retention continues under applicable rules; correction/revocation requires authorised human process. |
| AF-T16 | Required milestone session completed: assigned human faculty review is shown separately; waiting to progress depends on disclosed programme rules. |
| AF-T17 | Learner submits revised ZIP before formal review and later requests correction. | Keep appropriate evidence/version history; handle later correction via an approved traceable process without silently overwriting evidence, extending general access or making an automatic assessment decision. |
| AF-T18 | Learner has met disclosed prerequisites and starts Professional Review in an available window; separately an AI-led milestone session occurs. | Record the Professional Review as disclosed and route its outcome to the assigned approved human; distinguish the milestone session and its later faculty review. No live demo or automatic formal decision. |
| AF-T19 | Formal review evidence is about to be collected without a Quintuple-assigned approved assessor, or a sponsor attempts to appoint one. | Do not bypass the assignment prerequisite; do not allow sponsor appointment. Only authorised assigned personnel can access their scoped work area/evidence. |
| AF-T20 | FDE ZIP lacks actual run/test evidence, or its audit packet handoff is unauthorised. | Do not issue the FDE certificate; preserve/route only authorised evidence to an assigned human local audit. Advisory outputs do not decide the outcome. |
| AF-T21 | Candidate is qualified but not assigned to a learner. | Show applicable stage and authorised actions, not unrelated learner evidence or assessor authority. |
| AF-T22 | Learner has outstanding assessment requirements before Professional Review. | Show completed/outstanding items and next permitted action; explain AI, recording, evidence use and human assessment and request acknowledgement, without treating readiness as pass or consent. |
| AF-T23 | Assigned assessor reports conflict or insufficient evidence before proceeding. | Route concern for authorised human review; do not proceed outside assignment and conflict rules or convert insufficient evidence automatically into pass/fail. Communicate next permitted action as appropriate. |

## Open dependencies

Trace each approved AG/FDE assessment and both FQP sources clause-by-clause, reconcile legacy assessment/integrity ADRs, and specify actual evidence, standards, user notices, human staffing, conflicts and certificate verification. No universal passing score, attempt count, fee, statutory deadline or legal credential claim is created here. Qualified privacy, security, accessibility and legal review remains required.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted formal assessment, faculty and certificate boundaries, selected trace, lifecycles and candidate checks. |
| v1.0 | 2026-11-23 | Founder approved this initial detailed specification; prior draft preserved. Unresolved details, candidate checks and readiness gates remain. |
| v1.1 | 2026-11-23 | Founder approved scoped GAP-04–07 integration under [[academy-fde-scenario-submission-delivery-controlled-amendment-proposal-v1.0|controlled proposal]]; v1.0 preserved. Detailed procedures, test execution and development/release remain open. |
| v1.2 | 2026-11-23 | Founder approved GAP-08–10 integration under [[academy-professional-review-and-fde-audit-controlled-amendment-proposal-v1.0|controlled proposal]]; v1.1 preserved. Operational design, tests, development and release remain separate. |
| v1.3 | 2026-11-23 | Founder approved scoped OG-01–06 integration under [[academy-onboarding-role-home-support-controlled-amendment-proposal-v1.0|controlled proposal]]; v1.2 preserved. Candidate checks unexecuted; detailed design, development and release remain separate. |
| v1.4 | 2026-11-23 | Founder approved scoped OG-15 integration under [[academy-fairness-assignment-concerns-controlled-amendment-proposal-v1.0|controlled proposal]]; v1.3 preserved. Candidate checks unexecuted; development and release remain separate. |
