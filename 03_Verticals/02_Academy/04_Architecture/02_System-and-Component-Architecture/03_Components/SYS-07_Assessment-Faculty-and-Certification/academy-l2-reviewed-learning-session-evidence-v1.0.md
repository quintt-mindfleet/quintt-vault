---
title: "Academy Level 2 — Reviewed learning session evidence"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-reviewed-learning-session-evidence-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-learning-experience-architecture-v1.2]]", "[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-tutor-architecture-v1.2]]", "[[academy-l2-formal-assessment-and-certification-v1.0]]", "[[academy-l2-learner-onboarding-and-milestones-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-reviewed-learning-session-evidence-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Reviewed learning session evidence

> **Founder-approved at stated scope (D-475).** Adds logical detail to existing components without amending locked sources, selecting unresolved policies or authorising implementation. Candidate checks have not been executed.

## Purpose and source

[[academy-learning-experience-architecture-v1.2|Learning Experience]] §7, [[academy-tutor-architecture-v1.2|Tutor]] §8 and [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §§3–4 distinguish private tutoring, a faculty-reviewed Tutor-led Learning Session and formal evidence. The approved Level 2 onboarding and assessment documents identify the journey; this draft makes the evidence and human-review handoffs explicit across CMP-13, CMP-15 and CMP-16. It does not modify a programme, create a mandatory milestone or select assessment rules.

## Session and evidence handoffs

| Step | Input → responsible boundary → output | Authority and failure |
|---|---|---|
| Programme defines session | Approved programme milestone, purpose and activity rules → SYS-05/07 determine whether this is a designated reviewed learning session and whether it is formal evidence. | Milestones, whether progression waits and permitted help follow the programme; no universal screen count, mandatory live faculty interaction or global gate is invented. |
| Learner chooses a window | Eligible learner reaches the milestone → experience surface offers an actually available window and states purpose, AI identity, faculty review and formal status before the session. | Exact capacity, windows, accessibility and response times are open; do not imply live human teaching or guaranteed availability. |
| Conduct AI-led session | CMP-13 conducts the structured interaction within permitted programme/assessment rules → relevant responses and permitted evidence. | An ordinary private Tutor conversation is a different activity and is not automatically included or shared. If interrupted, preserve usable evidence where possible and offer fair continuation or rescheduling; never automatically fail because of interruption. |
| Prepare review brief | CMP-13 separates what the learner actually said/did, AI observations and uncertainty → relevant brief and pointers to underlying evidence. | An AI interpretation is not a fact or a diagnosis; minimise shared content. Protected keys and private unrelated chat are not ordinary handoff material. |
| Assign and review | CMP-16 establishes an explicit Quintuple faculty assignment and CMP-03 checks role, purpose, account and resource; CMP-15 supplies permitted underlying evidence. Assigned human reviews every designated session, may challenge the brief and provide feedback or human follow-up. | Faculty access is limited to assignment and relevant evidence; handoff does not inherit privilege. No fixed response time or available backup is promised. |
| Formal-use decision | If a session is designated as formal assessment, SYS-07 requires advance notice, defined evidence and standards, an approved assigned assessor, feedback and an appropriate challenge/reassessment route. | Faculty status alone is not assessor authority. AI does not independently decide certification. AG/FDE Professional Review is a separate asynchronous recorded AI-led formal activity followed by independent human assessment under its programme rules. |
| Status and follow-up | Show supported review status and appropriate feedback or next step; notify delay when applicable. Preserve relevant human decision and evidence under separately defined privacy/retention policy. | For a programme-defined pre-expiry formal submission, later review does not automatically extend other access. Learner may challenge under the applicable process; sponsor receives approved status/outcomes, not private evidence by default. |

## Dependencies and candidate verification

SYS-01 independently checks assignment and access; SYS-05 provides programme version; SYS-06 handles permitted interaction; SYS-07 protects evidence and human assessment; SYS-09 supplies minimised trace and SYS-10 permitted communications. Standards, evidence format, interruption recovery, faculty capacity, specific windows, retention and legal notices remain open. Candidate tests, **not executed**: advance disclosure; ordinary chat not included; loss of session mid-way; faculty without assignment; AI observation clearly separated from learner evidence; session formative by default; formal designation and separate assigned assessor; no sponsor access to raw responses; no automatic pass. No service, staff or test result is claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 lifecycle and handoff responsibilities; decisions and checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-475); open decisions and unexecuted checks remain. |
