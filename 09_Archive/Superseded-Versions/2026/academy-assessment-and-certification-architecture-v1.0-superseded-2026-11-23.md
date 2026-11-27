---
title: "Quintuple Academy Assessment and Certification Architecture"
type: vertical-kb
status: superseded
superseded_by: "[[academy-assessment-and-certification-architecture-v1.1]]"
version: v1.0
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
  - "[[academy-programme-and-content-architecture-v1.1]]"
  - "[[academy-learning-experience-architecture-v1.1]]"
  - "[[academy-tutor-architecture-v1.1]]"
  - "[[academy-authorization-architecture-v1.1]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Capstone-Brief-v1.0]]"
vault_path: "Quintuple-KB/09_Archive/Superseded-Versions/2026/academy-assessment-and-certification-architecture-v1.0-superseded-2026-11-23.md"
tags: [academy, assessment, certification, human-review, governance]
---

# Quintuple Academy Assessment and Certification Architecture

> **Superseded historical version:** see Founder-approved [[academy-assessment-and-certification-architecture-v1.1]]. Preserved for historical reference.

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


## 1. Purpose and status

This Founder-approved architecture sets the intended Academy-wide principles for practice, formal assessment, human review and certification. A certificate should represent completion against the programme's defined capability requirements and evidence, not merely content viewed or time spent. Programme-specific standards, scoring, activities and certificate procedures are not yet defined.

The Founder has reviewed and approved this architecture. **Locked** status freezes the approved direction; explicitly open decisions remain unresolved. It is not proof that controls exist, an approved assessment bank, a legal credential claim or authorisation to resume development, database work, publishing or deployment. Development remains paused.

[[academy-programme-and-content-architecture-v1.1]] defines programme outcomes and content lineage; [[academy-learning-experience-architecture-v1.1]] defines the experience; [[academy-tutor-architecture-v1.1]] describes tutor responsibilities; [[academy-authorization-architecture-v1.1]] governs roles and data boundaries. Existing [[Academy-Platform-Assessment-Engine-v1.0]], [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]] and [FDE-Capstone-Brief-v1.0](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/03_Capstone/FDE-Capstone-Brief-v1.0.md) are legacy materials for later reconciliation; this document does not silently supersede or alter them.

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
| Professional Review | A structured discussion and review of relevant learner work by an authorised Quintuple assessor. | May contribute to formal assessment when defined. Not automatically required for every programme. |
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

## 6. Progress, mastery and sponsorship

**Content progress**, **practice evidence** and **demonstrated competence** are different. A learner can complete content without satisfying assessment requirements; practice is an opportunity to improve and is not automatically a formal result. Avoid treating one opaque AI estimate as mastery.

For B2B seat credits, the Founder-approved bands in [[academy-authorization-architecture-v1.1]] are based on completed weighted **paid content** at formal removal from the programme: up to 20% inclusive returns a full seat; above 20% through 50% returns half; above 50% returns none. Assessment results or inferred mastery do not silently change that calculation. The programme must define paid-content weights before selling seats. The B2C and B2B identity and access boundaries remain separate.

## 7. Roles and assessment boundaries

| Role | Assessment responsibility | Limit |
|---|---|---|
| Founder | Currently designs the curriculum and holds faculty and assessment responsibility for the initial programmes; provides governance authority. | Distinct approval, assignment and certificate processes still need to be defined. |
| Quintuple faculty | Supports learning and reviews designated Tutor-led Learning Sessions. | Faculty status alone does not confer formal assessor or certificate authority. |
| Quintuple-approved assessor | Reviews explicitly assigned formal work under approved standards. | Cannot assess own submission; must not access work beyond assignment or permitted evidence. |
| AI tutor | Guides practice, assists structured sessions and may prepare a review brief under approved rules. | No independent authority to assess for certification, disclose protected answers or issue/revoke credentials. |
| Organisation owner/admin | Manages sponsored learners and receives approved status/outcome reports. | Cannot appoint faculty/assessors for AG/FDE or automatically view raw answers and private notes. |
| Learner | Participates in practice and assessment; receives permitted feedback, outcomes and earned certificates. | Must be told the applicable formal assessment rules in advance. |

Additional assessor conflicts, delegation, approval, training and separation of duties remain to be designed. The Founder described a Quintuple faculty development programme as the path for relevant assessor qualification; its detailed requirements and operation are not yet specified.

## 8. Assessment integrity and learner experience

- Quintuple approves assessment content and versioned standards before use. Formal assessment questions, keys and assessor instructions have controlled access, distinct from content available to the tutor for ordinary teaching.
- AI hints, explanations and use of tools during a formal assessment are governed by the specific programme rules disclosed to the learner. Do not assume all AI assistance is prohibited or permitted.
- Feedback should distinguish observed work, assessor judgment and any AI-generated observations. A learner can be directed to further practice without an automatic formal failure.
- Reassessment, appeal, correction, accommodations and identity verification need explicit programme policy. Do not invent universal attempts, time limits, pass marks or deadlines here.
- The learner's evidence and assessment result require traceability to the applicable programme and standard. The exact audit and retention model is a later architecture and policy decision.
- Changes to curriculum, translation or activities must trigger an assessment-impact review. Translations should preserve the assessed meaning and be reviewed for language fairness; specific procedures remain open.

## 9. Certificate governance

A programme completion certificate is earned only after the programme's defined completion and certification requirements have been met. A learner removed after 35% paid-content progress does not receive a completion certificate merely for that partial progress.

B2C learners may access their own earned certificates under Academy policy. A B2B learner may retain an earned certificate independently after leaving the organisation, without continuing access to organisation learning records. The method for delivery and independent verification, including when an organisation email is no longer available, is open. Organisation sponsors may see approved completion and certificate status for their sponsored programme under the authorization model.

Certificate issuance, correction, revocation and appeal authority, verification disclosure, lifetime/validity, record retention and legal or contractual requirements must be decided before operating the process. Do not infer a universal credential, regulatory recognition, employment guarantee or immutability claim.

## 10. Content, review and future work

Once this and the Programme and Content Architecture are approved, define AG and FDE outcomes and redesign their content and assessments against the shared framework. Review legacy lesson, capstone, viva, rubric and assessor material for reuse, amendment or replacement. Track dependencies through English master content, tutor scripts, regional translations, voiceovers, question banks and learner packs. Supersession, file movement, publishing and implementation require separate approval and the relevant vault protocol.

## 11. Open decisions

| Area | What remains open |
|---|---|
| Programme assessment | Whether each programme requires an Applied Project or Professional Review; format, evidence, scoring and completion thresholds. |
| Tutor and faculty | Milestone design, faculty development/approval requirements, assessor assignment, permitted AI support and review turnaround. |
| Learner fairness | Reassessment, challenge, appeal, accommodations, verification and feedback procedures. |
| Certificate authority | Issuing, correcting and revoking roles; independent delivery and verification after B2B account removal. |
| Privacy and retention | Access, notices, retention, evidence handling, corrections and applicable legal/contract review. |
| Localisation | Language review and comparability of assessment evidence across approved translations. |
| Legacy reconciliation | Compare existing assessment engine, integrity ADR and programme artefacts with the approved target before controlled amendment or supersession. |

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records assessment, human oversight, practice versus formal evidence, certificate governance and open decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking this document; explicitly open decisions remain unresolved. |

| v1.0 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
