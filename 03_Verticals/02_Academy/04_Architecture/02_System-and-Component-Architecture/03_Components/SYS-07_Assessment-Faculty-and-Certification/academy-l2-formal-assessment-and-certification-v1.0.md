---
title: "Academy Level 2 — Formal assessment and certification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-formal-assessment-and-certification-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-sys-07-assessment-faculty-architecture-v1.0]]", "[[academy-authorization-architecture-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-formal-assessment-and-certification-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Formal assessment and certification

> **Founder-approved at stated scope (D-473).** Logical responsibilities supplement the approved initial system architecture and named foundations; they do not amend or supersede locked sources or authorise implementation. Open decisions remain open.

## Purpose and scope

The initial SYS-07 architecture assigns evidence, qualification and certificates but leaves the assessment evidence-to-decision workflow implicit. This draft derives that logical workflow from [[academy-assessment-and-certification-architecture-v1.2|Assessment and Certification]] §§3–11 and [[academy-learning-experience-architecture-v1.2|Learning Experience]] §§7–10. It adds detail to CMP-15/16/17 without altering approved programme content or defining a new standard.

## Evidence-to-outcome architecture

| Step | Responsibility and transition | Guardrail |
|---|---|---|
| Define the activity | SYS-07 associates a programme capability, approved standard/version, activity type, permitted support and required evidence with the relevant assessment. | Practice is formative by default. A designated Tutor-led session counts formally only if declared before it begins, evidence/standards are defined and an approved assigned assessor reviews it, with feedback and an appropriate challenge/reassessment route. |
| Notify and collect | Before formal evidence counts, disclose purpose, recording where applicable, standards, permitted assistance, evidence and human review. Accept relevant submitted evidence through authorised channels. | Learner's ordinary private Tutor chats are not automatically included; protected keys and assessor guidance do not enter ordinary Tutor context. |
| Review session or project | AI may conduct a disclosed structured session or prepare a brief; keep observed responses, AI observations and uncertainty distinct. Route relevant underlying evidence to authorised assigned human faculty or assessor according to the activity. | Faculty review of each designated learning session is not automatically formal assessment; faculty is not assessor without separate approval and assignment. Do not imply live human presence. |
| Human determination | Assigned, Quintuple-approved human assesses under the applicable programme standard, records outcome and meaningful reasons; prohibit self-assessment and manage other conflicts. | AI scores or summaries are advisory, not a pass, certificate or replacement for underlying evidence. A flag of misconduct leads to human review and an opportunity to respond, not an automatic penalty. |
| Feedback, challenge and accommodation | Give meaningful outcome/reasons, improvement guidance and available challenge or reassessment route. Refer accommodation requests for authorised human review while preserving essential standards. | Another approved assessor should review a challenge where available; otherwise use escalated conflict-managed review. Do not promise an available second assessor, a particular accommodation, unlimited attempts or fixed deadlines. |
| Interruption and time | Preserve usable evidence where possible; indicate pending or unable-to-assess when needed and arrange fair continuation or next step. A valid submission made before expiry may be reviewed and result communicated later. | Technical interruption is not automatic failure. Review after expiry does not automatically extend general access, submission or reassessment deadlines. Exact cutoff and validity rules remain open. |
| Credential | Only a separately authorised process issues a certificate after all programme requirements and independent human decision. Provide necessary verification and enable independently retained earned B2B certificate after departure. | No certificate from partial progress, AI recommendation or payment. A later error triggers authorised human review, recorded reason, correction/revocation where justified and appropriate notice; no automatic revocation. |

## Programme-specific boundaries

AG has Applied Project and Professional Review, with human assessment against six non-numeric dimensions and no unresolved material gap under the approved programme standard. FDE submits the continuing fictional project as ZIP, evidence walkthrough and Professional Review; certification requires a reviewable record of at least one actual relevant run/test, not a mandatory live demonstration. OpenCode technical scores 0–4 and unable-to-assess are advisory, not an average or automatic outcome. Both programmes use an asynchronous recorded AI-conducted initial Professional Review followed by independent human assessment. Applicable programme documents govern details; do not impose a legacy capstone/viva.

## Dependencies and outstanding decisions

SYS-01 checks assignments and protected evidence access; SYS-05 provides applicable approved content versions; SYS-06 supports permitted tutoring; SYS-09 records minimised decision evidence; SYS-10 communicates authorised status. Open: assessment standard validation, assignment/capacity, review windows, formal submission cutoff, evidence retention, safe ZIP handling, challenge fallback and issuing/revocation authority. India learner-data storage and processing direction applies; fictional-project-only exception does not extend to learner records or review conversations. Candidate checks for notice, self-assessment denial, evidence/inference separation, interruptions, post-expiry review and human certificate authority are unexecuted.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 logical architecture from the named Level 1 sources; checks are proposals, not results. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-473); open decisions and unexecuted checks remain. |
