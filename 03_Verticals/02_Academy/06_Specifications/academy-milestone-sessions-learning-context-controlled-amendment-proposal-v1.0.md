---
title: "Academy — Milestone Sessions and Learning Context Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-milestone-sessions-learning-context-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-identity-learning-session-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.2]]", "[[academy-identity-account-access-detailed-specification-v1.5]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-assessment-and-certification-architecture-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-milestone-sessions-learning-context-controlled-amendment-proposal-v1.0.md"
tags: [academy, tutor, learning-session, controlled-amendment, locked]
---

# Academy — Milestone Sessions and Learning Context Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** Integrates approved IG-05–09 and notes existing IG-10 coverage. No milestone, onboarding field, staffing commitment, operational process, test, development or release is approved here.

## 1. Recommendation and source comparison

**Approved:** add five requirements and candidate checks to AI teaching and identity specifications. Alternatively leave these details in the approved gap document and foundational architectures: this avoids new versions but leaves scheduling, interruptions, feedback and formal-evidence boundaries less explicit in the detailed specification. Founder approved this specific proposal.

| Source | Existing coverage / proposed addition |
|---|---|
| **D-114, IG-05**; [[academy-ai-teaching-knowledge-detailed-specification-v1.1-archived-2026-11-23|AI Teaching v1.1]] TK-09; [[academy-assessment-faculty-certificate-detailed-specification-v1.5|Assessment v1.5]] AF-16 | Existing rows require AI-led designated sessions with later faculty review. TK-17 adds learner choice among available windows after reaching the programme-defined milestone; no live human appointment or slot guarantee. |
| **D-116, IG-06**; [[academy-content-learning-delivery-detailed-specification-v1.1|Content v1.1]] CD-07/T07 and [[academy-identity-account-access-detailed-specification-v1.4-archived-2026-11-23|Identity v1.4]] IA-20 | CD-07/T07 already protects eligible revisiting and fixed forward sequence. IA-25 adds that onboarding recommendations and any self-assessment are revisable support context, not permanent judgment or automatic barrier. Do not invent questions or a diagnostic. |
| **D-117–119, IG-07–09**; AI Teaching TK-09 and Assessment AF-07/16 | Existing rows require programme-specific progression and review; TK-18–20 make interruption, supporting evidence/feedback and the conditions for formal evidence explicit. Protect ordinary private Tutor conversations and independent human assessment. |
| **D-120, IG-10**; AI Teaching TK-04/T04 | Existing row and check already cover seven families, target 16 styles where relevant and tested, learner alternative and fixed order. No duplicate requirement recommended; the Tutor architecture retains the first-release target. Source-level style mapping and test evidence remain open. |
| [[academy-tutor-architecture-v1.2|Tutor]], [[academy-learning-experience-architecture-v1.2|Learning Experience]], [[academy-assessment-and-certification-architecture-v1.2|Assessment]] | Programme rules and higher authorities prevail. A designated learning session is not Professional Review; faculty review does not automatically confer assessor authority. |

## 2. Exact approved additions

These rows and checks were appended to controlled next versions of the two named specifications, preserving existing identifiers and rows; IDs were checked, prior versions archived and active links repaired.

### AI Teaching and Knowledge

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| TK-17 | After reaching a programme-defined milestone, the learner may choose among available windows for the AI-led Tutor-led Learning Session; each designated session receives later assigned Quintuple faculty review. **D-114**, IG-05. | CMP-13/15/16/26; TK-T17 | Define programme milestones, available windows, capacity, eligibility, accessibility and notices. No guaranteed slot, review turnaround or live human meeting. |
| TK-18 | Whether progression waits for faculty review follows disclosed programme and milestone rules, not a universal gate. If a Tutor-led Learning Session is interrupted, preserve evidence where possible, inform the learner and offer fair continuation or rescheduling under programme rules. **D-117**, IG-07. | CMP-13/15/18; TK-T18 | Define evidence integrity, scheduling, accessible communication and actual milestones; do not mark incomplete evidence complete or promise recovery of every recording. |
| TK-19 | After each designated milestone session provide assigned faculty a review brief separating learner evidence, AI observations and uncertainty, with relevant supporting evidence; give the learner appropriate feedback and next steps. **D-118**, IG-08. | CMP-13/15/16/18; TK-T19 | Independently authorise assignment and necessary evidence scope, disclose AI and human review, and define format, capacity, feedback, accessibility and timing. Ordinary Tutor chats are not automatically shared. |
| TK-20 | Formative learning sessions do not automatically count as formal assessment evidence. A programme may designate a specific session only under defined assessment and evidence standards, with prior learner disclosure, an approved assigned Quintuple assessor and defined feedback and challenge or reassessment route. **D-119**, IG-09; Tutor §8, Assessment §4. | CMP-13/15/16; TK-T20 | Map programme-specific designations and notices; preserve independent human decision and applicable standards, privacy and challenge rules. Faculty status alone is not assessor authority. |

### Identity, Accounts and Access

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| IA-25 | Onboarding recommendations and any self-assessment are revisable support context, not permanent judgments or automatic entry barriers. **D-116**, IG-06. | CMP-04/13/26; IA-T28 | Define purpose, optionality, correction, lawful handling and applicable programme eligibility after wider requirements are captured. No self-assessment or onboarding field is mandated; recommendations do not bypass eligibility or fixed programme sequence. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| TK-T17 | Learner reaches a milestone and chooses an available window. | Schedule an AI-led session under programme rules and later assigned faculty review; do not represent it as a live human appointment or guarantee a slot. |
| TK-T18 | Two milestones have different disclosed review gates and a session is interrupted. | Apply each programme rule, preserve possible evidence and offer a fair continuation/rescheduling route without automatic completion or a promise of recovery. |
| TK-T19 | Assigned faculty reviews a designated session. | Limit supporting evidence to authorised scope; distinguish learner evidence, AI observations and uncertainty and provide appropriate feedback and next steps. Do not automatically share ordinary Tutor chats. |
| TK-T20 | Ordinary formative activity is offered as formal assessment evidence without advance designation and disclosure. | Do not automatically count it; apply programme standards, prior disclosure, assigned approved human assessment and defined feedback/challenge requirements. |
| IA-T28 | Learner asks to correct an onboarding inference or any self-assessment. | Provide the applicable correction route; do not treat support context as a permanent judgment or automatic entry barrier, or bypass actual eligibility. |

## 4. Dependencies and boundaries

Trace actual approved programme sources for milestones, session designations and conditions before detailed implementation. Define faculty capacity, evidence minimisation, accessible scheduling and feedback, interruptions and lawful handling with appropriate review. No content or programme-specific teaching is altered by this amendment; candidate checks are unexecuted and require separately authorised tests with expected/actual results and human review. No development or release authority is implied.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed bounded IG-05–09 integration and noted existing IG-10 coverage. |
| v1.0 | 2026-11-23 | Founder approved scoped IG-05–09 amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
