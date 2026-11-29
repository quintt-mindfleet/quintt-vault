---
title: "Quintuple Academy Assessment and Certification Architecture"
type: vertical-kb
status: locked
version: v1.2
supersedes: "[[academy-assessment-and-certification-architecture-v1.1-superseded-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - masterpod
  - chropod
  - ctopod
  - ethicspod
  - legalpod
related:
  - "[[academy-programme-and-content-architecture-v1.3]]"
  - "[[academy-learning-experience-architecture-v1.2]]"
  - "[[academy-tutor-architecture-v1.2]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Capstone-Brief-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-assessment-and-certification-architecture-v1.2.md"
tags: [academy, assessment, certification, human-review, governance]
---

# Quintuple Academy Assessment and Certification Architecture

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


## 1. Purpose and status

This Founder-approved architecture sets the intended Academy-wide principles for practice, formal assessment, human review and certification. A certificate should represent completion against the programme's defined capability requirements and evidence, not merely content viewed or time spent. Approved programme-specific AG and FDE assessment content is recorded in [[ag-formal-assessment-combined-review-v0.2]] and [[fde-assessment-and-certification-combined-review-v0.1]]; open operational, validation and certificate procedures remain to be resolved before use.

The Founder has reviewed and approved this architecture. **Locked** status freezes the approved direction; explicitly open decisions remain unresolved. It is not proof that controls exist, an approved assessment bank, a legal credential claim or authorisation to resume development, database work, publishing or deployment. Development remains paused.

[[academy-programme-and-content-architecture-v1.3]] defines programme outcomes and content lineage; [[academy-learning-experience-architecture-v1.2]] defines the experience; [[academy-tutor-architecture-v1.2]] describes tutor responsibilities; [[academy-authorization-architecture-v1.2]] governs roles and data boundaries. Existing [[Academy-Platform-Assessment-Engine-v1.0]], [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]] and [FDE-Capstone-Brief-v1.0](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/03_Capstone/FDE-Capstone-Brief-v1.0.md) are legacy materials for later reconciliation; this document does not silently supersede or alter them.

## 2. Principles

1. Define what the programme promises before deciding how to assess it. Every formal assessment should map to a capability and a defined standard.
2. Clearly distinguish learning practice, faculty-reviewed learning sessions and formal assessment; inform the learner before an activity counts.
3. Base judgments on relevant evidence, not an unexplained AI score or content exposure alone.
4. Quintuple controls curriculum, faculty and assessment for AI Governance (AG) and Forward Deployed Engineer (FDE). A Quintuple-approved assessor, explicitly assigned to the work, is accountable for formal human assessment.
5. AI can support an approved process but cannot independently determine certification or issue/revoke certificates. It must follow assessment-specific hint and answer-protection rules.
6. Apply fair, transparent rules for feedback, challenge and, where appropriate, reassessment. Exact procedures remain open.
7. Restrict assessment answers, rubrics and learner evidence to authorised purposes and scopes. Sponsors do not automatically receive raw answers or private faculty notes.
8. Record the evidence and accountable decision needed to support the result, subject to retention, privacy and legal review.

## 3. Categories of learner activity

| Category | Purpose | Relationship to formal outcome |
|---|---|---|
| Practice | Low-stakes questions, scenarios, exercises and feedback that support understanding. | Not formal assessment by default; programme rules must clearly identify any exception before the activity. |
| Tutor-led Learning Session | A structured AI-led learning interaction at a designated milestone, reviewed by assigned Quintuple faculty. | Learning and feedback by default. A specifically designated session may contribute assessment evidence only under §4. |
| Applied Project | Practical work intended to demonstrate a relevant capability. | May contribute to formal assessment when the programme defines it. Not mandatory for every programme by this document. |
| Professional Review | A structured review of learner work; AG and FDE use an asynchronous, recorded initial AI-conducted conversation followed by independent assessment by an assigned approved human. | May contribute to formal assessment when defined. Not automatically required for every programme. |
| Other formal assessment | Programme-defined evidence such as structured questions or tasks. | Counts only under published programme requirements and approved assessment rules. |

**Applied Project** and **Professional Review** are agreed working terms to replace the college-specific language of capstone and viva where appropriate. Existing materials must be reviewed for substantive suitability, not merely renamed. Academic partners may need an explicit explanation of equivalence in their agreements; no equivalence is asserted automatically.

## 4. Tutor-led sessions and teacher-in-the-loop

At defined milestones the AI tutor conducts a structured session; assigned Quintuple faculty reviews relevant evidence. The learner is told before the session that it will be reviewed. The tutor's brief separates actual learner responses, AI observations and uncertainty; faculty can inspect supporting material and challenge the brief. Ordinary private tutor support is not automatically a reviewed session or sponsor report.

A Tutor-led Learning Session may count as formal assessment evidence only when:

- The learner is informed **before** the session that it counts.
- The programme defines what is assessed, relevant evidence and standards.
- A Quintuple-approved assessor is explicitly assigned to review the evidence.
- The learner has a defined route for feedback and, where appropriate, challenge or reassessment.
- AI does not independently determine the certification outcome.

Whether faculty feedback in a particular session is formative or part of a formal result must be clear. Review frequency, response times, facilitator capacity, assessment rules and evidence format remain open.

## 5. Programme-to-evidence alignment

```text
Programme purpose and capability
        ↓
Approved objectives and verified learning content
        ↓
Practice, tutor support and application
        ↓
Programme-defined formal assessment evidence
        ↓
Approved and assigned human assessment
        ↓
Completion decision and certificate under defined authority
```

For each programme, define the capability, evidence expected, assessment method, review criteria, permitted tutor assistance, responsible assessor, feedback and completion conditions. One activity may address more than one capability, but its evidence and outcome must be understandable. Assessment formats may differ between AG, FDE and future programmes; neither programme's legacy structure or assessment thresholds are automatically adopted.

### Approved AG and FDE assessment direction

AG requires an Applied Project and Professional Review. The assigned approved human assesses sufficient evidence across six non-numeric dimensions, with no unresolved material gap, under the [[ag-assessment-complete-content-proposal-v0.1|approved AG standard]] and related sources. FDE uses its continuing fictional project submitted as a ZIP, an evidence walkthrough and a Professional Review. FDE certification requires a reviewable record of at least one relevant actual application run or test; a live demonstration is not mandatory. OpenCode 0–4 technical audit ratings, evidence references and unable-to-assess are advisory: no average, automatic pass or certificate follows. The human checks relevant evidence and decides. A run or test alone is not a passing result or proof of a production system.

For both programmes the initial Professional Review is an asynchronous, recorded AI-conducted conversation, followed by independent assessment of relevant project and review evidence by an assigned, Quintuple-approved human. It is not a mandatory live human interview. Disclose the formal purpose, recording, standards, permitted assistance, required evidence and human role before work counts. AI observations or summaries do not replace access to the relevant underlying evidence. Programme-specific rules govern any further steps; their approved sources and open validation/release gates remain authoritative.

## 6. Progress, mastery and sponsorship

**Content progress**, **practice evidence** and **demonstrated competence** are different. A learner can complete content without satisfying assessment requirements; practice is an opportunity to improve and is not automatically a formal result. Avoid treating one opaque AI estimate as mastery.

For B2B seat credits, the Founder-approved bands in [[academy-authorization-architecture-v1.2]] are based on completed weighted **paid content** at formal removal from the programme: up to 20% inclusive returns a full seat; above 20% through 50% returns half; above 50% returns none. Assessment results or inferred mastery do not silently change that calculation. The programme must define paid-content weights before selling seats. Two half credits for the same programme combine; credit value and finance terms remain open. Verified learners and buyers should see programme-level progress weighting and a clear module- or lesson-level breakdown before purchase. For B2B removal show the relevant programme, progress band and credit returned. Exact numerical weights, level of detail and presentation remain to be defined. B2C progress does not confer B2B credit rights; B2C and B2B identity and access boundaries remain separate.

## 7. Roles and assessment boundaries

| Role | Assessment responsibility | Limit |
|---|---|---|
| Founder | Currently designs the curriculum and holds faculty and assessment responsibility for the initial programmes; provides governance authority. | Distinct approval, assignment and certificate processes still need to be defined. |
| Quintuple faculty | Supports learning and reviews designated Tutor-led Learning Sessions. | Faculty status alone does not confer formal assessor or certificate authority. |
| Quintuple-approved assessor | Reviews explicitly assigned formal work under approved standards. | Cannot assess own submission; must not access work beyond assignment or permitted evidence. |
| AI tutor | Guides practice, assists structured sessions and may prepare a review brief under approved rules. | No independent authority to assess for certification, disclose protected answers or issue/revoke credentials. |
| Organisation owner/admin | Manages sponsored learners and receives approved status/outcome reports. | Cannot appoint faculty/assessors for AG/FDE or automatically view raw answers and private notes. |
| Learner | Participates in practice and assessment; receives permitted feedback, outcomes and earned certificates. | Must be told the applicable formal assessment rules in advance. |

Additional assessor conflicts, delegation, approval, training and separation of duties remain to be designed. The approved AG and FDE faculty qualification programme sources describe role-specific qualification direction; operational assignment, capacity and AG FQP completion-verification arrangements remain open. Approved AG FQP sources require verified full AG completion including formal requirements before study; certificate issuance may follow verified completion.

## 8. Assessment integrity and learner experience

- Quintuple approves assessment content and versioned standards before use. Formal assessment questions, keys and assessor instructions have controlled access, distinct from content available to the tutor for ordinary teaching.
- AI hints, explanations and use of tools during a formal assessment are governed by the specific programme rules disclosed to the learner. Do not assume all AI assistance is prohibited or permitted.
- Feedback should distinguish observed work, assessor judgment and any AI-generated observations. A learner can be directed to further practice without an automatic formal failure.
- Reassessment, appeal, correction, accommodations and identity verification need explicit programme policy. Do not invent universal attempts, time limits, pass marks or deadlines here.
- The learner's evidence and assessment result require traceability to the applicable programme and standard. The exact audit and retention model is a later architecture and policy decision.
- Changes to curriculum, translation or activities must trigger an assessment-impact review. Translations should preserve the assessed meaning and be reviewed for language fairness; specific procedures remain open.

### Fairness, feedback and operational direction

- A material assessment gap receives meaningful feedback and an opportunity to improve; the programme determines what evidence must be resubmitted. After human assessment, the learner receives the outcome, meaningful reasons, relevant improvement guidance and available challenge or reassessment route. Protected answer keys and private assessor notes are not automatically disclosed. There is no automatic pass or promise of unlimited attempts. Disclose applicable programme rules before formal assessment; no universal attempt limit or fee is set.
- A different approved assessor should review a challenge where available. If not, use an escalated, conflict-managed review. Define a fair and workable fallback for the early solo-Founder stage, including conflict handling and authority; do not assume another assessor exists or guarantee an outcome.
- Learners may request individual assessment accommodations for authorised Quintuple review while preserving essential programme standards. Define the request and decision process, accessibility, privacy and applicable qualified legal review; no particular accommodation outcome or compliance is presumed.
- If a formal Professional Review is technically interrupted, preserve usable evidence where possible and offer fair continuation or rescheduling, not automatic failure. If evidence is incomplete or cannot be reviewed, record the decision as pending or unable to assess, explain what is missing and offer an appropriate next step under the programme rules; do not award an unsupported pass or automatic failure.
- Refer suspected misconduct or improper assistance for authorised human review, give the learner an opportunity to respond and impose no automatic penalty merely because of a flag. Disclose permitted assistance before assessment. Define evidence, authority, privacy, proportional outcomes and challenge; no detection capability is assumed.
- Show an expected human-assessment review window and notify the learner if it changes. Define realistic targets and communications later according to capacity; no fixed service deadline is approved.
- Retain relevant submitted assessment evidence, the applicable standard/version, human decision and reasons, and challenge or correction records. Learners may obtain a copy of their own submitted assessment work through an authorised process, subject to privacy, security and third-party rights. Define minimum evidence, retention, access, identity verification and delivery; no indefinite retention is implied. Protected answer keys, private assessor notes, other people's data and confidential third-party material are not automatically disclosed; private tutor chats are not automatically assessment evidence.

## 9. Certificate governance

A programme completion certificate is earned only after the programme's defined completion and certification requirements have been met. A learner removed after 35% paid-content progress does not receive a completion certificate merely for that partial progress.

B2C learners may access their own earned certificates under Academy policy. A B2B learner may retain an earned certificate independently after leaving the organisation, without continuing access to organisation learning records. The method for delivery and independent verification, including when an organisation email is no longer available, is open. Organisation sponsors may see approved completion and certificate status for their sponsored programme under the authorization model.

Quintuple issues certificates through an authorised process only after an independent approved human assessment and all programme requirements are satisfied. If a significant assessment error is discovered after certification, refer it for authorised human review, record the reason, consider correction or revocation where justified and notify the learner through the approved process; a flag alone does not automatically revoke. Provide a verification method confirming only necessary certificate details, with learner control or an appropriately scoped link. The method, fields, authority, challenge and notice, lifetime/validity, retention and legal or contractual requirements remain to be decided before operation. An earned B2B certificate remains independently retainable after sponsorship ends, through a process still to be defined.

When a valid assessment submission is made before the one-year programme entitlement expires, Quintuple may finish its human review and communicate the outcome after expiry without automatically extending general course access. Define submission validity, cutoff, secure access and communications; this does not automatically extend the deadline for submission or reassessment or pause the one-year clock. Do not infer a universal credential, regulatory recognition, employment guarantee or immutability claim.

## 10. Content, review and future work

AG and FDE assessment content was approved as authored; see [[ag-formal-assessment-combined-review-v0.2]] and [[fde-assessment-and-certification-combined-review-v0.1]]. Preserve their programme-specific standards and boundaries. Programme authoring approval is not operational validation, learner release or certificate issuance. Impact-review changes across English content, scripts, assessments, translations, audio and dependent material under [[academy-programme-and-content-architecture-v1.3]]. Review legacy assessment engine, integrity ADR and programme artefacts individually rather than treating them as a fresh-build blueprint or silently superseding them.

## 11. Open decisions and dependencies

| Area | What remains open |
|---|---|
| Challenge and fairness | Practical conflict-managed fallback, reviewer authority and capacity, challenge procedures, permitted reassessment evidence, attempts, fees, deadlines and programme-specific rules; accommodations and qualified legal/accessibility review. |
| Review operations | Expected windows and delay communication, interruption and evidence recovery, valid submission cutoff, post-expiry communication, assignment and review access. |
| Evidence, privacy and integrity | Minimum evidence, records, retention/deletion, learner copy, identity verification, access, recording notice, misconduct handling, processing and safe ZIP handling. India learner-data storage/processing target applies; limited US/EU exception covers fictional educational project processing, not learner records or review conversations. |
| Certificate authority | Issuance, correction, revocation and challenge processes; verification fields and controls; independent retention after B2B account removal. |
| Progress and credit | Programme weights before sale, level of breakdown and display; separate B2B programme-specific credit accounting and open financial terms. |
| FDE project review | Safe storage of the ZIP and audit packet, actual-run evidence verification, locally used VS Code/OpenCode by learner and reviewer, technical and governance safeguards; no access or implementation is assumed. |
| Localisation and legacy | Assessment language comparability and individual reconciliation of older assessment engine and integrity decisions. AG FQP completion-verification operations are separate and remain to be specified. |

No operational assessment, certificate, personal-data processing, product development, infrastructure or release follows from this document alone.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records assessment, human oversight, practice versus formal evidence, certificate governance and open decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking this document; explicitly open decisions remain unresolved. |

| v1.0 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
| v1.1 | 2026-11-23 | Founder approved assessment and certification amendment; incorporated programme-specific assessment, fairness, evidence, progress and certificate direction while preserving operational gates. |
| v1.2 | 2026-11-23 | Incorporated Founder-approved historical-status corrections for existing seat-credit and AG FQP decisions; substantive rules and open implementation preserved. |
